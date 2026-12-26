"""Regression tests for the auditor's YC search. Run after every change to yc_evidence.py or yc_index.py.

Usage: python run_evals.py [--mode hybrid|semantic|keyword|all] [-v]

Each case paraphrases a real YC company's idea WITHOUT its exact wording; the search must return the
company in its "similar" set (and must not return companies listed in "forbid").
Searches all YC history so old companies (Stripe, Dropbox) can be tested.
Exit code 1 if any case fails in the selected mode.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
from yc_evidence import load, search  # noqa: E402


def run(cos, cases, mode, verbose):
    passed, sizes, ranks = 0, [], []
    for case in cases:
        similar, ranked = search(cos, case["idea"], case.get("keywords", ""), case.get("must", ""), mode)
        names = [x["c"]["name"] for x in similar]
        pos = {x["c"]["name"]: k + 1 for k, x in enumerate(ranked)}
        problems = []
        for e in case.get("expect", []):
            if e not in names:
                problems.append(f"missing {e} (rank {pos.get(e, '?')})")
            ranks.append(pos.get(e, 9999))
        if "expect_any" in case:
            got = [e for e in case["expect_any"] if e in names]
            if len(got) < case.get("min_any", 1):
                problems.append(f"needs {case.get('min_any', 1)} of {case['expect_any']}, got {got}")
            ranks += [pos.get(e, 9999) for e in case["expect_any"]]
        for f in case.get("forbid", []):
            if f in names:
                problems.append(f"forbidden {f} returned")
        sizes.append(len(names))
        ok = not problems
        passed += ok
        if verbose or not ok:
            print(f"  {'PASS' if ok else 'FAIL'} [{len(names):>3} similar] {case['idea'][:70]}" + ("" if ok else "  -> " + "; ".join(problems)))
    top10 = sum(r <= 10 for r in ranks) / max(len(ranks), 1)
    sizes.sort()
    print(f"{mode:>8}: {passed}/{len(cases)} cases pass | expected company in top 10: {top10:.0%} | "
          f"median similar-set size: {sizes[len(sizes) // 2]} (max {sizes[-1]})")
    return passed == len(cases)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="hybrid", choices=["hybrid", "semantic", "keyword", "all"])
    ap.add_argument("-v", action="store_true")
    ap.add_argument("--set", default="retrieval", choices=["retrieval", "heldout"],
                    help="heldout = cases never used for tuning; report it, never tune on it")
    a = ap.parse_args()
    cases = json.load(open(os.path.join(HERE, f"{a.set}_cases.json"), encoding="utf-8"))
    cos = load()
    modes = ["keyword", "semantic", "hybrid"] if a.mode == "all" else [a.mode]
    results = [run(cos, cases, m, a.v) for m in modes]
    sys.exit(0 if results[-1] else 1)


if __name__ == "__main__":
    main()
