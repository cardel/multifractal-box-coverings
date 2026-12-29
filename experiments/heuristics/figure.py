"""Figure of experiment 13: boxes and error of each metaheuristic against its random reference. python figure.py -> ../../figures/metaheuristics.tex"""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

H = Path(__file__).parent
REF = {"de": "color", "pso": "color", "aco": "color", "ga": "ball", "sa": "ball"}
NAME = {"de": "Differential evolution", "pso": "Particle swarm", "aco": "Ant colony", "ga": "Genetic algorithm", "sa": "Annealing"}
STYLE = {"de": ("circle", "figblue"), "pso": ("triangle", "figred"), "aco": ("square", "figgreen"), "ga": ("circle", "figblue"), "sa": ("triangle", "figred")}
e, b = defaultdict(list), defaultdict(list)
for r in csv.DictReader(open(H / "errors.csv")):
    if r["radii"] == "natural": e[r["network"], r["method"]].append(float(r["err_max"]))
for r in csv.DictReader(open(H / "boxes.csv")):
    if r["natural"] == "1": b[r["network"], r["method"], int(r["r"])].append(float(r["boxes"]))
nets = sorted({n for n, _ in e})


def points(m):
    ref = REF[m] + "_fewest"
    for n in nets:
        ratio = np.mean([np.mean(v) / np.mean(b[n, ref, r]) for (a, k, r), v in b.items() if (a, k) == (n, m)])
        yield f"({ratio:.4f},{np.mean(e[n, m]) - np.mean(e[n, ref]):.4f})"


out = ["% Written by experiments/heuristics/figure.py; do not edit.", r"\definecolor{figblue}{HTML}{0072B2}\definecolor{figred}{HTML}{D55E00}\definecolor{figgreen}{HTML}{009E73}", r"\begin{tikzpicture}",
       r"\begin{groupplot}[group style={group size=2 by 1, horizontal sep=1.6cm}, width=0.48\linewidth, height=6.2cm,",
       r"  xlabel={Boxes relative to the reference}, ymin=-0.25, ymax=0.7, xmin=0.48, xmax=1.08,",
       r"  legend style={font=\footnotesize, draw=none, fill=none, at={(0.5,-0.28)}, anchor=north, legend columns=1}, legend cell align=left,",
       r"  tick label style={font=\footnotesize}, label style={font=\small}, title style={font=\small}]"]
for title, ms, extra in (("Boxes by coloring", ("de", "pso", "aco"), ", ylabel={Error minus error of the reference}"), ("Balls around a center", ("ga", "sa"), "")):
    out.append(rf"\nextgroupplot[title={{{title}}}{extra}]")
    out.append(r"\draw[gray, thin] (axis cs:0.48,0) -- (axis cs:1.08,0);")
    for m in ms:
        out.append(rf"\addplot[only marks, mark={STYLE[m][0].replace('circle', 'o')}, {STYLE[m][1]}] coordinates {{{' '.join(points(m))}}};")
        out.append(rf"\addlegendentry{{{NAME[m]}}}")
out += [r"\end{groupplot}", r"\end{tikzpicture}", ""]
(H.parents[1] / "figures" / "metaheuristics.tex").write_text("\n".join(out))
