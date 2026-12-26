"""Test-retest: compare two independent runs of the same grader (separate agent sessions) on set A.

Usage: python panel_retest.py [--a skeptic] [--b skeptic_retest]
Target: average difference < 0.5 on the /10 matrix scale.
"""
import argparse

from panel_score import read, spearman


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", default="skeptic")
    ap.add_argument("--b", default="skeptic_retest")
    x = ap.parse_args()
    A, B = read(x.a, "set_a.csv"), read(x.b, "set_a.csv")
    ids = [i for i in A if i in B]
    dm = [abs(A[i]["m"] - B[i]["m"]) for i in ids]
    df = [abs(A[i]["fit"] - B[i]["fit"]) for i in ids]
    print(f"Test-retest {x.a} vs {x.b} ({len(ids)} items, separate sessions)")
    print(f"  matrix score: avg diff {sum(dm) / len(dm):.2f}/10 | within 0.5: {sum(d < 0.5 for d in dm) / len(dm):.0%} | "
          f"within 1.0: {sum(d <= 1.0 for d in dm) / len(dm):.0%} | max {max(dm):.1f}")
    print(f"  yc_fit: avg diff {sum(df) / len(df):.2f} | Spearman matrix {spearman([A[i]['m'] for i in ids], [B[i]['m'] for i in ids]):.2f}")
    big = sorted(ids, key=lambda i: -abs(A[i]["m"] - B[i]["m"]))[:5]
    print("  largest disagreements (id: run1 -> run2):", ", ".join(f"{i}: {A[i]['m']:.1f}->{B[i]['m']:.1f}" for i in big))


if __name__ == "__main__":
    main()
