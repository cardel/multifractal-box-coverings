"""Experiment 14: table and test of the article. python analyze.py [FOLDER]   -> results-tables.md"""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / "robustness"))
from tools import wilcoxon  # noqa: E402
F = Path(sys.argv[1]) if len(sys.argv) > 1 else H; M = ["solver", "fewest", "median", "ga", "sa"]
rd = lambda f: list(csv.DictReader(open(F / f))); E, K = defaultdict(list), defaultdict(list)
for r in rd("errors.csv"): E[r["network"], r["method"]].append([float(r[c]) for c in ("err_max", "e0", "e2", "e10")])
for r in rd("boxes.csv"): K[r["network"], r["method"], int(r["r"])].append(int(r["boxes"]))
sol = rd("solver.csv"); nets = sorted({k[0] for k in E}); fl, mi = [n for n in nets if n[0] == "f"], [n for n in nets if n[0] == "m"]
proved = {n for n in nets if all(s["proved"] == "1" for s in sol if s["network"] == n)}
err = lambda m, ns, c=0: np.array([np.mean([v[c] for v in E[n, m]]) for n in ns])
ratio = lambda m, ns: np.mean([np.mean([np.mean(K[n, m, r]) / np.mean(K[n, "solver", r]) for (a, b, r) in K if (a, b) == (n, "solver")]) for n in ns])
out = ["# Experiment 14: tables", "", "Written by `analyze.py`.", ""]
table = lambda h, rows: out.extend(["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""])
d = err("solver", fl) - err("fewest", fl)
out += ["## Planned test: solver against the fewest of the random pool, flowers", "", f"Networks {len(fl)}. Error {err('solver', fl).mean():.3f} against {err('fewest', fl).mean():.3f}. Difference: mean {d.mean():+.3f}, median {np.median(d):+.3f}. Solver lower in {int((d < 0).sum())}. Wilcoxon p = {wilcoxon(d):.4f}.", ""]
for lab, ns in (("Flowers", fl), ("Flowers with every radius proved", [n for n in fl if n in proved]), ("Minimal models", mi)):
    out += [f"## {lab}: {len(ns)} networks, descriptive", ""]
    if ns: table(["Set", "Boxes / solver", "Error", "Solver lower in", "e0", "e2", "e10"], [[m, f"{ratio(m, ns):.3f}", f"{err(m, ns).mean():.3f}", int((err("solver", ns) < err(m, ns) - 1e-9).sum()), *(f"{err(m, ns, c).mean():+.3f}" for c in (1, 2, 3))] for m in M])
out += ["## Error by network", ""]
table(["Network", *M, "Solver, min to max over draws", "Every radius proved"], [[n, *(f"{err(m, [n])[0]:.3f}" for m in M), "{:.3f} to {:.3f}".format(min(v[0] for v in E[n, "solver"]), max(v[0] for v in E[n, "solver"])), "yes" if n in proved else "no"] for n in nets])
out += ["## Solver by radius", ""]
table(["Network", "r", "Boxes", "Bound", "Proved", "Fallbacks", "Distinct draws", *(f"Boxes, {m}" for m in M[1:])], [[s["network"], s["r"], s["boxes"], s["bound"], s["proved"], s["fallbacks"], s["distinct"], *(f"{np.mean(K[s['network'], m, int(s['r'])]):.1f}" for m in M[1:])] for s in sorted(sol, key=lambda s: (s["network"], int(s["r"])))])
(F / "results-tables.md").write_text("\n".join(out)); print("\n".join(out))
