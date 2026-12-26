"""Find YC evidence for a startup idea across the last N full YC batches.

Usage:
    python yc_evidence.py --idea "AI agents that run billing for dental clinics" \
        --must "dental,dentist,billing" [--keywords "insurance claims,revenue cycle"] \
        [--batches 5] [--mode hybrid|semantic|keyword] [--out DIR]

Writes to DIR (default ./results/ideas/<slug>/):
    evidence.json   similar companies, per-batch counts, all-time counts, inactive peers
    evidence.md     the same as readable Markdown

Search modes:
    hybrid (default)  meaning-based similarity (local embeddings) finds candidates; core terms (--must)
                      filter them; keyword overlap breaks ties. Falls back to keyword if fastembed is missing.
    semantic          embeddings only (high recall, noisier)
    keyword           rarity-weighted keyword overlap only (the original method)
"""
import argparse
import json
import math
import os
import re
import sys
import time
import urllib.request
from collections import Counter

API = "https://yc-oss.github.io/api/companies/all.json"
SEASON = {"winter": 0, "spring": 1, "summer": 2, "fall": 3}
STOP = set("""a an and are as at be by for from has have in into is it its of on or that the this to with your you
our we they their them will can just using use based build builds building platform app apps tool tools software
company startup startups help helps make makes new first best every all any more most way ai""".split())

# Hybrid thresholds, tuned on evals/retrieval_cases.json (see run_evals.py).
SEM_FLOOR = 0.60     # never call anything below this "similar"
SPARSE_CHARS = 150   # profiles shorter than this may skip the core-term gate (too little text to judge by words)
SPARSE_SLACK = 0.02  # ...but only if their meaning score is this close to the best core match
TOP_CORE = 10        # the best N core-matching companies always count as similar (if above SEM_FLOOR)
SEM_WINDOW = 0.10    # similar = within this distance of the best core-matching company
KW_WEIGHT = 0.15     # keyword overlap tie-breaker weight


def load():
    cache = os.path.join(os.path.expanduser("~"), ".cache", "yc-batch-analyst")
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, re.sub(r"[^a-zA-Z0-9]+", "_", API) + ".json")
    if not os.path.exists(path) or time.time() - os.path.getmtime(path) > 6 * 3600:
        req = urllib.request.Request(API, headers={"User-Agent": "yc-idea-auditor"})
        with urllib.request.urlopen(req, timeout=60) as r:
            open(path, "wb").write(r.read())
    return json.load(open(path, encoding="utf-8"))


def bkey(name):
    m = re.match(r"(\w+)\s+(\d{4})", name or "")
    return (int(m.group(2)), SEASON[m.group(1).lower()]) if m and m.group(1).lower() in SEASON else None


def tokens(text):
    return [w for w in re.findall(r"[a-z][a-z0-9+\-]{1,}", (text or "").lower()) if w not in STOP]


def doc(c):
    return " ".join([c.get("name") or "", c.get("one_liner") or "", c.get("long_description") or "",
                     " ".join(c.get("tags") or []), c.get("industry") or "", c.get("subindustry") or ""])


def split_terms(s):
    return [k.strip().lower() for k in (s or "").split(",") if k.strip()]


def search(cos, idea, keywords="", must="", mode="hybrid", pool=None):
    """Score every company in `pool` (indexes into cos; default all) and return
    (similar, ranked) where each item is a dict with company, score, semantic, keyword, hits."""
    pool = list(range(len(cos))) if pool is None else pool
    must_l = split_terms(must)
    phrases = list(dict.fromkeys(split_terms(keywords) + must_l))
    words = set(tokens(idea)) | {w for p in phrases if " " not in p for w in tokens(p)}
    multi = [p for p in phrases if " " in p]

    docs = {i: doc(cos[i]).lower() for i in pool}
    toks = {i: set(tokens(docs[i])) for i in pool}
    n = len(pool)
    idf = {w: math.log((n + 1) / (1 + sum(w in toks[i] for i in pool))) + 1 for w in words}
    pidf = {p: math.log((n + 1) / (1 + sum(p in docs[i] for i in pool))) + 1 for p in multi}

    def core_ok(i):
        # Core terms gate out companies that only share generic words (e.g. "parents").
        return not must_l or any((m in docs[i]) if " " in m else (m in toks[i]) for m in must_l)

    def sparse(i):
        # A near-empty profile (e.g. Ello: "1:1 AI teacher") can't be judged by words; meaning decides.
        return len((cos[i].get("one_liner") or "") + (cos[i].get("long_description") or "")) < SPARSE_CHARS

    def kw(i):
        s, hits = 0.0, []
        head = ((cos[i].get("one_liner") or "") + " " + " ".join(cos[i].get("tags") or [])).lower()
        for w in words:
            if w in toks[i]:
                s += idf[w] * (2 if w in head else 1)
                hits.append(w)
        for p in multi:
            if p in docs[i]:
                s += pidf[p] * 2.5
                hits.append(p)
        return s, hits

    sem = None
    if mode in ("hybrid", "semantic"):
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from yc_index import load_index, embed_query
            _, vecs = load_index(cos)
            sem = vecs @ embed_query(idea)
        except ImportError:
            print("fastembed not installed: falling back to keyword search (pip install fastembed)", file=sys.stderr)
            mode = "keyword"

    items = []
    for i in pool:
        k, hits = kw(i)
        items.append({"i": i, "c": cos[i], "keyword": k, "hits": hits, "core": core_ok(i), "sparse": sparse(i),
                      "semantic": float(sem[i]) if sem is not None else 0.0})
    kmax = max((x["keyword"] for x in items), default=0) or 1.0

    if mode == "keyword":
        for x in items:
            ok = x["core"] and len(set(x["hits"])) >= 2
            x["score"] = x["keyword"] if ok else 0.0
        ranked = sorted(items, key=lambda x: -x["score"])
        best = ranked[0]["score"] if ranked else 0
        thr = max(6.0, min(best * 0.35, 15.0))
        similar = [x for x in ranked if x["score"] >= thr]
    else:
        for x in items:
            x["score"] = x["semantic"] + KW_WEIGHT * x["keyword"] / kmax
        ranked = sorted(items, key=lambda x: -x["score"])
        if mode == "semantic":
            top = max((x["semantic"] for x in items), default=0)
            thr = max(SEM_FLOOR, top - SEM_WINDOW)
            similar = [x for x in ranked if x["semantic"] >= thr]
        else:
            top = max((x["semantic"] for x in items if x["core"]), default=0)
            thr = max(SEM_FLOOR, top - SEM_WINDOW)
            core_ranked = [x for x in ranked if x["core"]]
            best10 = {id(x) for x in core_ranked[:TOP_CORE] if x["semantic"] >= SEM_FLOOR}
            similar = [x for x in ranked if
                       (x["core"] and (x["semantic"] >= thr or id(x) in best10))
                       or (x["sparse"] and x["semantic"] >= top - SPARSE_SLACK)]
    return similar, ranked


