"""Fetch the latest (or a named) YC batch from the yc-oss API and write
analysis-ready files.

Usage:
    python fetch_batch.py [--batch "Summer 2026"] [--compare 4] [--min-size 30] [--out DIR]

Writes to DIR (default ./results/<batch-slug>/):
    data/companies.json   one record per company (website, description, tags, agentic flag)
    data/trends.json      tag/industry/region/team-size stats for this batch vs. previous ones
    01-summary.md         short human-readable digest
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from collections import Counter

API = "https://yc-oss.github.io/api"
SEASON_ORDER = {"winter": 0, "spring": 1, "summer": 2, "fall": 3}
CACHE_TTL = 6 * 3600

# Signals that a company builds agentic AI (autonomous agents taking actions).
AGENTIC_PATTERNS = [
    r"\bagent(s|ic)?\b", r"\bautonomous\b", r"\bai (employee|worker|teammate|coworker|sdr|analyst|assistant)s?\b",
    r"\bautomates? (the )?(entire|end-to-end|workflows?)\b", r"\bmulti-agent\b", r"\bcopilot\b",
    r"\bdigital (worker|employee)s?\b", r"\bcomputer[- ]use\b", r"\bbrowser automation\b",
]
# Signals that an agentic company is horizontal (works across many fields).
GENERAL_PATTERNS = [
    r"\bany (workflow|task|industry|business|team|app|website)\b", r"\bplatform for (building|deploying|running)\b",
    r"\binfrastructure\b", r"\bframework\b", r"\bsdk\b", r"\bfor developers\b", r"\bdevelopers? (to|can)\b",
    r"\bevals?\b", r"\bobservability\b", r"\bgeneral[- ]purpose\b", r"\bacross (industries|teams|apps)\b",
    r"\bno-code\b", r"\bopen[- ]source\b",
]


def cache_dir():
    d = os.path.join(os.path.expanduser("~"), ".cache", "yc-batch-analyst")
    os.makedirs(d, exist_ok=True)
    return d


def get_json(url):
    path = os.path.join(cache_dir(), re.sub(r"[^a-zA-Z0-9]+", "_", url) + ".json")
    if os.path.exists(path) and time.time() - os.path.getmtime(path) < CACHE_TTL:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    req = urllib.request.Request(url, headers={"User-Agent": "yc-batch-analyst"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.loads(r.read().decode("utf-8"))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return data


def batch_key(name):
    m = re.match(r"(\w+)\s+(\d{4})", name or "")
    if not m or m.group(1).lower() not in SEASON_ORDER:
        return (0, -1)
    return (int(m.group(2)), SEASON_ORDER[m.group(1).lower()])


def text_of(c):
    return " ".join([c.get("one_liner") or "", c.get("long_description") or "", " ".join(c.get("tags") or [])]).lower()


def agentic_flags(c):
    t = text_of(c)
    hits = [p for p in AGENTIC_PATTERNS if re.search(p, t)]
    if "ai assistant" in t or "ai agents" in t or "ai-agent" in t:
        hits.append("ai agents")
    general = [p for p in GENERAL_PATTERNS if re.search(p, t)]
    return {
        "agentic_guess": bool(hits),
        "agentic_signals": hits,
        "scope_guess": ("general" if general else "niche") if hits else None,
        "general_signals": general,
    }


def stats(companies):
    n = len(companies) or 1
    tags = Counter(t for c in companies for t in (c.get("tags") or []))
    inds = Counter(c.get("industry") or "Unknown" for c in companies)
    regions = Counter(r for c in companies for r in (c.get("regions") or []))
    sizes = sorted(c.get("team_size") or 0 for c in companies)
    agentic = sum(1 for c in companies if agentic_flags(c)["agentic_guess"])
    ai = sum(1 for c in companies if re.search(r"\b(ai|artificial intelligence|llm|machine learning|gen ?ai)\b", text_of(c)))
    return {
        "count": len(companies),
        "ai_share": round(ai / n, 3),
        "agentic_share": round(agentic / n, 3),
        "median_team_size": sizes[len(sizes) // 2] if sizes else 0,
        "b2b_share": round(inds.get("B2B", 0) / n, 3),
        "top_tags": tags.most_common(25),
        "industries": inds.most_common(),
        "top_regions": regions.most_common(10),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", help='e.g. "Summer 2026"; default = latest')
    ap.add_argument("--compare", type=int, default=4, help="previous batches to compare against")
    ap.add_argument("--out", help="output directory")
    ap.add_argument("--min-size", type=int, default=30, help="min companies for a batch to count as 'latest'")
    args = ap.parse_args()

    all_cos = get_json(f"{API}/companies/all.json")
    by_batch = {}
    for c in all_cos:
        by_batch.setdefault(c.get("batch") or "Unknown", []).append(c)
    ordered = sorted((b for b in by_batch if batch_key(b)[1] >= 0), key=batch_key)

    if args.batch:
        match = [b for b in ordered if b.lower() == args.batch.lower()]
        if not match:
            sys.exit(f"Batch not found. Recent batches: {', '.join(ordered[-8:])}")
        target = match[0]
    else:
        # Upcoming batches show up with only a handful of early launches; skip those.
        full = [b for b in ordered if len(by_batch[b]) >= args.min_size]
        target = full[-1] if full else ordered[-1]
        partial = ordered[ordered.index(target) + 1:]
        if partial:
            print("Skipping partial batches: " + ", ".join(f"{b} ({len(by_batch[b])})" for b in partial))
    idx = ordered.index(target)
    previous = ordered[max(0, idx - args.compare):idx]

    out = args.out or os.path.join("results", target.lower().replace(" ", "-"))
    os.makedirs(os.path.join(out, "data"), exist_ok=True)

    records = []
    for c in sorted(by_batch[target], key=lambda c: c.get("name") or ""):
        records.append({
            "name": c.get("name"),
            "website": c.get("website"),
            "yc_url": c.get("url"),
            "one_liner": c.get("one_liner"),
            "long_description": c.get("long_description"),
            "industry": c.get("industry"),
            "subindustry": c.get("subindustry"),
            "industries": c.get("industries"),
            "tags": c.get("tags"),
            "team_size": c.get("team_size"),
            "location": c.get("all_locations"),
            "regions": c.get("regions"),
            "stage": c.get("stage"),
            "status": c.get("status"),
            "is_hiring": c.get("isHiring"),
            "launched_at": c.get("launched_at"),
            **agentic_flags(c),
        })

    trends = {"batch": target, "current": stats(by_batch[target]),
              "previous": {b: stats(by_batch[b]) for b in previous}}

    with open(os.path.join(out, "data", "companies.json"), "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    with open(os.path.join(out, "data", "trends.json"), "w", encoding="utf-8") as f:
        json.dump(trends, f, indent=2, ensure_ascii=False)

    cur = trends["current"]
    lines = [f"# {target}: {cur['count']} companies", "",
             "| Batch | Companies | AI share | Agentic share | B2B share | Median team |",
             "|---|---|---|---|---|---|"]
    for b in previous + [target]:
        s = trends["current"] if b == target else trends["previous"][b]
        lines.append(f"| {b} | {s['count']} | {s['ai_share']:.0%} | {s['agentic_share']:.0%} | {s['b2b_share']:.0%} | {s['median_team_size']} |")
    lines += ["", "Top tags: " + ", ".join(f"{t} ({n})" for t, n in cur["top_tags"][:15]), "",
              f"Agentic (keyword guess): {sum(r['agentic_guess'] for r in records)} companies, "
              f"{sum(r['scope_guess'] == 'niche' for r in records)} niche / "
              f"{sum(r['scope_guess'] == 'general' for r in records)} general"]
    with open(os.path.join(out, "01-summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Batch: {target}  (compared with: {', '.join(previous) or 'none'})")
    print(f"Wrote {len(records)} companies to {out}")


if __name__ == "__main__":
    main()
