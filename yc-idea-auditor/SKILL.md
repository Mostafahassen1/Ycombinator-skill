---
name: yc-idea-auditor
description: Audit a startup idea the way a YC Group Partner would - score it, check it against what YC actually funded in the last 5 batches, find competitors and dead startups, list fatal flaws, stress-test the unit economics, then re-engineer it into a stronger version with a 90-day MVP plan, YC application answers and the hardest interview questions. Use when the user pitches or describes a startup idea and asks if YC would accept it, how to improve it, whether it's a good idea, or says "audit my idea".
---

# YC Idea Auditor

Goal: tell the user honestly whether their idea fits what YC funds **right now**, why, and how to make it stronger.
Write the report in **English**. Be direct: no false politeness, no hype. Every claim about YC must come from
the evidence step or a cited source; everything else is labeled as your judgment.

You cannot predict an individual YC decision. Give a **fit score and a likelihood band**, never "YC will accept this".

## Operating rules

1. **Two separate scores.** Product Utility (X/10: would users love and use it?) and YC Venture Viability (Y/10: can it
   become a large, fast-growing company YC wants?). A useful product can be a bad venture, and the report must say so.
2. **Hard veto gates.** If any applies, cap Venture Viability at the number shown, whatever else scores well:
   | Gate | Test | Cap |
   |---|---|---|
   | Thin wrapper | A frontier lab (OpenAI, Google, Anthropic) or an incumbent could ship it as a feature in weeks; no proprietary data, workflow or integration | 3 |
   | Spam / arbitrage | Value comes from gaming a platform (SEO spam, ad arbitrage, mass outreach, scraping against ToS) | 2 |
   | Structural churn | Users leave by design once a one-off need ends (one exam, one wedding, one move) with no repeat use | 3 |
   | No payer | Nobody with a budget pays: no business budget, no consumer willingness to pay, no ads model at scale | 3 |
   | Illegal / unsafe | Core value requires breaking laws, privacy rules or safety norms | 1 |
3. **Evidence over opinion.** Run the intake (Phase -1) first, then Phase 2 before scoring. If the user skips the intake,
   make the most reasonable reading, state your assumptions at the top, and list the questions that would change the verdict.
4. **Assumptions are labeled.** Every number in unit economics is marked `(assumption)` or cites a source.
5. **Don't force B2B.** Shift to B2B only when consumer economics fail. YC's RFS explicitly asks for consumer AI.

## Phase -1 - Dynamic intake and the idea card

Goal: understand the whole idea before judging it. The **questions are dynamic; the checklist and the output are fixed.**
Different conversations about the same idea must end in the same idea card (`references/idea_card.md`), and every later
phase grades the card, never the raw chat. This is what keeps scores stable when people describe the same idea in
different words.

1. **Map the description to the card.** For each core field (customer/payer, problem, current solution & spend,
   product, why now, founder edge, proof so far), mark it clear, vague or missing using the "clear enough" tests in
   `references/idea_card.md`. Guess the likely track (Phase 0) and add the track's extra fields:
   | Track | Extra fields |
   |---|---|
   | T10 health, T14 fintech, legal or insurance work | Regulation and compliance; who is liable when it's wrong |
   | T8 robotics, T9 hard tech, T12 devices | Cost to build a unit, supply chain, time to first deployment |
   | T14 marketplaces | Which side you win first, and how |
   | T12 consumer, T13 EdTech | Why users come back weekly; who pays if not the user |
   | Any agentic idea (T1-T6) | What the agent does without a human; what happens when it's wrong |
