"""Tables of errors.csv and variance.csv for experiments 2 to 5. Written while the run was going, before reading it.
python analyze.py > results-tables.md
"""
import csv, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from run import NEW, OLD

TAG = sys.argv[1] if len(sys.argv) > 1 else ""


def wilcoxon(d):
    """Exact two-sided signed-rank p; the null distribution of the doubled rank sum comes from a convolution."""
    d = np.round(d[np.abs(d) > 1e-9], 9)
    if not len(d): return 1.0
    a = np.abs(d); rank = np.array([2 * (a < x).sum() + (a == x).sum() + 1 for x in a])   # twice the mean rank
    p = np.ones(1)
    for r in rank: p = (np.append(p, np.zeros(r)) + np.append(np.zeros(r), p)) / 2
    s, c = np.arange(len(p)), rank.sum() / 2
    return float(p[np.abs(s - c) >= abs(rank[d > 0].sum() - c) - 1e-9].sum())


assert abs(wilcoxon(np.arange(1., 7)) - 2 / 64) < 1e-12 and abs(wilcoxon(np.array([1., -2, 3])) - .75) < 1e-12
E, info = defaultdict(list), {}
for r in csv.DictReader(open(HERE / f"{TAG}errors.csv")):
    info[r["network"]] = int(r["nodes"]), int(r["n_radii"]) if r["radii"] == "natural" else info.get(r["network"], (0, 0))[1]
    for k in ("boxes_rel", "err_max", "e0", "e2", "e10"): E[r["network"], r["radii"], r["rule"], k].append(float(r[k]))
m = lambda n, rule, k="err_max", rs="natural": float(np.mean(E[n, rs, rule, k]))
have = lambda ns: [n for n in ns if n in info]
MIN, FLO = have([n for n in NEW if n[0] == "m"]), have([n for n in NEW if n[0] == "f"])
ALL = have(OLD) + MIN + FLO


def test(ns, a, b, rs="natural"):
    d = np.array([m(n, a, rs=rs) - m(n, b, rs=rs) for n in ns])
    return d, wilcoxon(d)


def row(label, ns, a, b, rs="natural", p=True):
    d, w = test(ns, a, b, rs)
    print(f"| {label} | {len(d)} | {np.mean([m(n, a, rs=rs) for n in ns]):.3f} | {np.mean([m(n, b, rs=rs) for n in ns]):.3f} | {d.mean():+.3f} | {(d < 0).sum()} | {f'{w:.5f}' if p else ''} |")


H = "| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p |\n|---|---|---|---|---|---|---|"
print(f"## Experiment 2\n\n{H}")
row("1. minimal: fewest, median", MIN, "fewest_200", "median_200")
row("2. flowers: fewest, median", FLO, "fewest_200", "median_200")
row("3. all: MEMB, fewest", MIN + FLO, "memb", "fewest_200")
for a, b in (("fewest_200", "median_200"), ("memb", "fewest_200")):
    for l, s in (("minimal", MIN), ("flowers", FLO)): row(f"log radii, {l}: {a}, {b}", s, a, b, "log", False)
row("not planned, all: fewest, mean of the sums", MIN + FLO, "fewest_200", "mean_200", p=False)
print("\n| Network | Nodes | Radii | Fewest | Median | Mean of the sums | MEMB | Boxes, fewest | Boxes, MEMB |\n|---|---|---|---|---|---|---|---|---|")
for n in MIN + FLO:
    print(f"| {n} | {info[n][0]} | {info[n][1]} | " + " | ".join(f"{m(n, r):.3f}" for r in ("fewest_200", "median_200", "mean_200", "memb")) + f" | {m(n, 'fewest_200', 'boxes_rel'):.3f} | {m(n, 'memb', 'boxes_rel'):.3f} |")

print(f"\n## Experiment 3\n\n{H}")
P3 = (("same number: large first box, small", "same_k_large_first", "same_k_small_first"), ("same first box: fewest, most", "same_first_fewest", "same_first_most"))
for l, a, b in P3: row(l, ALL, a, b)
ps = sorted((test(ALL, a, b)[1], l) for l, a, b in P3)
print(f"\nHolm: {ps[0][1]}, {min(1, 2 * ps[0][0]):.5f}; {ps[1][1]}, {max(min(1, 2 * ps[0][0]), ps[1][0]):.5f}")
print(f"\nBy family, no test:\n\n{H}")
for l, a, b in P3:
    for f in ("minimal", "flower"): row(f"{f}, {l}", [n for n in ALL if n.startswith(f)], a, b, p=False)
print("\nSigned error at q = 0, 2, 10, and boxes:\n\n| Rule | Family | q=0 | q=2 | q=10 | Boxes |\n|---|---|---|---|---|---|")
for r in ("fewest_200", "median_200", "mean_200", "memb", "same_k_small_first", "same_k_large_first", "same_first_fewest", "same_first_most"):
    for f in ("minimal", "flower"):
        print(f"| {r} | {f} | " + " | ".join(f"{np.mean([m(n, r, k) for n in ALL if n.startswith(f)]):.3f}" for k in ("e0", "e2", "e10", "boxes_rel")) + " |")
R = defaultdict(list)
V = HERE / f"{TAG}variance.csv"
for r in csv.DictReader(open(V)) if V.exists() else ():
    if r["network"] in ALL: R[r["network"].split("-")[0], r["radii"], r["q"]].append([float(r[k]) for k in ("r2_number", "r2_first", "r2_both")])
if R: print("\n| Family | Radii | q | R2, number of boxes | R2, largest box | R2, both |\n|---|---|---|---|---|---|")
for (f, rs, q), v in sorted(R.items(), key=lambda i: (*i[0][:2], int(i[0][2]))): print(f"| {f} | {rs} | {q} | " + " | ".join(f"{x:.2f}" for x in np.nanmean(v, 0)) + " |")

print(f"\n## Experiment 4\n\n{H}")
row("fewest of 1000, of 10", ALL, "fewest_1000", "fewest_10")
print("\n| Coverings | Boxes, minimal | Error, minimal | Boxes, flowers | Error, flowers |\n|---|---|---|---|---|")
for t in (10, 50, 200, 1000):
    print(f"| {t} | " + " | ".join(f"{np.mean([m(n, f'fewest_{t}', k) for n in ALL if n.startswith(f)]):.3f}" for f in ("minimal", "flower") for k in ("boxes_rel", "err_max")) + " |")

print("\n## Experiment 5\n\n| Network | Nodes | Radii | Fewest | Median | Mean of the sums | MEMB |\n|---|---|---|---|---|---|---|")
for f, g in (("flower-2-2", (5, 6, 7)), ("flower-2-3", (4, 5, 6)), ("flower-2-4", (3, 4, 5)), ("flower-3-3", (4, 5)), ("minimal-2", (3, 4, 5)), ("minimal-3", (3, 4))):
    for n in have([f"{f}-{k}" for k in g]):
        assert info[n][1] >= 3
        print(f"| {n} | {info[n][0]} | {info[n][1]} | " + " | ".join(f"{m(n, r):.3f}" for r in ("fewest_200", "median_200", "mean_200", "memb")) + " |")
