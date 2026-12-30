"""Figures of the article from experiments 13 and 17. python figure.py -> ../../figures/{networks,metaheuristics,spectra}.tex"""
from pathlib import Path
import numpy as np
import analyze as A
from sums import Q, exact, fit, read
import igraph as ig
import sys
H = Path(__file__).parent; OUT = H.parents[1] / "figures"; sys.path.insert(0, str(H.parent / "boxes"))
HEAD = ["% Written by experiments/growth/figure.py; do not edit.", r"\definecolor{figblue}{HTML}{0072B2}\definecolor{figred}{HTML}{D55E00}\definecolor{figgreen}{HTML}{009E73}\definecolor{figpurple}{HTML}{8A4F7D}"]
SMALL = {"flower-2-2-5", "flower-2-3-4", "flower-2-4-4", "flower-3-3-4", "minimal-2-4"}
C, G = read(H.parent / "radii/sums.csv"), read(H / "sums.csv"); NC = sorted({k[0] for k in C}); NE = sorted({k[0] for k in G} - SMALL)
import boxes as B  # noqa: E402
A.DIA.update({n: int(B.build(n)[1]) for n in {*NC, *NE}})   # without it, choose() keeps radii beyond half the diameter
NAME = {"de": ("Differential evolution", "o", "figblue"), "pso": ("Particle swarm", "triangle", "figred"), "aco": ("Ant colony", "square", "figgreen"), "ga": ("Genetic algorithm", "o", "figblue"), "sa": ("Annealing", "triangle", "figred")}


def flower(u, v, n):
    e, k = [(i, (i + 1) % (u + v)) for i in range(u + v)], [u + v]
    for _ in range(n - 1):
        f, c = [], k[-1]
        for a, b in e:
            for s in (u, v): p = [a, *range(c, c + s - 1), b]; c += s - 1; f += zip(p, p[1:])
        e = f; k.append(c)
    return e, k


def minimal(m, n):
    e, k = [(0, 1)], [2]
    for _ in range(n):
        f, c = [], k[-1]
        for a, b in e: f += [((a, b)[j % 2], c + j) for j in range(2 * m)] + [(c, c + 1)]; c += 2 * m
        e = f; k.append(c)
    return e, k


def draw(e, k, old, x0, y0, w, title, seed):
    """Nodes that existed `old` steps earlier are centers; solid edges join nodes of one box."""
    n = k[-1]; g = ig.Graph(n=n, edges=e); c = k[-1 - old]; D = np.array(g.distances()); box = D[:, :c].argmin(1); import random; random.seed(seed)
    L = np.array(g.layout_kamada_kawai(maxiter=20000).coords); L = (L - (L.max(0) + L.min(0)) / 2) / max(np.ptp(L, 0)) * w; o = [rf"\begin{{scope}}[shift={{({x0},{y0})}}]"]
    for a, b in e: o.append(rf"\draw[{'black, line width=0.9pt' if box[a] == box[b] else 'black!45, densely dotted, line width=0.6pt'}] ({L[a, 0]:.2f},{L[a, 1]:.2f}) -- ({L[b, 0]:.2f},{L[b, 1]:.2f});")
    for i in range(n): o.append(rf"\fill[{'figred' if i < c else 'figblue'}] ({L[i, 0]:.2f},{L[i, 1]:.2f}) circle ({'2.3pt' if i < c else '1.5pt'});")
    return o + [rf"\node[font=\footnotesize, align=center] at (0,-2.35) {{{title}}};", r"\end{scope}"]


def networks():
    f1, f2, m1, m2 = flower(2, 3, 1), flower(2, 3, 2), minimal(2, 1), minimal(2, 2); g1 = ([(0, 2), (2, 1), (1, 3), (3, 4), (4, 0)], [2, 5]); o = HEAD + [r"\begin{tikzpicture}"]
    o += draw(*g1, 1, 0, 0, 2.2, r"$(2,3)$-flower, $n=1$, $k=1$", 1) + draw(*f2, 1, 4.6, 0, 3.4, r"$(2,3)$-flower, $n=2$, $k=1$", 2) + draw(*m1, 1, 8.7, 0, 2.6, r"$m=2$, $n=1$, $k=1$", 3) + draw(*m2, 1, 13.2, 0, 4.4, r"$m=2$, $n=2$, $k=1$", 4)
    (OUT / "networks.tex").write_text("\n".join(o + [r"\end{tikzpicture}", ""]))


