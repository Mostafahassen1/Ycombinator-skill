"""Backtest: do the audit's matrix grades predict real YC outcomes?

Step 1  python backtest.py sample [--n 30] [--years 2021,2022] [--seed 11]
        Writes backtest/blind.md (what the grader sees: no names, status, size or website)
        and backtest/labels.json (hidden outcomes). Grade blind.md WITHOUT reading labels.json.
Step 2  Fill backtest/grades.csv:  id,customer,pain,why_now,defensibility,market,distribution,model,speed,veto
        Grades: P (PASS=10), W (WEAK=5), F (FAIL=0). veto: blank or the gate name (wrapper/spam/churn/payer/illegal).
Step 3  python backtest.py score
        Prints AUC of the total and of each criterion (0.5 = coin flip, 1.0 = perfect), plus veto precision.

Outcome labels: success = Acquired / Public / YC top company / Active with 50+ staff; failure = Inactive.
Active companies with <50 staff are excluded as undecided.
"""
import argparse
import csv
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "backtest")
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
CRIT = ["customer", "pain", "why_now", "defensibility", "market", "distribution", "model", "speed"]
PTS = {"P": 10, "W": 5, "F": 0}


def outcome(c, profile="mature", team=15):
    if profile == "young":
        # Young companies (1-2 years old): early traction vs fast failure. Acquired is ambiguous
        # this early (often a small acqui-hire), so it is excluded.
        if c.get("status") == "Active" and (c.get("team_size") or 0) >= team:
            return 1
        if c.get("status") == "Inactive":
            return 0
        return None
    if c.get("status") in ("Acquired", "Public") or c.get("top_company"):
        return 1
    if c.get("status") == "Active" and (c.get("team_size") or 0) >= 50:
        return 1
    if c.get("status") == "Inactive":
        return 0
    return None


# Survivors keep editing their profiles ("acquired by", "used by 500+ companies", awards); dead companies'
# profiles stay frozen. Sentences with these cues leak the outcome, so they are removed before grading.
OUTCOME_CUES = re.compile(
    r"acquir|award|market leader|leading|most popular|trusted by|used by|backed by|raised|funding|series [a-d]|"
    r"customers|companies use|clients|users|downloads|revenue|arr\b|mrr\b|grow(ing|th)? \d|\d+ ?%|\d[\d,.]*\s?(k|m|bn|million|billion)\b|"
    r"gartner|forbes|world economic|hall of|y ?combinator|\byc\b|we (were|made)|was a|shut|pivot|now part of|formerly|dba|"
    r"teams use|round|led by|contracts?\b|top \d|#1|helped (more than|over)|thousands of|hundreds of|largest|"
    r"product.market fit|profitable|tripl|doubl|scaling (very )?fast|live with|in production by|partnered with",
    re.I)


def blind_text(c, limit=380):
    names = [n for n in [c.get("name")] + (c.get("former_names") or []) if n]
    first_word = [n.split()[0] for n in names if len(n.split()[0]) > 3]
    sentences = re.split(r"(?<=[.!?])\s+|\n+", f"{c.get('one_liner') or ''}. {c.get('long_description') or ''}")
    kept = [s for s in sentences if s.strip() and not OUTCOME_CUES.search(s)]
    text = " ".join(kept)
    for name in names + first_word:
        text = re.sub(r"\b" + re.escape(name) + r"\b", "[Company]", text, flags=re.I)
    text = re.sub(r"https?://\S+|\S+\.(com|ai|io|co)\b", "[link]", text)
    return " ".join(text.split())[:limit]


