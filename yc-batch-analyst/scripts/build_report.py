"""Build 02-report.md and 00-README.md from data/*.json + 03-classification.md + 04-insights.md.

Usage: python build_report.py results/<batch-slug>

03-classification.md is a markdown table:
| idx | company | group | agentic (N/G/-) | field or layer | why accepted |
"""
import json
import os
import sys
from collections import Counter
from urllib.parse import urlparse

GROUPS = {
    "A": ("Agent infrastructure & dev tools", "Picks-and-shovels for the agent boom: compute, runtimes, evals, security, data for agents."),
    "V": ("Vertical AI agents", "Agents that run one industry's back-office or workflow end to end."),
    "S": ("AI-native services firms", "Companies that sell the outcome (billing, brokerage, claims) and use AI to do the work."),
    "C": ("AI coding, testing & security agents", "Agents doing software engineering work: testing, SRE, security, coding."),
    "R": ("Robotics & physical AI", "Robots, robot data, and infrastructure for physical AI."),
    "H": ("Hard tech: defense, aerospace, energy, manufacturing", "Atoms over bits, often tied to defense or AI power demand."),
    "B": ("Bio, health research & AI data", "Science, medical research, and training data."),
    "M": ("Models, inference & compute", "Specialized models and cheaper inference."),
    "P": ("Consumer AI & personal agents", "Consumer apps and devices, many built around personal agents."),
    "O": ("Other B2B & fintech", "Remaining SaaS, fintech and data plays."),
}


def link(r):
    url = r.get("website") or r.get("yc_url") or ""
    if not url:
        return "-"
    clean = url.split("?")[0]
    host = urlparse(clean).netloc.replace("www.", "") or clean
    return f"[{host}]({clean})"


