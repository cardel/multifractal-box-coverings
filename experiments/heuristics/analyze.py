"""Experiment 13: tables and tests of the article. python analyze.py [quick-]   -> results-tables.md"""
import csv, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "robustness"))
from tools import holm, wilcoxon  # noqa: E402

tag = sys.argv[1] if len(sys.argv) > 1 else ""
REF = {"de": "color", "pso": "color", "aco": "color", "ga": "ball", "sa": "ball"}
E, K, S = defaultdict(list), defaultdict(list), defaultdict(list)
for r in csv.DictReader(open(HERE / f"{tag}errors.csv")): E[r["network"], r["radii"], r["method"]].append([float(r[c]) for c in ("err_max", "e0", "e2", "e10")])
for r in csv.DictReader(open(HERE / f"{tag}boxes.csv")):
    if r["natural"] == "1": K[r["network"], r["method"], int(r["r"])].append(float(r["boxes"])); S[r["method"]].append(float(r["seconds"]))
nets = sorted({k[0] for k in E}); err = lambda m, rs="natural", ns=nets, c=0: np.array([np.mean([v[c] for v in E[n, rs, m]]) for n in ns])
boxes = lambda m, ref, ns=nets: np.mean([np.mean([np.mean(v) / np.mean(K[n, ref, r]) for (a, b, r), v in K.items() if (a, b) == (n, m)]) for n in ns])
out = ["# Experiment 13: tables", "", "Written by `analyze.py`.", ""]
table = lambda head, rows: out.extend(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""])

for rs in ("natural", "log"):
    d = {m: err(m, rs) - err(REF[m] + "_fewest", rs) for m in REF}; p = holm([wilcoxon(x) for x in d.values()])
    out += [f"## Against the fewest boxes of the random reference, {rs} radii" + ("" if rs == "natural" else " (p descriptive)"), ""]
    table(["Method", "Error", "Reference", "Difference", f"Lower in, of {len(nets)}", "p", "p, Holm"],
          [[m, *(f"{v:.3f}" for v in (err(m, rs).mean(), err(REF[m] + "_fewest", rs).mean(), d[m].mean())), int((d[m] < 0).sum()), f"{wilcoxon(d[m]):.4f}", f"{h:.4f}"] for m, h in zip(REF, p)])
allm = ["color_median", "color_fewest", "de", "pso", "aco", "ball_median", "ball_fewest", "ga", "sa"]
fam = {"minimal": [n for n in nets if n[0] == "m"], "flowers": [n for n in nets if n[0] == "f"]}
out += ["## Boxes, error and time, natural radii", ""]
table(["Method", "Boxes / median", "Boxes / fewest", "Error", "minimal", "flowers", "e0", "e2", "e10", "Seconds per radius"],
      [[m, *(f"{boxes(m, ('ball' if m[:2] in ('ba', 'ga', 'sa') else 'color') + s):.3f}" for s in ("_median", "_fewest")), *(f"{err(m, ns=ns).mean():.3f}" for ns in (nets, fam["minimal"], fam["flowers"])),
        *(f"{err(m, c=c).mean():+.3f}" for c in (1, 2, 3)), f"{np.mean(S[m]):.1f}"] for m in allm])
out += ["## Against the median covering, natural radii (no test planned)", ""]
table(["Method", "Difference", "Lower in", "minimal", "flowers"], [[m, f"{x.mean():+.3f}", int((x < 0).sum()), *(f"{int((x[[n in f for n in nets]] < 0).sum())}/{len(f)}" for f in fam.values())]
      for m in allm if "median" not in m for x in [err(m) - err(("ball" if m[:2] in ("ba", "ga", "sa") else "color") + "_median")]])
out += ["## Error by network, natural radii", ""]
table(["Network", *allm], [[n, *(f"{err(m, ns=[n])[0]:.3f}" for m in allm)] for n in nets])
(HERE / f"{tag}results-tables.md").write_text("\n".join(out)); print("\n".join(out))
