"""Score the 3-agent partner panel.

Usage: python panel_score.py --labels-dir <dir with ycnonyc_labels.json and outcomes_2024_26_labels.json>
(after grading, keys are kept in panel/answer_key/ and the backtest_* folders; move them out again before any new grading run)
Reads panel/<grader>/set_a.csv (YC vs non-YC) and set_b.csv (2024-2026 outcomes), plus the hidden answer keys.
Reports: separation (AUC) per grader and for the panel, the "mentions AI" baseline, duplicate consistency,
inter-grader agreement, outcome prediction vs the single-grader backtest, and an AI-bias check.
Writes panel/result.json.
"""
import argparse
import csv
import json
import os
import re
from itertools import combinations

from backtest import auc, PTS, CRIT

HERE = os.path.dirname(os.path.abspath(__file__))
GRADERS = ["skeptic", "believer", "expert"]
W = {"why_now": 2, "pain": 1.5, "defensibility": 1.5, "distribution": 0.5, "speed": 0}  # v2 weights
MAXW = sum(W.get(k, 1) * 10 for k in CRIT)


def matrix10(r):
    s = sum(W.get(k, 1) * PTS[r[k].strip().upper()[:1]] for k in CRIT) * 10 / MAXW
    return min(s, 3.0) if r.get("veto", "").strip() else s


def read(grader, name):
    p = os.path.join(HERE, "panel", grader, name)
    rows = {r["id"].strip(): r for r in csv.DictReader(open(p, encoding="utf-8"))}
    return {k: {"m": matrix10(v), "fit": float(v.get("yc_fit") or 0), "veto": v.get("veto", "").strip(), "raw": v}
            for k, v in rows.items()}


