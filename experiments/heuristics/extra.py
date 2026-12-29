"""Checks added after seeing the tables of experiment 13. Descriptive."""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / "robustness"))
from tools import wilcoxon
R = {"de": "color", "pso": "color", "aco": "color", "ga": "ball", "sa": "ball"}
e, b = defaultdict(list), defaultdict(list)
for r in csv.DictReader(open(H / "errors.csv")):
    if r["radii"] == "natural": e[r["network"], r["method"]].append(float(r["err_max"]))
for r in csv.DictReader(open(H / "boxes.csv")):
    if r["natural"] == "1": b[r["network"], r["method"], int(r["r"])].append(float(r["boxes"]))
nets = sorted({k[0] for k in e}); E = lambda n, m: np.mean(e[n, m])
def ratio(n, m, ref): return np.mean([np.mean(v) / np.mean(b[n, ref, r]) for (a, c, r), v in b.items() if (a, c) == (n, m)])
print("nodes and radii:", {n: sorted(r for (a, c, r) in b if (a, c) == (n, "ga")) for n in nets})
for m, f in R.items():
    for lab, s in (("all", nets), ("flowers", [n for n in nets if n[0] == "f"]), ("minimal", [n for n in nets if n[0] == "m"])):
        d = np.array([E(n, m) - E(n, f + "_fewest") for n in s]); d = np.where(abs(d) < 1e-9, 0, d); q = np.array([ratio(n, m, f + "_fewest") for n in s])
        print(f"{m:4s}{lab:8s} mean diff {d.mean():+.3f} median {np.median(d):+.3f} lower {int((d<0).sum())} equal {int((d==0).sum())} higher {int((d>0).sum())} | p {wilcoxon(d):.4f} | boxes ratio {q.mean():.3f} range {q.min():.3f}-{q.max():.3f}")
for m in ("color_fewest", "ball_fewest", "ga", "sa"):
    f = "ball" if m in ("ga", "sa") or m[0] == "b" else "color"; d = np.array([E(n, m) - E(n, f + "_median") for n in nets]); print(m, "vs median p", round(wilcoxon(d), 5))