2. **If everything is clear, skip to step 5.** A detailed pitch may need zero questions.
3. **Ask only about gaps**, in a normal chat message, then stop and wait for the reply:
   - 3-4 questions per round, most important first (customer and current spend first, founder edge and proof last).
   - Questions written for *this* idea, not generic ("Who signs the check at a dental clinic: the owner or the office
     manager?" beats "Who is your customer?"). Offer 2-3 example answers when that makes answering easier.
   - Never ask what you can work out yourself: market size, competitors, YC peers and pricing benchmarks come from the
     evidence step.
   - Start the message with a progress line, e.g. `Vision: 4/8 clear` and a one-line reason you're asking.
4. **Follow up on vague answers** ("You said 'businesses'. Which kind, and who pays?"), then repeat step 3.
   **Limits:** at most 3 rounds and about 12 questions in total. The total varies with the idea: often 2-6, sometimes
   10-11. Stop when every field is clear, when the limit is reached, or when the user says "enough" / "just audit it".
   "I don't know" is a valid answer: mark the field `unknown`; it is graded WEAK, never FAIL by itself.
5. **Show the idea card and ask for a one-line confirmation** ("Correct anything, or say go"). Apply corrections,
   save it as `results/ideas/<idea-slug>/idea_card.md`, and only then start Phase 0.

If the user says up front "no questions" or "quick audit", skip the questions: fill the card with labeled assumptions,
show it in the report, and note that the score has more uncertainty.

## Phase 0 - Track routing

Classify into one primary track (and an optional secondary). Tracks follow the patterns found in recent YC batches:

| # | Track | Typical YC pattern |
|---|---|---|
| T1 | Vertical AI agents | Agents that run one industry's back office end to end (law, dental, insurance, distribution) |
| T2 | AI-native services | Become the service firm (billing, brokerage, claims); sell the outcome, AI does the work |
| T3 | Horizontal agents & agent platforms | General agents or platforms that build/run agents across many fields |
| T4 | Agent infrastructure | Compute, state, connectors, browsers, data and search *for* agents |
| T5 | Agent trust, evals & security | Observability, testing, control, red-teaming of agents |
| T6 | DevTools & coding/testing agents | Coding, QA, SRE, security-engineering agents and developer tools |
| T7 | Cybersecurity & identity | Security products, fraud, proving you're human |
| T8 | Robotics & physical AI | Robots, robot data, sim/evals, actuators |
| T9 | Hard tech: defense, aerospace, energy, manufacturing | Atoms; often tied to defense or AI power demand |
| T10 | Bio, health & AI training data | Science, clinical, data and RL environments for labs |
| T11 | Models, inference & compute | Specialized models, cheaper inference, GPU clouds |
| T12 | Consumer AI & agent devices | Consumer apps/devices built around personal agents |
| T13 | EdTech | Learning products (note: YC funded ~1 in 2026; RFS asks for "The Primer", kids 4-10) |
| T14 | Fintech & marketplaces | Payments, lending, stablecoins, two-sided markets |

Also note **agentic scope**: if the idea is an AI agent, is it **Niche** (one field: name it) or **General** (many fields: name the layer)?

## Phase 1 - First verdict

Give an initial X/10 and Y/10 with one sentence each, apply the veto gates, and state the 1-line reason a YC partner would
lean in or pass. This is revised after Phase 4.

## Phase 2 - YC evidence (last 5 batches)

Run the evidence script with the idea, 5-10 domain keywords/synonyms, and **core terms** (`--must`):
```bash
python ~/.claude/skills/yc-idea-auditor/scripts/yc_evidence.py --idea "<one-sentence idea>" \
  --keywords "<synonym>,<multi word term>,..." --must "<core term>,<core term>,..." --out results/ideas/<idea-slug>
```
- `--must` = the 3-6 words that define the space (e.g. `freight,trucking,carrier` or `reading,phonics,literacy,tutor`).
  A company only counts if it contains at least one. **Always pass it**: without it, generic words ("parents",
  "content", "operations") pull in unrelated companies.
- Don't put generic words (customers, platform, operations, parents) in `--must`.
- Search is **hybrid** by default: a local embedding model (meaning, not exact words) finds candidates over all
  ~6,300 YC companies, `--must` filters them, keyword overlap breaks ties. First run builds the index (~6 min); later
  runs reuse it. If `fastembed` isn't installed (`pip install fastembed`), it falls back to keyword search; say so.
- The output also lists **older similar YC companies** (useful history even when recent batches have none) and the
  data date; put the data date in the report.

It writes `evidence.md` / `evidence.json`: similar companies per batch, closest matches with websites, all-time counts
by year, and inactive (dead) YC companies in the space. The script errs toward recall, so **read every match and drop
false positives** before using any count. List what you dropped in the report. If matches look thin, rerun with better
keywords. If a batch year looks tiny (e.g. a partial upcoming batch), ignore it in the trend.

Then check, and report each as a short finding:
1. **Similar funded companies** - list the real ones (name, batch, website, how they differ from the user's idea).
2. **Saturation** - count **direct** YC peers (after cleanup) **plus funded non-YC competitors** from step 6.
   0 = unproven or out of favor; 1-4 = validated, room left; 5+ = crowded *or* a category YC is betting on. Decide which,
   and say what the user must do differently to stand out.
3. **Trend** - similar-per-batch and all-time-by-year: rising, flat or falling.
4. **Pattern match** - compare with the patterns in the latest `results/*/05-patterns.md` from the yc-batch-analyst skill
   if present, else `references/patterns.md`. Name the pattern(s) the idea fits, or say it fits none.
5. **RFS match** - fetch https://www.ycombinator.com/rfs and name any request the idea matches.
6. **Market and competitors** - 2-4 web searches: direct competitors (incl. funded non-YC), incumbents, and whether
   a frontier lab already ships this.

## Phase 3 - Graveyard and tarpits

- **Graveyard**: dead startups in this space (from `inactive_similar` plus web search), and *why* they died.
  Only state a death and its cause if a source confirms it in this audit; otherwise say "couldn't verify" and don't rely on it.
  `inactive_similar` only means YC lists the company as inactive; check before calling it dead (some were acquired or renamed).
  Verified examples: Chegg (revenue -30% and 22% layoffs in 2025 as students moved to free AI), Convoy (digital freight
  broker, shut down 2023 after the freight downturn), Byju's (edtech growth-at-all-costs collapse).
- **Tarpit test**: an idea is a tarpit if it seems obviously good, many smart people tried it, and it keeps failing for a
  structural reason (e.g. social apps for events, restaurant-discovery apps, generic AI tutors, "LinkedIn for X").
  Say if it's a tarpit and what structural reason to beat.

## Phase 4 - Fatal flaws and the diagnostic matrix

**7 fatal flaws** - mark each Present / Partial / Absent with one line of evidence:
1. No urgent pain (vitamin, not painkiller)
2. No one with budget pays
3. Commodity / wrapper - a lab or incumbent ships it
4. Tarpit - many tried, structural reason they fail
5. Structural churn - no repeat use
6. Distribution trap - can't reach customers cheaply (school districts, enterprise-only, regulated sales)
7. Bad timing - no "why now", or too early for the market

**10-point YC diagnostic matrix** (deterministic, **calibrated weights v2**): grade each PASS = 10, WEAK = 5, FAIL = 0,
multiply by the weight, sum, and divide by 10.5 → matrix score /10.

| # | Criterion | Weight | PASS means |
|---|---|---|---|
| 1 | Specific customer | 1 | A job title in an industry, or a sharp consumer segment |
| 2 | Painful, frequent problem with existing spend | **1.5** | Paid today with salary, fees or tools |
| 3 | Why now | **2** | A **specific** new capability, cost drop, regulation or crisis that makes this newly possible. Generic "LLMs got better / AI agents exist" = WEAK (since 2023 almost every pitch says it, and it stopped predicting success) |
| 4 | Defensibility | **1.5** | Proprietary data, workflow lock-in, integrations, network effects, hard tech |
| 5 | Market size | 1 | Credible path to $1B+ revenue market |
| 6 | Founder-market fit | 1 | Founders did the job / know the domain, from the card's "Founder edge" (unknown = WEAK) |
| 7 | Distribution | **0.5** | Clear path to the first 10 customers in weeks |
| 8 | Business model | 1 | Clear pricing; gross margin can exceed ~60% (or services margin rising with AI) |
| 9 | YC evidence fit | 1 | Matches a funded pattern, rising trend or an RFS item (from Phase 2). **Crowding rule:** if the pitch states no wedge that peers lack, saturation 5-7 = WEAK and 8+ = FAIL, even if the pattern fits |
| 10 | Speed to proof | **0** (report it, don't score it) | Can show real usage or revenue within 3 months |

Show the matrix as a table with Grade, Points (grade x weight) and the total. **Why these weights:** a blind backtest on
60 YC companies from 2021-2022 (see Calibration below) found "why now" the strongest predictor of success, defensibility
and pain next, distribution a coin flip, and "speed to proof" pointing the wrong way (ideas quick to build were easy to
copy and failed more often). Don't change weights without rerunning the backtest.

**Partner panel (required when you can spawn subagents):** a single grader's score moves by ~0.7 points between
independent runs (tested); the 3-agent panel average moves by only ~0.2. So grade the matrix with **3 separate
subagents**, launched in parallel, each given **the confirmed idea card** (not the chat), the Phase 2-3 evidence
summary, and `references/panel_rubric.md`:
- **Skeptic**: hunts for flaws and risks; defaults to W/F unless the evidence earns P.
- **Believer**: looks for strengths and upside; gives the benefit of the doubt where plausible.
- **Domain expert**: judges realism in this specific market (buyers, sales cycle, regulation, incumbents, budgets).

Each returns the 8 criterion grades, a veto (or none), `yc_fit` 0-10, and one line of reasoning per criterion.
Tell them to grade independently and not to soften toward a middle view. Then:
- **Grade per criterion** = the majority grade (if all three differ, use W). Founder fit (6) and YC evidence fit (9) are
  graded by you from the intake and Phase 2, not by the panel.
- **Veto applies only if 2 of 3 panelists flag it** (single-grader veto calls flipped in ~9% of retests).
- **Y** = the weighted matrix of the majority grades. Also report the **panel's average yc_fit** next to Y: it was the
  best single predictor of early outcomes in testing (AUC 0.75).
- Show a small panel table (each panelist's score, yc_fit, and veto) and the **spread**. If the panelists' matrix scores
  differ by more than 2 points, say where they disagree and why; that disagreement is information for the founder.
If you can't spawn subagents, grade alone and state that the score has roughly ±0.7 run-to-run noise.

**Final scores**: Venture Viability Y = matrix score, then apply veto caps. Don't adjust Y by hand; if something feels
under-weighted, fix the grade of the criterion it belongs to and say why. Round to one decimal.
Product Utility X stays your judgment (explain it). **Likelihood band** from final Y: 0-3 Low, 4-5 Below average,
6-7 Competitive, 8-10 Strong.

**What the bands mean (calibration):** blind backtest on 261 YC companies. Post-2023 (201 companies, 2023-2026,
early outcomes): **Strong ≈ 85%** early success, **Competitive ≈ 50%**, **Below average ≈ 40%** (small n); vetoed
ideas failed 6 of 7 times. 2021-2022 (60 companies, long-term outcomes): ~33% / ~60% / ~64%. The score is a real but
modest signal (AUC ≈ 0.77 post-2023, 0.70 for 2021-22). Say this when you give the band; never present it as a
prediction of acceptance or success for one company.

## Phase 5 - Unit economics stress-test

Table for **1,000 customers/users**, current version vs. re-engineered version (Phase 6). Rows: price/ACV, monthly churn,
CAC, gross margin, LTV (= monthly revenue per customer x gross margin / monthly churn; for annual contracts convert
churn to monthly first), LTV:CAC, annual revenue. Show the LTV arithmetic in the cell. Label every input `(assumption)` or cite it.
Flag the version that fails (e.g. LTV:CAC < 3, churn > 8%/month for consumer, > 2%/month for B2B).

## Phase 6 - Re-engineering playbook (5 pillars)

Rebuild the idea toward what YC funds, tied to a real pattern from Phase 2. Cover all 5:
1. **Customer & payer** - who pays from which existing budget (shift B2C -> B2B only if consumer economics failed)
2. **Wedge** - the one painful step to own first
3. **Moat** - turn a wrapper into a system: proprietary data loop, deterministic workflow/sandbox/simulator, integrations
4. **Labor or outcome capture** - replace paid work or sell the outcome, priced against that cost
5. **Compounding** - network effects or data that make the product better with each customer

Add 2-3 **track-specific moves** (examples: T1/T2 integrate with the industry's system of record; T4/T5 open-source core +
hosted; T8/T9 secure pilot contracts/LOIs before building; T12 measure daily use, not downloads; T13 target kids 4-10 or
paid workforce training, never a generic student chatbot).

## Phase 7 - Pitch transformation

Side-by-side table: Original pitch vs. Re-engineered pitch (one-liner, customer, wedge, pricing, moat, why now).
Then a **score delta table**: X, Y, and every matrix criterion whose grade changes, before -> after. The re-engineered Y
must equal the re-graded matrix (don't just assert a higher number).

## Phase 8 - Launch kit

1. **90-day MVP wedge plan** - weeks 1-2, 3-6, 7-12, each with a concrete goal and a success metric.
2. **YC application answers** (for the re-engineered idea), written in plain founder voice:
   - Describe what your company does in 50 characters or less.
   - What is your company going to make?
   - Why did you pick this idea? Do you have domain expertise? How do you know people need it?
   - Who are your competitors? What do you understand about your business that they don't?
   - How will you make money? How much could you make?
   Use `[brackets]` for facts only the founder knows (traction, background). Never invent them.
3. **Top 3 YC interview kill-shot questions** a partner would ask about *this* idea, each with a 15-second answer.

## Output

Write `results/ideas/<idea-slug>/audit.md` (same folder as the evidence files), starting with this scorecard:

```
# <Idea name> - YC Idea Audit
| | Score |
|---|---|
| Product Utility | X/10 |
| YC Venture Viability | Y/10 (veto: none / <gate>) |
| Likelihood band | Low / Below average / Competitive / Strong |
| Track | T# <name> (agentic: Niche - <field> / General - <layer> / no) |
| Re-engineered Viability | Y'/10 |
**Verdict in one sentence.**
```
Then: **the idea card** (with each field's status: clear / assumed / unknown), Assumptions & open questions,
Phases 1-8 in order, and Sources (links). Keep it skimmable: tables and short bullets.
Fields marked `unknown` or `assumed` that could change the verdict go into "open questions", each with what would
change if the answer were different.

Then add or update the idea's row in `results/ideas/index.md` (create it if missing), so all audited ideas can be compared:
`| Idea | Track | Utility | Viability | Band | Re-engineered | Top fix | Audit |`

Give the user the scorecard and the top 3 changes in chat, with a link to the file.

## Panel validation (YC vs non-YC, 3 independent agents)

`evals/panel_build.py` builds a blind set of YC companies (2024-2026) and non-YC startups (Hacker News "Show HN"
launches, startup-like, YC names and domains removed), all rewritten into one neutral format, with 10 hidden duplicates.
Three separate agents (skeptic, believer, expert) graded it plus the 2024-2026 outcome set; `evals/panel_score.py` and
`evals/panel_retest.py` score the results (the answer keys live outside the evals folder during grading).

| Test | Result |
|---|---|
| YC vs non-YC separation (96 ideas) | each grader AUC 0.91-0.92, **panel 0.93** (yc_fit 0.94); "mentions AI" alone = 0.67 |
| Same, among AI ideas only (n=41) | panel AUC 0.88, so it judges more than "is it AI?" |
| Agreement between graders | Spearman 0.89-0.93; exact grade match 69-81%; levels differ (skeptic avg 3.9, believer 5.5, expert 4.8) |
| Consistency, same session (10 hidden duplicates) | 28 of 30 pairs graded identically |
| **Consistency, separate sessions (skeptic re-run)** | single grader avg diff **0.71** (51% within 0.5); **panel avg 0.20 (89% within 0.5)** with a majority veto |
| AI bias | none toward AI within YC companies (AI 5.5-7.7 vs other 6.2-7.7) |
| 2024-2026 outcomes (123) | panel matrix AUC 0.70, **panel yc_fit 0.75**; earlier single grader 0.73 |

Honest limits: the non-YC set is Show HN launches, which include side projects, so it's an easier contrast than "serious
founders YC rejected" (YC doesn't publish rejections); the panel members are the same model with different instructions,
so they share blind spots; outcome labels for 2024-2026 are early signals.

## Quality checks (run after changing anything in scripts/)

```bash
python ~/.claude/skills/yc-idea-auditor/evals/run_evals.py                 # 32 retrieval cases, must all pass
python ~/.claude/skills/yc-idea-auditor/evals/run_evals.py --set heldout   # 12 cases never used for tuning
```
Search results (v2, hybrid): 32/32 tuning cases, 12/12 held-out cases, right company in the top 10 for 87% / 100%.
Never tune thresholds on the held-out set; add new held-out cases instead.

## Calibration (backtest)

`evals/backtest.py` samples YC companies whose outcome is known, hides names/status/size, removes sentences that leak
the outcome ("acquired", "1,600+ teams use", funding rounds, awards, traction numbers), and asks for blind matrix grades;
`score` measures how well grades predict success.

```bash
python evals/backtest.py sample --profile young --team 15 --years 2024,2025,2026 --n 0 --name backtest_2024_26
python evals/backtest.py score --name backtest_2024_26
```
Profiles: `mature` (acquired/public/top company/50+ staff vs shut down; for companies 4+ years old) and `young`
(active with `--team`+ staff vs shut down; acquired is excluded as ambiguous this early).

| Set | Companies | Outcome | AUC (v2 weights) | Top predictors |
|---|---|---|---|---|
| 2021-2022 | 60 | long-term | 0.70 | why now 0.72, defensibility, pain |
| 2023 | 78 | early (25+ staff) | 0.79 | pain 0.76, market 0.72, defensibility 0.68 |
| 2024-2026 | 123 | early (15+ staff) | 0.77 | pain 0.72, market 0.67, defensibility 0.63 |

What the backtests show:
- **v2 weights win in both eras** (cross-validated against equal weights and a pain/market-heavy variant), so they stay.
- **Since 2023, pain and market size are the strongest single signals.** "Why now" dropped from 0.72 to ~0.6 because
  nearly every pitch now claims an AI "why now"; grade it strictly (see criterion 3).
- **Speed to proof points the wrong way in every era** (0.35-0.43): easy-to-build ideas are easy to copy.
- **Distribution is a coin flip in every era** (0.41-0.47).
- Limits: one grader; post-2023 outcomes are early signals (team growth, shutdowns), not exits; some profile text may
  still hint at outcomes. Rerun with new seeds as companies mature (every 6-12 months) before changing weights.