def spearman(a, b):
    def ranks(x):
        order = sorted(range(len(x)), key=lambda i: x[i])
        r = [0.0] * len(x)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--labels-dir", required=True)
    a = ap.parse_args()
    res = {}

    # ---------- Set A: YC vs non-YC ----------
    lab = json.load(open(os.path.join(a.labels_dir, "ycnonyc_labels.json"), encoding="utf-8"))
    A = {g: read(g, "set_a.csv") for g in GRADERS}
    ids = [i for i in lab if all(i in A[g] for g in GRADERS)]
    missing = {g: len(lab) - len([i for i in lab if i in A[g]]) for g in GRADERS}
    first = {}  # use the first occurrence only for separation (duplicates measured separately)
    for i in ids:
        first.setdefault(lab[i]["ref"], i)
    uniq = list(first.values())
    y = [1 if lab[i]["src"] == "yc" else 0 for i in uniq]
    text = dict(re.findall(r"\*\*(\d+)\.\*\* \(\d{4}\) (.*)", open(os.path.join(HERE, "panel", "set_ycnonyc.md"), encoding="utf-8").read()))
    has_ai = [int(bool(re.search(r"\bAI\b|agent|LLM", text.get(i, "")))) for i in uniq]

    print(f"SET A - YC vs non-YC ({len(uniq)} unique ideas: {sum(y)} YC / {len(y) - sum(y)} non-YC; missing rows {missing})")
    print(f"  Baseline 'mentions AI/agent/LLM' alone: AUC {auc(has_ai, y):.2f}")
    sepA = {}
    for g in GRADERS:
        sepA[g] = (auc([A[g][i]["m"] for i in uniq], y), auc([A[g][i]["fit"] for i in uniq], y))
        print(f"  {g:<9} matrix AUC {sepA[g][0]:.2f} | yc_fit AUC {sepA[g][1]:.2f}")
    pm = [sum(A[g][i]["m"] for g in GRADERS) / 3 for i in uniq]
    pf = [sum(A[g][i]["fit"] for g in GRADERS) / 3 for i in uniq]
    print(f"  PANEL avg matrix AUC {auc(pm, y):.2f} | yc_fit AUC {auc(pf, y):.2f}")
    # Within AI-mentioning ideas only: does the panel still separate? (controls for the AI confound)
    ai_idx = [k for k, v in enumerate(has_ai) if v]
    if len({y[k] for k in ai_idx}) == 2:
        print(f"  PANEL among AI-mentioning ideas only (n={len(ai_idx)}): matrix AUC {auc([pm[k] for k in ai_idx], [y[k] for k in ai_idx]):.2f}"
              f" | yc_fit AUC {auc([pf[k] for k in ai_idx], [y[k] for k in ai_idx]):.2f}")
    res["set_a"] = {"n": len(uniq), "ai_baseline": auc(has_ai, y), "graders": sepA,
                    "panel_matrix": auc(pm, y), "panel_fit": auc(pf, y)}

    # ---------- Consistency on hidden duplicates ----------
    by_ref = {}
    for i in ids:
        by_ref.setdefault(lab[i]["ref"], []).append(i)
    pairs = [tuple(v[:2]) for v in by_ref.values() if len(v) >= 2]
    print(f"\nCONSISTENCY - {len(pairs)} hidden duplicate pairs (target: score difference < 0.5 on the /10 scale)")
    cons = {}
    for g in GRADERS:
        dm = [abs(A[g][p]["m"] - A[g][q]["m"]) for p, q in pairs]
        df = [abs(A[g][p]["fit"] - A[g][q]["fit"]) for p, q in pairs]
        same = sum(all(A[g][p]["raw"][k].strip() == A[g][q]["raw"][k].strip() for k in CRIT) for p, q in pairs)
        cons[g] = {"mean_diff": sum(dm) / len(dm), "within_0.5": sum(d < 0.5 for d in dm) / len(dm),
                   "fit_mean_diff": sum(df) / len(df), "identical_grades": same / len(pairs)}
        print(f"  {g:<9} matrix diff avg {cons[g]['mean_diff']:.2f} (within 0.5: {cons[g]['within_0.5']:.0%}) | "
              f"yc_fit diff avg {cons[g]['fit_mean_diff']:.2f} | identical grades {cons[g]['identical_grades']:.0%}")
    res["consistency"] = cons

    # ---------- Agreement between graders ----------
    print("\nAGREEMENT between graders (Spearman of matrix scores; exact grade agreement per criterion)")
    agree = {}
    for g1, g2 in combinations(GRADERS, 2):
        rho = spearman([A[g1][i]["m"] for i in uniq], [A[g2][i]["m"] for i in uniq])
        exact = sum(A[g1][i]["raw"][k].strip() == A[g2][i]["raw"][k].strip() for i in uniq for k in CRIT) / (len(uniq) * len(CRIT))
        agree[f"{g1}-{g2}"] = {"spearman": rho, "exact": exact}
        print(f"  {g1}-{g2}: Spearman {rho:.2f} | exact grade match {exact:.0%}")
    for g in GRADERS:
        print(f"  {g:<9} average matrix score {sum(A[g][i]['m'] for i in uniq) / len(uniq):.1f}/10, vetoes {sum(1 for i in uniq if A[g][i]['veto'])}")
    res["agreement"] = agree

    # ---------- AI bias ----------
    print("\nAI BIAS - average matrix score, AI-mentioning vs not, within each source")
    for g in GRADERS:
        out = []
        for src in (1, 0):
            ai = [A[g][i]["m"] for k, i in enumerate(uniq) if y[k] == src and has_ai[k]]
            no = [A[g][i]["m"] for k, i in enumerate(uniq) if y[k] == src and not has_ai[k]]
            if ai and no:
                out.append(f"{'YC' if src else 'non-YC'}: AI {sum(ai) / len(ai):.1f} vs other {sum(no) / len(no):.1f}")
        print(f"  {g:<9} " + " | ".join(out))

    # ---------- Set B: outcomes ----------
    labB = json.load(open(os.path.join(a.labels_dir, "outcomes_2024_26_labels.json"), encoding="utf-8"))
    B = {g: read(g, "set_b.csv") for g in GRADERS}
    idsB = [i for i in labB if all(i in B[g] for g in GRADERS)]
    yb = [labB[i]["success"] for i in idsB]
    single = {r["id"]: matrix10(r) for r in csv.DictReader(open(os.path.join(HERE, "backtest_2024_26", "grades.csv"), encoding="utf-8"))}
    print(f"\nSET B - 2024-2026 early outcomes ({len(idsB)} companies: {sum(yb)} success / {len(yb) - sum(yb)} failure)")
    print(f"  single grader (earlier backtest): matrix AUC {auc([single[i] for i in idsB], yb):.2f}")
    sepB = {}
    for g in GRADERS:
        sepB[g] = (auc([B[g][i]["m"] for i in idsB], yb), auc([B[g][i]["fit"] for i in idsB], yb))
        print(f"  {g:<9} matrix AUC {sepB[g][0]:.2f} | yc_fit AUC {sepB[g][1]:.2f}")
    pbm = [sum(B[g][i]["m"] for g in GRADERS) / 3 for i in idsB]
    pbf = [sum(B[g][i]["fit"] for g in GRADERS) / 3 for i in idsB]
    print(f"  PANEL avg matrix AUC {auc(pbm, yb):.2f} | yc_fit AUC {auc(pbf, yb):.2f}")
    print("  Per criterion, panel-average grade (AUC):")
    for k in CRIT:
        v = [sum(PTS[B[g][i]["raw"][k].strip().upper()[:1]] for g in GRADERS) for i in idsB]
        print(f"    {k:<14} {auc(v, yb):.2f}")
    res["set_b"] = {"n": len(idsB), "single": auc([single[i] for i in idsB], yb), "graders": sepB,
                    "panel_matrix": auc(pbm, yb), "panel_fit": auc(pbf, yb)}
    json.dump(res, open(os.path.join(HERE, "panel", "result.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
