"""Tables of set D and the descriptive checks of experiments 16 and 17, written after seeing results-tables.md.

python extra.py [FOLDER with net-*.npz, ilp-*.npz and sets-*.npz of experiment 14]   -> extra-tables.md
"""
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
H = Path(__file__).parent; X = H.parent; sys.path[:0] = [str(X / "growth"), str(X / "optimum"), str(X / "boxes")]
import analyze as A  # noqa: E402  (first: other folders hold an analyze.py too)
from sums import Q, exact, fit, interval, lnz, read, scales, wilcoxon  # noqa: E402
from evaluate import sizes  # noqa: E402
import boxes as B  # noqa: E402
F = Path(sys.argv[1]) if len(sys.argv) > 1 else X / "optimum/data"
KEYS = ("fewest", "median", "ga", "sa", "solver"); out = ["# Experiment 16: set D and further checks", "", "Written by `extra.py`, after the tables of `results-tables.md`. Descriptive.", ""]


def table(title, head, rows): out.extend([f"## {title}", "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""])


def summary(d):
    h, lo, hi = interval(d); return [f"{d.mean():+.3f}", f"{h:+.3f} ({lo:+.3f}, {hi:+.3f})", f"{int((d < -1e-9).sum())} of {len(d)}", f"{wilcoxon(d):.4f}"]


# Set D: one definition for every column, the mean over draws of the absolute error
Z, box, distinct, sand, R = {}, {}, {}, {}, {}
for p in sorted(F.glob("net-*.npz")):
    z, name = np.load(p), p.stem[4:]; D, R[name] = z["D"], [int(r) for r in z["r"]]; ilp = {r: np.load(F / f"ilp-{name}-{r}.npz") for r in R[name]}; assert np.allclose(z["exact"], exact(name))
    distinct[name] = [len({tuple(sorted(ilp[r][str(j)].tolist())) for j in range(1, 11)}) for r in R[name]]
    sand[name] = {r: (D <= r).mean(1) for r in R[name]}
    for m, k in enumerate(KEYS):
        for j in range(1, 11):
            S = np.load(F / f"sets-{name}-{j}.npz"); rng = np.random.default_rng([14, 7, j, m, *name.encode()])
            for r in R[name]:
                s = sizes(D, ilp[r][str(j)] if k == "solver" else S[f"{k}-{r}"], r, rng); Z[name, k, j, r] = lnz(np.sort(s)[::-1].astype(float), len(D)); box[name, k, j, r] = len(s)


def radii(name, mode):
    con = scales(name); K = [r for i, r in enumerate(con, 1) if r in R[name] and (i < len(con) or mode != "k<n")]
    if "article" in mode: K = R[name]
    return {r: 2 * r + 1 if name[0] == "m" or "2r+1" in mode else r for r in K}


def err(name, k, mode):
    sc = radii(name, mode); v = np.array([np.abs(fit({r: Z[name, k, j, r] for r in sc}, sc, exact(name))) for j in range(1, 11)]); return np.r_[v.max(1).mean(), v.mean(0)]


FL, MI = ([n for n in R if n[0] == c] for c in "fm")
for mode in ("article", "k<=n", "k<n", "article 2r+1", "k<=n 2r+1"):
    rows = []
    for fam, N in (("flowers", FL), ("minimal", MI)):
        E = {k: np.array([err(n, k, mode) for n in N]) for k in KEYS}; bx = {k: np.mean([np.mean([np.mean([box[n, k, j, r] for j in range(1, 11)]) / np.mean([box[n, "solver", j, r] for j in range(1, 11)]) for r in radii(n, mode)]) for n in N]) for k in KEYS}
        rows += [[fam, k, f"{bx[k]:.2f}", *(f"{E[k][:, i].mean():.3f}" for i in (0, 1, 3, 11)), *(summary(E["solver"][:, 0] - E[k][:, 0]) if k != "solver" else ["", "", "", ""])] for k in KEYS]
    table(f"Set D, {mode}: absolute error, mean over draws, and solver minus each", ["Family", "Covering", "Boxes", "Largest", "q=0", "q=2", "q=10", "Mean diff.", "Hodges-Lehmann (95%)", "Solver lower", "p"], rows)
    d = np.array([err(n, "solver", mode) - err(n, "fewest", mode) for n in FL]); table(f"Set D, flowers, {mode}: solver minus fewest, by q", ["q", "Mean diff.", "Hodges-Lehmann (95%)", "Solver lower", "p"], [[q, *summary(d[:, q + 1])] for q in Q])
table("Set D: radii and distinct sets of centers among the ten draws", ["Network", "Radii", "Distinct"], [[n, R[n], distinct[n]] for n in R])
table("Set D: largest error by network", ["Network", *(f"{k}, {m}" for m in ("article", "k<=n", "k<n") for k in ("solver", "fewest"))], [[n, *(f"{err(n, k, m)[0]:.3f}" for m in ("article", "k<=n", "k<n") for k in ("solver", "fewest"))] for n in R])

# Sandbox with every node as a center: Z = mean of M^(q-1); no random choice
C, G = read(H / "sums.csv"), read(X / "growth/sums.csv"); SMALL = {"flower-2-2-5", "flower-2-3-4", "flower-2-4-4", "flower-3-3-4", "minimal-2-4"}; MAIN = sorted({k[0] for k in G} - SMALL)


def sandbox(M, sc, ex):
    y = {r: np.where(Q == 1, np.log(M[r]).mean(), np.log((M[r][:, None] ** (Q - 1.0)).mean(0))) for r in sc}; return np.abs(fit(y, sc, ex))


for lab, S, N, modes in (("C", C, sorted({k[0] for k in C}), ("article", "k<=n", "k<n")), ("E", G, MAIN, ("k<n", "k<=n"))):
    ms = {n: None for n in N}; dia = {}
    for n in N: D, dia[n], *_ = B.build(n); ms[n] = {r: (D <= r).mean(1) for r in next(iter(S[n, "ball_fewest"].values()))}
    A.DIA.update(dia)
    for mode in modes:
        rows = []
        E = np.array([sandbox(ms[n], sc := A.choose(n, ms[n], mode), exact(n)) for n in N])
        for k in ("ball_fewest", "color_fewest"):
            T = np.array([A.errors(S, n, k, mode) for n in N]); rows.append([k, f"{E.max(1).mean():.3f}", f"{T[:, 0].mean():.3f}", *summary(E.max(1) - T[:, 0]), f"{E[:, 0].mean():.3f}", f"{E[:, 2].mean():.3f}", f"{E[:, 10].mean():.3f}"])
        table(f"Sandbox with every node as a center, set {lab}, {mode}", ["Against", "Sandbox", "Other", "Mean diff.", "Hodges-Lehmann (95%)", "Sandbox lower", "p", "q=0", "q=2", "q=10"], rows)
    mode = modes[0]; table(f"Networks with fewer, equal and more boxes than the reference, set {lab}, {mode}", ["Method", "Fewer / equal / more", "Smallest ratio", "Largest ratio"], [[a, "{} / {} / {}".format(*(int(c(x).sum()) for c in (lambda v: v < 1 - 1e-9, lambda v: abs(v - 1) <= 1e-9, lambda v: v > 1 + 1e-9))), f"{x.min():.3f}", f"{x.max():.3f}"] for a, b in A.REF.items() for x in [np.array([A.boxes(S, n, a, b, mode) for n in N])]])

# Minimal model: the minimum has (2m+1)^(n-k) + 1 boxes at step k
rows = []
for m in (2, 3, 4, 5, 8):
    df = np.log(2 * m + 1) / np.log(3); g = lambda n, top: -np.polyfit(np.arange(1, top + 1) * np.log(3), [np.log((2 * m + 1.0) ** (n - k) + 1) for k in range(1, top + 1)], 1)[0] - df
    rows.append([m, f"{df:.3f}", *(f"{g(n, n):+.3f} / {g(n, n - 1):+.3f}" for n in (3, 4, 5, 6, 8, 10))])
table("Minimal model: error of D(0) of the covering with (2m+1)^(n-k)+1 boxes, k up to n / k < n", ["m", "d_f", *(f"n={n}" for n in (3, 4, 5, 6, 8, 10))], rows)
for n in MI:
    m, s = int(n.split("-")[1]), int(n.split("-")[2]); assert [box[n, "solver", 1, r] for r in R[n]] == [(2 * m + 1) ** (s - k) + 1 for k in range(1, s + 1)], n
(H / "extra-tables.md").write_text("\n".join(out)); print("\n".join(out))
