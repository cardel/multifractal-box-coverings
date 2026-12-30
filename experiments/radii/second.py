"""Tables asked for by the second round of reviews. Unplanned; the ratios against the median and the split by the largest radius were asked for by the third round, and the comparison of two searches by the fourth. No new covering is computed.

python second.py   -> second-tables.md
"""
import sys
from pathlib import Path
import numpy as np
H = Path(__file__).parent; X = H.parent; sys.path[:0] = [str(X / "growth"), str(X / "boxes")]
import analyze as A  # noqa: E402
from sums import Q, exact, fit, holm, interval, read, scales, wilcoxon  # noqa: E402
import boxes as B  # noqa: E402
SMALL = {"flower-2-2-5", "flower-2-3-4", "flower-2-4-4", "flower-3-3-4", "minimal-2-4"}
C, P, E = read(H / "sums.csv"), read(H / "pools.csv"), read(X / "growth/sums.csv")
NC, NP, NE = (sorted({k[0] for k in S} - drop) for S, drop in ((C, set()), (P, set()), (E, SMALL)))
A.DIA.update({n: int(B.build(n)[1]) for n in {*NC, *NP, *NE}})
META, POOL = list(A.REF.items()), [("ball_fewest", "ball_median"), ("color_fewest", "color_median"), ("ball_fewest", "ball_mean")]
out = ["# Second round of reviews: further tables", "", "Written by `second.py`. Unplanned, after all the results were known.", ""]
CASES = (("C", C, NC, "article"), ("C", C, NC, "k<=n"), ("C", C, NC, "k<n"), ("E", E, NE, "k<n"), ("E", E, NE, "k<=n"))