def sample(a):
    from yc_evidence import load
    years = a.years.split(",")
    oc = lambda c: outcome(c, a.profile, a.team)  # noqa: E731
    pool = [c for c in load() if any(y in (c.get("batch") or "") for y in years)
            and len(c.get("long_description") or "") >= 250 and oc(c) is not None]
    rnd = random.Random(a.seed)
    w_all, l_all = [c for c in pool if oc(c) == 1], [c for c in pool if oc(c) == 0]
    wins = w_all if a.n == 0 else rnd.sample(w_all, min(a.n, len(w_all)))
    losses = l_all if a.n == 0 else rnd.sample(l_all, min(a.n, len(l_all)))
    rows = wins + losses
    rnd.shuffle(rows)
    os.makedirs(OUT, exist_ok=True)
    labels, lines = {}, ["# Blind backtest set", "", "Grade each idea with the audit matrix. Do not look up the companies.", ""]
    for k, c in enumerate(rows, 1):
        labels[k] = {"name": c["name"], "batch": c["batch"], "status": c.get("status"),
                     "team_size": c.get("team_size"), "top": bool(c.get("top_company")), "success": oc(c)}
        lines.append(f"**{k}.** ({c['batch'][-4:]}) {blind_text(c)}")
        lines.append("")
    open(os.path.join(OUT, "blind.md"), "w", encoding="utf-8").write("\n".join(lines))
    json.dump(labels, open(os.path.join(OUT, "labels.json"), "w", encoding="utf-8"), indent=1)
    json.dump({"years": a.years, "profile": a.profile, "team": a.team, "seed": a.seed},
              open(os.path.join(OUT, "config.json"), "w"))
    print(f"Wrote {len(rows)} blind cases ({len(wins)} success / {len(losses)} failure) to {OUT}")


def auc(scores, ys):
    pos = [s for s, y in zip(scores, ys) if y == 1]
    neg = [s for s, y in zip(scores, ys) if y == 0]
    if not pos or not neg:
        return float("nan")
    wins = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def score(_):
    labels = json.load(open(os.path.join(OUT, "labels.json"), encoding="utf-8"))
    rows = list(csv.DictReader(open(os.path.join(OUT, "grades.csv"), encoding="utf-8")))
    ys = [labels[r["id"]]["success"] for r in rows]
    per = {k: [PTS[r[k].strip().upper()] for r in rows] for k in CRIT}
    total = [sum(per[k][i] for k in CRIT) for i in range(len(rows))]
    capped = [min(t, 30) if r["veto"].strip() else t for t, r in zip(total, rows)]

    print(f"Graded: {len(rows)} ({sum(ys)} success / {len(ys) - sum(ys)} failure)\n")
    print(f"AUC total score        : {auc(total, ys):.2f}")
    print(f"AUC total with veto cap: {auc(capped, ys):.2f}\n")
    print("Per criterion (AUC; >0.55 = useful signal, <0.5 = points the wrong way):")
    res = sorted(((auc(per[k], ys), k) for k in CRIT), reverse=True)
    for v, k in res:
        print(f"  {k:<14} {v:.2f}")
    vetoed = [y for y, r in zip(ys, rows) if r["veto"].strip()]
    if vetoed:
        print(f"\nVetoed ideas: {len(vetoed)}, of which failed: {vetoed.count(0)} ({vetoed.count(0) / len(vetoed):.0%})")
    # Success rate by score band, same cut-offs as the audit's likelihood bands.
    bands = [("Low 0-3", 0, 30), ("Below avg 4-5", 31, 55), ("Competitive 6-7", 56, 75), ("Strong 8-10", 76, 100)]
    print("\nSuccess rate by band (total/8 criteria scaled to 100):")
    for name, lo, hi in bands:
        ids = [y for y, t in zip(ys, capped) if lo <= round(t * 100 / 80) <= hi]
        if ids:
            print(f"  {name:<16} n={len(ids):<3} success {sum(ids) / len(ids):.0%}")
    json.dump({"auc_total": auc(total, ys), "auc_capped": auc(capped, ys), "criteria": {k: v for v, k in res}},
              open(os.path.join(OUT, "result.json"), "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sample", "score"])
    ap.add_argument("--n", type=int, default=30, help="per class; 0 = take all available")
    ap.add_argument("--profile", default="mature", choices=["mature", "young"],
                    help="mature: acquired/public/top/50+ staff vs inactive; young: active with --team+ staff vs inactive")
    ap.add_argument("--team", type=int, default=15)
    ap.add_argument("--name", default="backtest", help="output folder under evals/ (keeps runs separate)")
    ap.add_argument("--years", default="2021,2022")
    ap.add_argument("--seed", type=int, default=23)
    a = ap.parse_args()
    OUT = os.path.join(HERE, a.name)
    sample(a) if a.cmd == "sample" else score(a)
