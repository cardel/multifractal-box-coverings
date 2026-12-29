"""Tables of boxes.csv: network means, then Wilcoxon across networks."""
import csv, itertools, sys
from collections import defaultdict
from pathlib import Path

import numpy as np


def wilcoxon(d):
    """Exact two-sided signed-rank p by enumerating the 2^n signs; zeros dropped, ties get mean ranks."""
    d = np.round(d[np.abs(d) > 1e-9], 9)
    if not len(d): return 1.0
    a = np.abs(d); rank = np.array([(a < x).sum() + ((a == x).sum() + 1) / 2 for x in a])
    dist = np.zeros(1)
    for r in rank: dist = np.concatenate([dist - r, dist + r])
    return float((np.abs(dist) >= abs((np.sign(d) * rank).sum()) - 1e-9).mean())


rows = list(csv.DictReader(open(Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "boxes.csv"))))
M = defaultdict(list)
for r in rows:
    for k in ("boxes_rel", "err_max", "err_mean", "e0", "e2", "e10", "ties", "seconds"):
        M[r["radii"], r["strategy"], r["rule"], k, r["network"]].append(float(r[k]))
M = {k: np.mean(v) for k, v in M.items()}
nets = sorted({r["network"] for r in rows}); keys = list(dict.fromkeys((r["strategy"], r["rule"]) for r in rows))
v = lambda rs, s, k: np.array([M[(rs, *s, k, n)] for n in nets])

for rs in ("natural", "log"):
    print(f"\n### {rs}\n\n| Strategy | Rule | Boxes | Max error | Mean error | q=0 | q=2 | q=10 | s |\n|---|---|---|---|---|---|---|---|---|")
    for s in keys:
        print("|", " | ".join([*s, *(f"{v(rs, s, k).mean():.3f}" for k in ("boxes_rel", "err_max", "err_mean", "e0", "e2", "e10")), f"{v(rs, s, 'seconds').mean():.0f}"]), "|")

R = lambda x: ("random", x)
pairs = [(R("fewest"), R("median")), (R("fewest"), R("most")), (R("fewest"), R("one")), (R("fewest"), R("mean")), (R("fewest_lexmin"), R("fewest_lexmax")),
         (("p1", "fewest"), R("fewest")), (("sa_boxes", "fewest"), R("fewest")), (("ga_boxes", "fewest"), R("fewest")), (("low_degree", "fewest"), R("fewest"))]
for rs in ("natural", "log"):
    print(f"\n### Paired, {rs}: error of A minus error of B\n\n| A | B | Mean difference | Networks where A is better | p | Holm |\n|---|---|---|---|---|---|")
    res = []
    for a, b in pairs:
        d = v(rs, a, "err_max") - v(rs, b, "err_max")
        res.append([a, b, d, wilcoxon(d)])
    first = 1 if rs == "natural" else 0   # the main comparison is not corrected
    order = sorted(range(first, len(res)), key=lambda i: res[i][3]); adj = {}; run = 0
    for j, i in enumerate(order):
        run = max(run, min(1, res[i][3] * (len(order) - j))); adj[i] = f"{run:.3f}"
    for i, (a, b, d, p) in enumerate(res):
        print(f"| {' '.join(a)} | {' '.join(b)} | {d.mean():+.3f} | {(d < 0).sum()} of {len(d)} | {p:.4f} | {adj.get(i, 'main')} |")

print("\n### By network, natural radii: maximum error\n")
cols = [R("fewest"), R("median"), R("most"), R("mean"), ("p1", "fewest"), ("sa_boxes", "fewest"), ("ga_boxes", "fewest"), ("low_degree", "fewest")]
print("| Network | " + " | ".join(" ".join(c) for c in cols) + " |\n|" + "---|" * (len(cols) + 1))
for n in nets:
    print(f"| {n} | " + " | ".join(f"{M[('natural', *c, 'err_max', n)]:.3f}" for c in cols) + " |")
