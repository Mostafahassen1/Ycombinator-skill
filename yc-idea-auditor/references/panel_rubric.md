# Grading rubric (shared by all panel graders)

You grade short startup descriptions as a Y Combinator partner would. Each item is anonymized ("[Company]").
Judge **the idea as described**. Ignore writing quality, length and polish. Do not look anything up, do not open
any file other than the ones named in your instructions, and do not try to identify the companies.

## For every item, give 8 grades + veto + overall fit

Grades: **P** = PASS, **W** = WEAK, **F** = FAIL.

| Column | Criterion | PASS means |
|---|---|---|
| customer | Specific customer | A clear buyer: a job title in an industry, or a sharp consumer segment |
| pain | Painful, frequent problem with existing spend | Someone pays for this today with salaries, fees or tools |
| why_now | Why now | A **specific** new capability, cost drop, regulation or crisis makes it newly possible. Generic "AI/LLMs got better" = W |
| defensibility | Defensibility | Proprietary data, workflow lock-in, deep integrations, network effects, or hard tech |
| market | Market size | Credible path to a $1B+ revenue market |
| distribution | Distribution | Clear, cheap path to the first 10 customers |
| model | Business model | Clear way to charge; gross margin can exceed ~60% (or a services margin that rises with AI) |
| speed | Speed to proof | Could show real usage or revenue within 3 months |

**veto** (leave empty if none): `wrapper` (a frontier lab or incumbent could ship it as a feature in weeks; nothing
proprietary), `spam` (gaming a platform), `churn` (users leave once a one-off need ends), `payer` (nobody with a budget
pays; includes hobby/side projects with no business model), `illegal`.

**yc_fit** (integer 0-10): your overall judgment of how likely YC would be to fund this as a company today.

## Output format

CSV with this exact header, one row per item id, every id present, no extra commentary in the file:
```
id,customer,pain,why_now,defensibility,market,distribution,model,speed,veto,yc_fit
1,P,W,W,F,P,W,P,P,,6
```
