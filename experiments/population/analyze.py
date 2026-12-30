"""Experiment 15: table and tests of DESIGN.md. python analyze.py   -> results-tables.md"""
import csv, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "robustness"))
from tools import holm, wilcoxon  # noqa: E402

E, K, S = defaultdict(list), defaultdict(list), defaultdict(list)
for r in csv.DictReader(open(HERE / "errors.csv")): E[r["network"], r["population"]].append(float(r["err_max"]))
for r in csv.DictReader(open(HERE / "boxes.csv")): K[r["network"], r["population"], r["r"]].append(float(r["boxes"])); S[r["population"]].append(float(r["seconds"]))
for r in csv.DictReader(open(HERE.parent / "heuristics" / "errors.csv")):
    if r["radii"] == "natural" and r["method"] == "ball_fewest": E[r["network"], "ref"].append(float(r["err_max"]))
for r in csv.DictReader(open(HERE.parent / "heuristics" / "boxes.csv")):
    if r["natural"] == "1" and r["method"] == "ball_fewest": K[r["network"], "ref", r["r"]].append(float(r["boxes"]))
nets = sorted({n for n, _ in E}); assert len(nets) == 17 and all(len(v) == 5 for v in E.values())
err = lambda m: np.array([np.mean(E[n, m]) for n in nets]); ref = err("ref"); sizes = ("10", "20", "50", "100")
boxes = lambda m: np.mean([np.mean([np.mean(v) / np.mean(K[n, "ref", r]) for (a, b, r), v in K.items() if (a, b) == (n, m)]) for n in nets])
p = {m: wilcoxon(err(m) - ref) for m in sizes}; h = dict(zip(("10", "50", "100"), holm([p[m] for m in ("10", "50", "100")])))
out = ["# Experiment 15: table", "", "Written by `analyze.py`. Reference: fewest boxes of 9900 random orders, experiment 13.", "",
       "| Individuals | Boxes over reference | Error | Reference | Difference | Lower in, of 17 | p | p, Holm | Seconds per radius |", "|" + "---|" * 9]
out += [f"| {m} | {boxes(m):.3f} | {err(m).mean():.3f} | {ref.mean():.3f} | {(err(m) - ref).mean():+.3f} | {int((err(m) < ref).sum())} | {p[m]:.5f} | {f'{h[m]:.5f}' if m in h else 'not planned'} | {np.mean(S[m]):.1f} |" for m in sizes]
(HERE / "results-tables.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
