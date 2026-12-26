# Ycombinator-skill

Two [Claude Code](https://claude.com/claude-code) skills for founders who want to understand what Y Combinator funds and test their own idea against it.

| Skill | Question it answers |
|---|---|
| [`yc-batch-analyst`](yc-batch-analyst/SKILL.md) | What is YC funding right now, and where is it heading? |
| [`yc-idea-auditor`](yc-idea-auditor/SKILL.md) | Does my idea fit what YC funds, and how do I make it stronger? |

**No idea yet?** Start with `yc-batch-analyst` to see the trends. **Already have one?** Go straight to `yc-idea-auditor`.

## Install

You need Claude Code and Python 3. Node.js is only needed for the slide deck.

```bash
git clone https://github.com/Mostafahassen1/Ycombinator-skill.git
mkdir -p ~/.claude/skills
cp -r Ycombinator-skill/yc-batch-analyst Ycombinator-skill/yc-idea-auditor ~/.claude/skills/
pip install fastembed numpy
```

On Windows, run these in Git Bash.

- `fastembed` powers the search by meaning. Without it, the idea auditor falls back to keyword search.
- The first idea audit builds a local search index, which takes a few minutes. Later audits reuse it.
- No API key is needed for the scripts.

For the optional slide deck:

```bash
pip install python-pptx Pillow defusedxml lxml
cd ~/.claude/skills/yc-batch-analyst/scripts/deck && npm install --ignore-scripts
```

The deck's text-fit check reads Windows fonts, so that check runs on Windows only.

## yc-batch-analyst

```
/yc-batch-analyst
/yc-batch-analyst Summer 2026
```

With no batch name, it uses the newest batch with at least 30 companies listed. That batch may still be filling up, so name an earlier one if you want a complete picture. It then:

1. Downloads every company in the batch, plus the previous batches for comparison.
2. Decides which companies are agentic AI, and whether each is **niche** (one field) or **general** (many fields).
3. Groups all the companies into patterns.
4. Gives likely reasons each one was accepted, based on public information.
5. Compares the batch with earlier ones to show what is rising and falling.
6. Writes a report, a tutorial for finding your own idea, and a slide deck.

Results are saved in `results/<batch>/`:

| File | Contents |
|---|---|
| `00-README.md` | Reading guide |
| `01-summary.md` | Key numbers |
| `02-report.md` | Full report, with a website link for every company |
| `03-classification.md` | Group, agentic type and likely reasons for each company |
| `04-insights.md` | YC's direction and takeaways for founders |
| `05-patterns.md` | Tutorial: 8-10 patterns, with exercises |
| `06-patterns-deck.pptx` | The patterns as slides |

## yc-idea-auditor

```
/yc-idea-auditor AI agents that handle insurance billing for dental clinics
```

1. **Asks about gaps.** It asks only about what your pitch leaves out, then shows an idea card for you to confirm. Say "quick audit" to skip the questions.
2. **Gathers evidence.** It searches YC companies for similar ones, and looks for competitors and failed startups.
3. **Scores the idea.** You get two scores out of 10: **Product Utility** (would people love it?) and **YC Venture Viability** (could it become a company YC wants?).
4. **Finds the weak points.** It checks 7 fatal flaws, grades 10 criteria and stress-tests the unit economics.
5. **Rebuilds the idea.** It proposes a stronger version and shows how the scores change.
6. **Prepares you to apply.** You get a 90-day MVP plan, draft YC application answers and the 3 hardest interview questions.

When Claude can use subagents, three of them (a skeptic, a believer and a domain expert) grade the idea separately, which makes the score more stable.

The audit is saved to `results/ideas/<idea>/audit.md`, and `results/ideas/index.md` compares every idea you have audited.

### How far to trust the score

The scoring was backtested on 261 YC companies with their names and outcomes hidden:

| Companies | Count | AUC |
|---|---|---|
| 2021-2022 | 60 | 0.70 |
| 2023 | 78 | 0.79 |
| 2024-2026 | 123 | 0.77 |

AUC measures how well the score ranks successes above failures: 0.5 is a coin flip and 1.0 is perfect. So the score is a real but modest signal. For companies from 2023 on, "success" means early signs such as team size, not an exit.

The full method, results and limits are in [`SKILL.md`](yc-idea-auditor/SKILL.md), and the test data is in [`evals/`](yc-idea-auditor/evals).

To rerun the search tests:

```bash
python ~/.claude/skills/yc-idea-auditor/evals/run_evals.py
python ~/.claude/skills/yc-idea-auditor/evals/run_evals.py --set heldout
```

The raw Hacker News posts used to build one test set are not included, so `evals/panel_build.py` cannot be rerun from this repo. The finished test set and its grades are included.

## Limits

- YC does not publish why it accepts or rejects companies. The reasons given are inferred from public information.
- A high score does not mean YC will accept you, and a low score does not mean the idea will fail.
- Company data comes from the unofficial [yc-oss API](https://github.com/yc-oss/api), which mirrors YC's public directory.

This project is not affiliated with or endorsed by Y Combinator.

## Third-party code

`yc-batch-analyst/scripts/deck/office/` comes from Anthropic's `pptx` skill and is under the Apache License 2.0. See its [LICENSE.txt](yc-batch-analyst/scripts/deck/office/LICENSE.txt).
