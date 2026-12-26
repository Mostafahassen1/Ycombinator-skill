---
name: yc-batch-analyst
description: Analyze the latest (or a named) Y Combinator batch - list every company with its website link, group companies into patterns, explain why each was likely accepted, flag Agentic-AI companies as niche (one field) or general (many fields), and show which direction YC is moving versus previous batches. Use when the user asks about the latest YC batch, YC trends, what YC is accepting/funding, YC agentic AI companies, or "why did YC accept X".
---

# YC Batch Analyst

Goal: understand **what YC accepted in the latest batch and the direction YC is moving**.

## Step 1 - Fetch data

```bash
python ~/.claude/skills/yc-batch-analyst/scripts/fetch_batch.py            # latest full batch
python ~/.claude/skills/yc-batch-analyst/scripts/fetch_batch.py --batch "Summer 2026" --compare 4
```

Data source: yc-oss API (unofficial, mirrors YC's public directory, refreshed daily, cached 6h).
The script skips upcoming batches that have only a few early launches (`--min-size`, default 30)
and says so - mention skipped batches to the user.

Output in `./results/<batch>/`:
- `data/companies.json` - name, **website**, yc_url, one_liner, long_description, tags, industry, team_size,
  location, plus keyword pre-flags `agentic_guess`, `scope_guess`, and the signals that fired.
- `data/trends.json` - stats for this batch and previous ones (AI share, agentic share, B2B share, tags, regions, team size).
- `01-summary.md` - quick digest table.

Files are numbered in reading order, and build_report.py also writes `00-README.md` (a reading guide). All human-readable outputs are Markdown (`01-summary.md`, `03-classification.md`, `04-insights.md`, `02-report.md`); the JSON files are only data inputs for the scripts.

Read `01-summary.md` first, then `data/companies.json` in full. For large batches, read it in chunks; do not skip companies.

## Step 2 - Classify Agentic AI (you decide; the pre-flags are only hints)

The keyword flags have false positives (e.g. "autonomous" robots, "copilot" marketing) and wrong scope.
Read each company's description and decide:

**Agentic AI** = the product is AI that *takes actions / completes multi-step work* on its own
(agents, AI workers, autonomous workflows), or is infrastructure built specifically for such agents.
Not agentic: plain chatbots, prediction/analytics models, classic robotics/hardware autonomy, ordinary SaaS with an AI feature.

For each agentic company, set **scope**:
- **Niche (vertical)** - built for one field/job. Name the field: e.g. "Healthcare - medical billing",
  "Legal - contract review", "Ads - paid media management", "Software testing - mobile QA".
- **General (horizontal)** - works across many fields: agent platforms, frameworks, sandboxes/VMs for agents,
  agent observability/evals/security, general computer-use or browser agents, no-code agent builders.
  State what layer it is: "Agent infrastructure", "Agent platform", "General-purpose agent", "Agent dev tools".

When unsure, open the website (WebFetch) and decide. Mark these "(checked site)".

## Step 3 - Group by pattern

Cluster all companies by what they actually do (not just YC tags) - typically 6-12 groups, e.g.
"Vertical AI agents for regulated industries", "Infra for coding agents", "AI-native services firms",
"Robotics & hard tech", "Fintech", "Defense", "Consumer AI". Each group: name, count, 1-line thesis of the pattern.

## Step 4 - Why accepted (per company)

Give 1-3 short reasons, each tied to evidence in the data or website. Use YC's public criteria:
- Founder-market fit / technical founders (only if stated in description or site)
- Big or fast-growing market; "why now" (new model capability, regulation, cost drop)
- Replaces expensive human labor or a legacy incumbent
- Early traction / customers / revenue (only if stated)
- Fits YC's Requests for Startups (fetch https://www.ycombinator.com/rfs for the current list)

Never invent traction or founder facts. Say that this is an inferred reading of public info - YC does not publish reasons.

## Step 5 - YC direction

Use `data/trends.json` to compare against previous batches:
- AI share, agentic share, niche-vs-general agentic split, B2B vs consumer, hardware/robotics, team size, regions
- Tags rising/falling (compare counts normalized by batch size)
- Which RFS themes show up most
Conclude with 3-5 bullets: "YC is leaning into...", "YC is moving away from...", "Gaps / underserved areas".

## Step 6 - Report

Save your decisions for every company (no gaps) to `./results/<batch>/03-classification.md` as a markdown table:

```
| idx | company | group | agentic | field or layer | why accepted |
|---|---|---|---|---|---|
| 0 | Acyclic Labs | A | G | Agent infrastructure - parallel swarms | Open-source primitives + managed platform |
```
- idx = position in data/companies.json (0-based)
- group: A=Agent infra & dev tools, V=Vertical AI agents, S=AI-native services, C=Coding/testing/security agents,
  R=Robotics & physical AI, H=Hard tech (defense/aerospace/energy/manufacturing), B=Bio/health/AI data,
  M=Models/inference/compute, P=Consumer AI, O=Other B2B/fintech
- agentic: N=niche, G=general, -=not agentic
- field: "Field - specific job" for niche, "Layer - what" for general
- Do not use `|` inside cells

Then run:
```bash
python ~/.claude/skills/yc-batch-analyst/scripts/build_report.py results/<batch>
```
This writes `02-report.md` with an overview, a trend table with rising and falling tags, niche and general agentic tables,
and pattern-group tables. **Every company row includes its website link.**

Write your analysis to `./results/<batch>/04-insights.md` with two sections. The script inserts them into the report, so rebuilding never loses them:
```
## Direction
(4-6 bullets: what YC is leaning into, moving away from, gaps)

## Takeaways
## 5. Takeaways for founders applying next
(numbered list)
```
Write 04-insights.md before running build_report.py, or rerun the script after writing it.

## Step 7 - Pattern tutorial (`05-patterns.md`)

Write `./results/<batch>/05-patterns.md`, a **tutorial** that teaches the user to think like a founder and find their own idea.

Pick **8-10 patterns**. Each one is a small group of **3-5 companies** from this batch that share one underlying idea
(not just one tag). Good patterns come from the pattern groups and agentic split, for example "run the back office of
one boring industry", "AI-native services firm", "computers for agents", "the trust layer for agents", "bottleneck after AI coding".

Start the file with "How to use this tutorial" (read one pattern at a time, open 2 websites, do the exercise) and a table of the sections below.
Then, for each pattern, write in this exact order:

1. **Companies table** - `Company | Website (markdown link) | What it does`
2. **The pattern** - one or two sentences on what they share
3. **Why now** - what changed recently (model ability, cost, regulation, crisis)
4. **Why YC funds it** - market size, budget that already exists, defensibility, repeatability (inferred)
5. **Why it's useful to you** - the reusable lesson for a builder
6. **How to find an idea like this** - concrete questions or methods that lead to the user's own version
7. **How to build it right** - numbered first steps, first customer, pricing, what to build first
8. **Traps** - common ways this pattern fails
9. **What to learn** - specific skills plus concrete resources (books, docs, free courses, tools)
10. **Exercise** - one small task the user can do today

End with:
- **The idea framework** - an 8-question table (customer, painful task, what they pay today, why now, why you, smallest sellable version, first 10 customers, how it grows)
- **Three thinking habits** from this batch, each linked back to the pattern numbers
- **Your learning path** - a week-by-week plan

Write it plainly and practically for someone learning: short sentences, concrete examples, no hype. Only use company facts
found in the data or on the websites. Mark "why YC funds it" as inferred. Then rerun `build_report.py` so `00-README.md` lists the file.

## Step 8 - Presentation (`06-patterns-deck.pptx`)

Turn the pattern tutorial into a slide deck: **2 slides per pattern** (slide 1 = the pattern, slide 2 = one company example).

1. Write `./results/<batch>/patterns.json` from the patterns in `05-patterns.md`:
```json
{
  "batch": "Fall 2026",
  "stats": {"companies": 168, "agentic": 89},
  "patterns": [{
    "title": "Run the back office of one boring industry",
    "idea": "1-2 sentences: what the companies share",
    "whyNow": "1 sentence",
    "whyYC": ["3 short bullets"],
    "find": ["3 short bullets: how to find an idea like this"],
    "trap": "short phrase",
    "ex": {"name": "Praxis", "url": "runpraxis.ai", "what": "1 sentence",
           "fit": ["3 short bullets: why it's a strong example"]},
    "others": [["Asakana", "asakana.co"], ["Lark", "larkagents.com"]],
    "exercise": "1 sentence"
  }]
}
```
   Keep it short so it fits the slides: idea under ~140 characters, bullets under ~50, max 4 "others", url without https://.
   Pick as the example the company with the clearest public facts (traction, a crisp description).

2. Build and check (first time only: `npm install --ignore-scripts` inside `scripts/deck/`):
```bash
node ~/.claude/skills/yc-batch-analyst/scripts/deck/build_deck.js results/<batch>
python ~/.claude/skills/yc-batch-analyst/scripts/deck/office/validate.py results/<batch>/06-patterns-deck.pptx
python ~/.claude/skills/yc-batch-analyst/scripts/deck/check_fit.py results/<batch>/06-patterns-deck.pptx
```
   If check_fit reports an overflow, shorten that text in patterns.json and rebuild. The deck also gets a title slide,
   a how-to slide, the 8-question idea test, 3 thinking habits and a 4-week learning path.

3. Rerun `build_report.py` so `00-README.md` lists the deck. If the user asks, copy the deck to their Downloads folder.