def row(x):
    c = x["c"]
    return {"name": c["name"], "batch": c["batch"], "website": (c.get("website") or c.get("url") or "").split("?")[0],
            "one_liner": c.get("one_liner"), "status": c.get("status"), "team_size": c.get("team_size"),
            "semantic": round(x["semantic"], 3), "keyword": round(x["keyword"], 1), "matched": x["hits"][:6]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idea", required=True)
    ap.add_argument("--keywords", default="", help="comma-separated synonyms / domain terms (phrases allowed)")
    ap.add_argument("--must", default="", help="comma-separated core terms; a match needs at least one of them")
    ap.add_argument("--mode", default="hybrid", choices=["hybrid", "semantic", "keyword"])
    ap.add_argument("--batches", type=int, default=5)
    ap.add_argument("--min-size", type=int, default=30)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--out")
    a = ap.parse_args()

    cos = load()
    sizes = Counter(c.get("batch") for c in cos)
    full = sorted({b for b in sizes if bkey(b) and sizes[b] >= a.min_size}, key=bkey)
    recent = set(full[-a.batches:])
    recent_l = sorted(recent, key=bkey)

    # One scoring pass over all YC history; the recent view is a filter of it.
    similar_all, _ = search(cos, a.idea, a.keywords, a.must, a.mode)
    similar = [x for x in similar_all if x["c"].get("batch") in recent]
    per_batch = Counter(x["c"]["batch"] for x in similar)
    year_hits = Counter(bkey(x["c"]["batch"])[0] for x in similar_all if bkey(x["c"].get("batch")))
    dead = [{"name": x["c"]["name"], "batch": x["c"]["batch"], "one_liner": x["c"].get("one_liner")}
            for x in similar_all if x["c"].get("status") == "Inactive"]
    rows = [row(x) for x in similar[: a.top]]
    older = [row(x) for x in similar_all if x["c"].get("batch") not in recent][:10]

    ev = {"idea": a.idea, "mode": a.mode, "must": split_terms(a.must), "keywords": split_terms(a.keywords),
          "batches": recent_l, "batch_sizes": {b: sizes[b] for b in recent_l},
          "similar_per_batch": {b: per_batch.get(b, 0) for b in recent_l},
          "similar_total": len(similar), "similar": rows, "older_similar": older,
          "all_time_by_year": dict(sorted(year_hits.items())), "inactive_similar": dead[:15],
          "data_date": time.strftime("%Y-%m-%d", time.localtime(os.path.getmtime(os.path.join(
              os.path.expanduser("~"), ".cache", "yc-batch-analyst", re.sub(r"[^a-zA-Z0-9]+", "_", API) + ".json"))))}

    slug = "-".join(tokens(a.idea)[:6]) or "idea"
    out = a.out or os.path.join("results", "ideas", slug)
    os.makedirs(out, exist_ok=True)
    json.dump(ev, open(os.path.join(out, "evidence.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    L = [f"# YC evidence: {a.idea}", "",
         f"Mode: {a.mode}. Batches searched: {', '.join(recent_l)} ({sum(sizes[b] for b in recent_l)} companies). Data as of {ev['data_date']}.", "",
         "## Similar companies per batch", "", "| Batch | Size | Similar |", "|---|---|---|"]
    L += [f"| {b} | {sizes[b]} | {per_batch.get(b, 0)} |" for b in recent_l]
    L += ["", f"**Total similar in last {len(recent_l)} batches: {len(similar)}**", "", "## Closest matches (recent)", "",
          "| Company | Batch | Website | One-liner | Status | Similarity | Matched terms |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['name']} | {r['batch']} | {r['website']} | {r['one_liner'] or ''} | {r['status']} | {r['semantic']} | {', '.join(r['matched'])} |" for r in rows]
    L += ["", "## Closest matches (older batches)", ""]
    L += [f"- {r['name']} ({r['batch']}, {r['status']}): {r['one_liner']}" for r in older] or ["- none"]
    L += ["", "## Same space, all YC history (by year)", "", " ".join(f"{y}: {k}" for y, k in ev["all_time_by_year"].items()) or "none", "",
          "## Inactive YC companies in this space (verify before calling them dead)", ""]
    L += [f"- {d['name']} ({d['batch']}): {d['one_liner']}" for d in dead[:15]] or ["- none found"]
    open(os.path.join(out, "evidence.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