def metaheuristics():
    o = HEAD + [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=2 by 2, horizontal sep=1.6cm, vertical sep=1.5cm}, width=0.48\linewidth, height=5.4cm,", r"  ymin=-0.3, ymax=0.7, xmin=0.48, xmax=1.08,",
                r"  legend style={font=\footnotesize, draw=none, fill=none, at={(0.5,-0.33)}, anchor=north, legend columns=1}, legend cell align=left,", r"  tick label style={font=\footnotesize}, label style={font=\small}, title style={font=\small, yshift=-1ex}]"]
    for i, (S, N, mode, lab) in enumerate(((C, NC, "article", "set C"), (G, NE, "k<n", "set E"))):
        for j, (kind, ms) in enumerate((("Coloring", ("de", "pso", "aco")), ("Balls", ("ga", "sa")))):
            o.append(rf"\nextgroupplot[title={{{kind}, {lab}}}{', ylabel={Difference in error}' if not j else ''}{', xlabel={Boxes relative to the reference}' if i else ''}]"); o.append(r"\draw[gray, thin] (axis cs:0.48,0) -- (axis cs:1.08,0);")
            for m in ms:
                p = [(A.boxes(S, n, m, A.REF[m], mode), A.errors(S, n, m, mode)[0] - A.errors(S, n, A.REF[m], mode)[0]) for n in N]; assert all(.48 < x < 1.08 and -.3 < y < .7 for x, y in p)
                o.append(rf"\addplot[only marks, mark={NAME[m][1]}, {NAME[m][2]}] coordinates {{{' '.join(f'({x:.4f},{y:.4f})' for x, y in p)}}};"); o += [rf"\addlegendentry{{{NAME[m][0]}}}"] if i else []
    (OUT / "metaheuristics.tex").write_text("\n".join(o + [r"\end{groupplot}", r"\end{tikzpicture}", ""]))


def spectra():
    st = {"exact": ("exact", "black, very thick"), "ball_median": ("random balls, median", "black!55, densely dotted, thick, mark=x, mark options={solid}"), "ball_fewest": ("random balls, fewest", "figblue, thick, mark=*, mark size=1.6pt"), "ga": ("genetic algorithm", "figgreen, densely dashed, thick, mark=square, mark size=1.5pt, mark options={solid}"), "pso": ("particle swarm", "figred, densely dashdotted, thick, mark=triangle, mark options={solid}")}
    o = HEAD + [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=2 by 1, horizontal sep=1.6cm}, width=0.48\linewidth, height=6cm, xmin=-0.3, xmax=10.3, xlabel={$q$}, ylabel={$D(q)$},", r"  tick label style={font=\footnotesize}, label style={font=\small}, title style={font=\small, yshift=-1ex}, legend style={font=\footnotesize, draw=none, fill=none, legend columns=3, /tikz/every even column/.append style={column sep=1em}}]"]
    for i, (n, t) in enumerate((("flower-3-5-4", "$(3,5)$-flower, $n=4$"), ("minimal-3-4", "minimal model, $m=3$, $n=4$"))):
        o.append(rf"\nextgroupplot[title={{{t}}}{', legend to name=legspectra' if not i else ''}]"); ex = exact(n)
        for k, (lab, s) in st.items():
            if k == "exact": y = ex
            else: y = ex + np.mean([fit({r: z[r][1] for r in z}, A.choose(n, z, "k<n"), ex) for z in G[n, k].values()], 0)
            o.append(rf"\addplot[{s}] coordinates {{{' '.join(f'({q},{v:.4f})' for q, v in zip(Q, y))}}};"); o += [rf"\addlegendentry{{{lab}}}"] if not i else []
    (OUT / "spectra.tex").write_text("\n".join(o + [r"\end{groupplot}", r"\node at ($(group c1r1.south)!0.5!(group c2r1.south)+(0,-1.6cm)$) {\pgfplotslegendfromname{legspectra}};", r"\end{tikzpicture}", ""]))


networks(); metaheuristics(); spectra()