def main():
    d = sys.argv[1]
    cos = json.load(open(os.path.join(d, "data", "companies.json"), encoding="utf-8"))
    trends = json.load(open(os.path.join(d, "data", "trends.json"), encoding="utf-8"))
    cls = {}
    for line in open(os.path.join(d, "03-classification.md"), encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or not cells[0].isdigit():
            continue  # header, separator or prose
        i, _name, g, a, field = cells[:5]
        why = " | ".join(cells[5:])
        cls[int(i)] = {"group": g, "agentic": a, "field": field, "why": why}
    missing = [i for i in range(len(cos)) if i not in cls]
    if missing:
        sys.exit(f"03-classification.md missing indexes: {missing}")

    batch, cur = trends["batch"], trends["current"]
    n = len(cos)
    agentic = [i for i in range(n) if cls[i]["agentic"] in "NG"]
    niche = [i for i in agentic if cls[i]["agentic"] == "N"]
    general = [i for i in agentic if cls[i]["agentic"] == "G"]
    gcount = Counter(cls[i]["group"] for i in range(n))
    niche_fields = Counter(cls[i]["field"].split(" - ")[0] for i in niche)

    L = [f"# YC {batch} - Batch Analysis", "",
         f"_{n} companies. Data: yc-oss API (YC public directory). \"Why accepted\" is an inferred reading of public info, not YC's stated reasons._", "",
         "## 1. Overview", "",
         f"- **Agentic AI:** {len(agentic)} of {n} ({len(agentic)/n:.0%}): **{len(niche)} niche**, **{len(general)} general**",
         f"- **AI share (keyword):** {cur['ai_share']:.0%} | **B2B share:** {cur['b2b_share']:.0%} | **Median team:** {cur['median_team_size']}",
         "- **Largest groups:** " + ", ".join(f"{GROUPS[g][0]} ({c})" for g, c in gcount.most_common(4)), "",
         "## 2. YC direction vs previous batches", "",
         "| Batch | Companies | AI share | Agentic (keyword) | B2B share | Median team |", "|---|---|---|---|---|---|"]
    for b, s in list(trends["previous"].items()) + [(batch, cur)]:
        L.append(f"| {b} | {s['count']} | {s['ai_share']:.0%} | {s['agentic_share']:.0%} | {s['b2b_share']:.0%} | {s['median_team_size']} |")

    def tagshare(s):
        return {t: c / s["count"] for t, c in s["top_tags"]}
    prev = trends["previous"]
    base = Counter()
    for s in prev.values():
        for t, v in tagshare(s).items():
            base[t] += v / max(len(prev), 1)
    now = tagshare(cur)
    delta = sorted(((now.get(t, 0) - base.get(t, 0), t) for t in set(now) | set(base)), reverse=True)
    L += ["", "**Rising tags** (share vs avg of previous): " + ", ".join(f"{t} ({v:+.0%})" for v, t in delta[:6] if v > 0),
          "", "**Falling tags:** " + ", ".join(f"{t} ({v:+.0%})" for v, t in delta[::-1][:6] if v < 0), ""]
    L.append("<!-- DIRECTION -->")

    L += ["", "## 3. Agentic AI companies", "",
          f"**{len(niche)} niche** (one field) vs **{len(general)} general** (many fields).", "",
          "Top niche fields: " + ", ".join(f"{f} ({c})" for f, c in niche_fields.most_common(8)), "",
          "### Niche (vertical) agents", "", "| Company | Website | Field | One-liner |", "|---|---|---|---|"]
    for i in sorted(niche, key=lambda i: cls[i]["field"]):
        L.append(f"| {cos[i]['name']} | {link(cos[i])} | {cls[i]['field']} | {cos[i]['one_liner'] or ''} |")
    L += ["", "### General (horizontal) agents", "", "| Company | Website | Layer | One-liner |", "|---|---|---|---|"]
    for i in sorted(general, key=lambda i: cls[i]["field"]):
        L.append(f"| {cos[i]['name']} | {link(cos[i])} | {cls[i]['field']} | {cos[i]['one_liner'] or ''} |")

    L += ["", "## 4. Pattern groups", ""]
    for g, _ in gcount.most_common():
        name, thesis = GROUPS[g]
        L += [f"### {name} ({gcount[g]})", "", f"_{thesis}_", "",
              "| Company | Website | Agentic | One-liner | Why accepted |", "|---|---|---|---|---|"]
        for i in [i for i in range(n) if cls[i]["group"] == g]:
            a = {"N": "Niche", "G": "General", "-": ""}[cls[i]["agentic"]]
            L.append(f"| {cos[i]['name']} | {link(cos[i])} | {a} | {cos[i]['one_liner'] or ''} | {cls[i]['why']} |")
        L.append("")
    L.append("<!-- TAKEAWAYS -->")

    text = "\n".join(L).replace("|  |", "| |") + "\n"
    # 04-insights.md holds the written analysis: "## Direction" and "## Takeaways" sections.
    ins_path = os.path.join(d, "04-insights.md")
    if os.path.exists(ins_path):
        ins = open(ins_path, encoding="utf-8").read()
        parts, key = {}, None
        for line in ins.splitlines():
            if line.strip().lower() in ("## direction", "## takeaways"):
                key = line.strip()[3:].lower()
                parts[key] = []
            elif key:
                parts[key].append(line)
        parts = {k: "\n".join(v).strip() for k, v in parts.items()}
        text = text.replace("<!-- DIRECTION -->", parts.get("direction", "<!-- DIRECTION -->"))
        text = text.replace("<!-- TAKEAWAYS -->", parts.get("takeaways", "<!-- TAKEAWAYS -->"))
    out = os.path.join(d, "02-report.md")
    open(out, "w", encoding="utf-8").write(text)
    readme = f"""# YC {batch} - How to read these results

Read the files in number order:

| # | File | Read it for | Time |
|---|---|---|---|
| 0 | `00-README.md` | This guide | 1 min |
| 1 | [01-summary.md](01-summary.md) | The big numbers: batch size, AI and agentic share vs previous batches | 1 min |
| 2 | [02-report.md](02-report.md) | **The main report.** Read the sections in this order (below) | 15-30 min |
| 3 | [03-classification.md](03-classification.md) | One row per company: group, niche/general, field, why accepted. Use it to look up a company | as needed |
| 4 | [04-insights.md](04-insights.md) | Source text for the direction and takeaways sections. Edit this file, then rebuild | optional |
| 5 | [05-patterns.md](05-patterns.md) | **Tutorial:** small groups of companies sharing one pattern: why it works, how to find your own idea, how to build it, what to learn | 1-2 h, one pattern at a time |
| 6 | `06-patterns-deck.pptx` | **Presentation** of the patterns: 2 slides each (the pattern, then a company example) | 20 min |
| - | `patterns.json` | Pattern content the deck is built from | - |
| - | `data/` | Raw JSON the scripts use. You don't need to open it | - |

## Inside 02-report.md

1. **Overview**: headline numbers ({len(agentic)} agentic: {len(niche)} niche / {len(general)} general)
2. **YC direction**: trend table, rising/falling tags, and what YC is leaning into
3. **Agentic AI companies**: niche table (by field), then general table (by layer), each with website links
4. **Pattern groups**: every company, grouped, with "why accepted"
5. **Takeaways for founders applying next**

Short on time? Read 1, then sections 2 and 5 of the report.

Want to find your own startup idea? Go to `05-patterns.md` after the report.
"""
    open(os.path.join(d, "00-README.md"), "w", encoding="utf-8").write(readme)
    print(f"Wrote {out}:{len(agentic)} agentic ({len(niche)} niche / {len(general)} general)")


if __name__ == "__main__":
    main()