def table(title, head, rows): out.extend([f"## {title}", "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""])


def signed(S, n, m, mode):
    """Signed errors of D(q), one row per seed."""
    ex = exact(n); return np.array([fit({r: z[r][1] for r in sc}, sc, ex) for z in S[n, m].values() for sc in [A.choose(n, z, mode)]])


OUT = {"largest": lambda v: np.abs(v).max(1).mean(), "mean": lambda v: np.abs(v).mean(), "q=0": lambda v: np.abs(v[:, 0]).mean(), "q=2": lambda v: np.abs(v[:, 2]).mean(), "q=10": lambda v: np.abs(v[:, 10]).mean()}


def test(a, b):
    d = np.where(np.abs(a - b) < 1e-9, 0, a - b); h, lo, hi = interval(d)
    return [f"{a.mean():.3f}", f"{b.mean():.3f}", f"{d.mean():+.3f}", f"{h:+.3f} ({lo:+.3f}, {hi:+.3f})", f"{(d < 0).sum()} / {(d == 0).sum()} / {(d > 0).sum()}"], wilcoxon(d)


HEAD = ["A", "B", "Error A", "Error B", "Mean A-B", "Hodges-Lehmann (95%)", "A lower / equal / larger", "p", "Holm (5)"]
def block(title, S, N, mode, f, pairs=META, correct=True):
    R = [test(*(np.array([f(n, signed(S, n, m, mode)) for n in N]) for m in p)) for p in pairs]; h = holm([p for _, p in R]) if correct else None
    table(title, HEAD, [[*pr, *r, f"{p:.4f}", f"{h[i]:.4f}" if correct else ""] for i, (pr, (r, p)) in enumerate(zip(pairs, R))])


for lab, S, N, mode in CASES:
    for o, f in OUT.items():
        g = lambda n, v, f=f: f(v)
        block(f"Outcome {o}: set {lab}, {mode}", S, N, mode, g); block(f"Outcome {o}, pool rule: set {lab}, {mode}", S, N, mode, g, [p for p in POOL if all((N[0], m) in S for m in p)], False)
    block(f"Relative to the exact D(0), largest: set {lab}, {mode}", S, N, mode, lambda n, v: np.abs(v).max(1).mean() / exact(n)[0])
    rest = [n for n in N if not n.startswith("flower-2-")]; block(f"Without the flowers with u = 2, largest: set {lab}, {mode}, {len(rest)} networks", S, rest, mode, lambda n, v: np.abs(v).max(1).mean())
    block(f"Searches against the median of the pool, largest: set {lab}, {mode}", S, N, mode, lambda n, v: np.abs(v).max(1).mean(), [(a, b.replace("fewest", "median")) for a, b in META], False)
rows = []
for lab, S, N in (("A and B", P, NP), ("E", E, NE)):
    for mode in ("article", "k<=n", "k<n"):
        if lab == "E" and mode == "article": continue
        for fam in ("f", "m", "fm"):
            K = [n for n in N if n[0] in fam and (n, "ideal") in S and set(A.choose(n, next(iter(S[n, "ball_fewest"].values())), mode)) <= set(next(iter(S[n, "ideal"].values())))]
            a, b = (np.array([OUT["largest"](signed(S, n, m, mode)) for n in K]) for m in ("ideal", "ball_fewest")); r, p = test(a, b); rows.append([lab, mode, {"f": "flowers", "m": "minimal", "fm": "all"}[fam], len(K), *r, f"{p:.4f}"])
table("Ideal covering against the fewest boxes of the pool, largest error", ["Set", "Radii", "Family", "Networks", "Ideal", "Fewest", "Mean diff.", "Hodges-Lehmann (95%)", "Ideal lower / equal / larger", "p"], rows)

# Mechanism: the fit is linear, so D_A - D_B at q is the slope of the difference of the ordinates.
for lab, S, N, mode in (("E", E, NE, "k<n"), ("E", E, NE, "k<=n"), ("C", C, NC, "k<=n"), ("C", C, NC, "article")):
    rows, gap = [], 0
    for a, b in META + [(a, b.replace("fewest", "median")) for a, b in META] + POOL[:2]:
        first, last, change, tilt, bias = [], [], [], [], []
        for n in N:
            za, zb = (list(S[n, m].values()) for m in (a, b)); sc = A.choose(n, za[0], mode); r = sorted(sc); w = np.where(Q == 1, 1, Q - 1)
            bx = [np.mean([z[i][0] for z in za]) / np.mean([z[i][0] for z in zb]) for i in r]; first.append(bx[0]); last.append(bx[-1])
            y = np.array([(np.mean([z[i][1] for z in za], 0) - np.mean([z[i][1] for z in zb], 0)) / w for i in r]); x = np.log([sc[i] for i in r]); x -= x.mean()
            d = signed(S, n, a, mode).mean(0) - signed(S, n, b, mode).mean(0); gap = max(gap, np.abs(x @ y / (x @ x) - d).max()); change.append(d); tilt.append(y[-1] - y[0]); bias.append(signed(S, n, b, mode).mean(0))
        c, t, s = map(np.array, (change, tilt, bias)); q3 = (0, 2, 10); big = np.abs(c) > 1e-9
        rows.append([a, b, f"{np.mean(first):.3f}", f"{np.mean(last):.3f}", int((np.array(first) < np.array(last) - 1e-9).sum()), int((np.array(last) > 1 + 1e-9).sum()), *(f"{c[:, q].mean():+.3f} ({(c[:, q] < -1e-9).sum()})" for q in q3), *(f"{s[:, q].mean():+.3f} ({(s[:, q] < 0).sum()})" for q in q3), *(f"{(np.sign(t[:, q]) == np.sign(c[:, q]))[big[:, q]].sum()}/{big[:, q].sum()}" for q in q3)])
    table(f"Mechanism, set {lab}, {mode} ({len(N)} networks; largest gap of the identity {gap:.1e})", ["A", "B", "Boxes A/B, smallest radius", "Boxes A/B, largest radius", "Ratio grows in", "More boxes than B at the largest radius in", *(f"Change of D({q}) (falls in)" for q in (0, 2, 10)), *(f"Signed error of B at q={q} (too low in)" for q in (0, 2, 10)), *(f"Two end radii give the sign, q={q}" for q in (0, 2, 10))], rows)
rows = []
for lab, S, N, mode in CASES:
    for a, b in META:
        d, more = [], []
        for n in N:
            r = max(A.choose(n, next(iter(S[n, a].values())), mode)); more.append(np.mean([z[r][0] for z in S[n, a].values()]) > np.mean([z[r][0] for z in S[n, b].values()]) + 1e-9)
            d.append(OUT["largest"](signed(S, n, a, mode)) - OUT["largest"](signed(S, n, b, mode)))
        d, more = np.array(d), np.array(more); rows.append([lab, mode, a, *(x for k in (more, ~more) for x in (int(k.sum()), int((d[k] > 1e-9).sum()), f"{d[k].mean():+.3f}" if k.any() else "--"))])
table("Error of the searches, by whether they use more boxes than the best of the pool at the largest radius", ["Set", "Radii", "Search", "More boxes: networks", "worse in", "mean diff.", "Not more: networks", "worse in", "mean diff."], rows)
table("Networks whose radii change between k<=n and k<n", ["Set", "Change", "Networks"], [[l, sum(A.choose(n, z, "k<=n") != A.choose(n, z, "k<n") for n in N for z in [next(iter(S[n, "ball_fewest"].values()))]), len(N)] for l, S, N in (("A and B", P, NP), ("C", C, NC), ("E", E, NE))])
table("Exact D(0) and error of the fewest balls relative to it", ["Set", "Radii", "Flowers u=2", "Flowers u>2", "Minimal"], [[l, m, *(" to ".join(f"{100 * f(v):.0f} %" for f in (min, max)) for g in (lambda n: n.startswith("flower-2-"), lambda n: n[0] == "f" and not n.startswith("flower-2-"), lambda n: n[0] == "m") for v in [[OUT["largest"](signed(S, n, "ball_fewest", m)) / exact(n)[0] for n in N if g(n)]])] for l, S, N, m in CASES])
rows = []   # asked for by the fourth round: two searches with the same kind of boxes, against each other
for lab, S, N, mode in CASES:
    r, p = test(*(np.array([OUT["largest"](signed(S, n, m, mode)) for n in N]) for m in ("ga", "sa"))); b = np.array([A.boxes(S, n, "ga", "sa", mode) for n in N])
    rows.append([lab, mode, len(N), f"{b.mean():.3f}", int((b < 1 - 1e-9).sum()), *r, f"{p:.4f}"])
table("Genetic algorithm (A) against annealing (B), largest error", ["Set", "Radii", "Networks", "Boxes A/B", "A fewer boxes in", *HEAD[2:7], "p"], rows)
(H / "second-tables.md").write_text("\n".join(out))
