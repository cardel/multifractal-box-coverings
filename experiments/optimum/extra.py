"""Checks added after seeing the tables of experiment 14. Descriptive. python extra.py"""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / "robustness"))
from tools import wilcoxon  # noqa: E402
rd = lambda f: list(csv.DictReader(open(H / f)))
S = rd("solver.csv"); E, K = defaultdict(list), defaultdict(list)
for r in rd("errors.csv"): E[r["network"], r["method"]].append([float(r[c]) for c in ("err_max", "e0", "e2", "e10")])
for r in rd("boxes.csv"): K[r["network"], r["method"], int(r["r"])].append(int(r["boxes"]))
fl = sorted({k[0] for k in E if k[0][0] == "f"}); mi = sorted({k[0] for k in E if k[0][0] == "m"}); m = lambda n, a, c=0: np.mean([v[c] for v in E[n, a]])
s = [x for x in S if x["network"][0] == "f"]; gap = [1 - float(x["bound"]) / int(x["boxes"]) for x in s if x["proved"] == "0"]
print("flowers: radii", len(s), "proved", sum(x["proved"] == "1" for x in s), "gap of the rest", f"{min(gap):.3f} to {max(gap):.3f}", "| fallback draws", sum(int(x["fallbacks"]) for x in s), "of", 10 * len(s), "| radii with ten fallbacks", sum(x["fallbacks"] == "10" for x in s))
print("minimal: radii", len(S) - len(s), "proved", sum(x["proved"] == "1" for x in S) - sum(x["proved"] == "1" for x in s), "| one distinct draw in", sum(x["distinct"] == "1" for x in S if x["network"][0] == "m"))
print("solver boxes not below the reference:", [(x["network"], x["r"]) for x in S if int(x["boxes"]) >= np.mean(K[x["network"], "fewest", int(x["r"])])])
rat = [np.mean([int(x["boxes"]) / np.mean(K[n, "fewest", int(x["r"])]) for x in S if x["network"] == n]) for n in fl + mi]
print("boxes, solver over reference: flowers", f"{np.mean(rat[:len(fl)]):.3f}", f"({min(rat[:len(fl)]):.3f} to {max(rat[:len(fl)]):.3f})", "minimal", f"{np.mean(rat[len(fl):]):.3f}")
d = {n: m(n, "solver") - m(n, "fewest") for n in fl}; print("differences", {n: round(v, 3) for n, v in d.items()})
for lab, ns in (("u=2", [n for n in fl if n.split("-")[1] == "2"]), ("u>2", [n for n in fl if n.split("-")[1] != "2"])):
    x = np.array([d[n] for n in ns]); print(lab, len(ns), "mean", f"{x.mean():+.3f}", "solver lower in", int((x < 0).sum()), "p", round(wilcoxon(x), 4), *(f"|e{q}| solver {np.mean([abs(m(n, 'solver', c)) for n in ns]):.3f} reference {np.mean([abs(m(n, 'fewest', c)) for n in ns]):.3f}" for q, c in ((0, 1), (2, 2), (10, 3))))
for lab, ns in (("flowers", fl), ("minimal", mi)):
    print(lab, *(f"|e{q}| solver {np.mean([abs(m(n, 'solver', c)) for n in ns]):.3f} reference {np.mean([abs(m(n, 'fewest', c)) for n in ns]):.3f}; solver lower in {sum(abs(m(n, 'solver', c)) < abs(m(n, 'fewest', c)) for n in ns)}" for q, c in ((0, 1), (2, 2), (10, 3))))
