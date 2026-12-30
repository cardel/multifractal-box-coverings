"""Tables of experiments 16 and 17. python analyze.py   -> results-tables.md here and in ../radii"""
import sys
from pathlib import Path
import numpy as np
from sums import Q, exact, fit, holm, interval, read, scales, wilcoxon
DIA = {}   # diameters, for files that also hold logarithmic radii
H = Path(__file__).parent; sys.path.insert(0, str(H)); REF = {m: "color_fewest" for m in ("de", "pso", "aco")} | {m: "ball_fewest" for m in ("ga", "sa")}
POOL = [("ball_fewest", "ball_median"), ("color_fewest", "color_median"), ("ball_fewest", "ball_mean"), ("ball_fewest", "ball_lexmax")]


def choose(name, have, mode):
    """Radius -> box size. mode: article, k<=n, k<n, with '2r+1' or 'log r', 'log 2r+1'."""
    con = scales(name); have = {r for r in have if 2 * r < DIA.get(name, 10 ** 9)}
    if mode.startswith("log"): return None
    keep = {r: l for i, (r, l) in enumerate(con.items(), 1) if r in have and (i < len(con) or "k<n" not in mode)}
    if "article" in mode and name[0] == "f":   # powers of u beyond the construction
        u = int(name.split("-")[1]); keep = {r: r for r in have if r in {u ** k for k in range(1, 20)} and r > 1}
    return {r: 2 * r + 1 for r in keep} if "2r+1" in mode else keep


def errors(S, net, m, mode, logs=None):
    """Mean over seeds of (largest, |q=0|, |q=2|, |q=10|)."""
    ex, out = exact(net), []
    for z in S[net, m].values():
        sc = {r: (2 * r + 1 if "2r+1" in mode else r) for r in logs[net]} if mode.startswith("log") else choose(net, z, mode)
        v = np.abs(fit({r: z[r][1] for r in sc}, sc, ex)); out.append([v.max(), v[0], v[2], v[10]])
    return np.mean(out, 0)


def boxes(S, net, a, b, mode):
    ra = S[net, a]; rb = S[net, b]; R = choose(net, next(iter(ra.values())), mode)
    return np.mean([np.mean([z[r][0] for z in ra.values()]) / np.mean([z[r][0] for z in rb.values()]) for r in R])


def compare(S, nets, pairs, mode, logs=None, correct=True):
    rows, ps = [], []
    for a, b in pairs:
        A, B_ = (np.array([errors(S, n, m, mode, logs) for n in nets]) for m in (a, b)); d = np.where(np.abs(A - B_) < 1e-9, 0, A - B_); p = wilcoxon(d[:, 0]); ps.append(p); h, lo, hi = interval(d[:, 0])
        k = "" if mode.startswith("log") else f"{np.mean([boxes(S, n, a, b, mode) for n in nets]):.3f}"
        rows.append([a, b, k, f"{A[:, 0].mean():.3f}", f"{B_[:, 0].mean():.3f}", f"{d[:, 0].mean():+.3f}", f"{h:+.3f} ({lo:+.3f}, {hi:+.3f})", f"{int((d[:, 0] < 0).sum())} / {int((d[:, 0] == 0).sum())} / {int((d[:, 0] > 0).sum())}", f"{p:.4f}", *(f"{x:+.3f}" for x in d[:, 1:].mean(0))])
    for r, q in zip(rows, holm(ps) if correct else ps): r.insert(9, f"{q:.4f}" if correct else "")
    return rows


HEADS = ["A", "B", "Boxes A/B", "Error A", "Error B", "Mean A-B", "Hodges-Lehmann (95%)", "A lower / equal / larger", "p", "Holm", "q=0", "q=2", "q=10"]
def table(out, title, rows, h=HEADS): out += [f"## {title}", "", "| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""]


def growth():
    from run import MAIN, SMALL
    S = read(H / "sums.csv"); out = ["# Experiment 17: tables", "", "Written by `analyze.py`. The last three columns are mean differences of the absolute error at that q.", ""]; meta = list(REF.items())
    table(out, "Test 1: metaheuristics, k < n", compare(S, MAIN, meta, "k<n")); table(out, "Test 2: pool rule, k < n", compare(S, MAIN, POOL, "k<n"))
    for t, m in (("k up to n", "k<=n"), ("k < n, box size 2r+1 in every network", "k<n 2r+1")):
        for l, p in (("metaheuristics", meta), ("pool rule", POOL)): table(out, f"Descriptive: {l}, {t}", compare(S, MAIN, p, m, correct=False))
    for f, l in (("f", "flowers"), ("m", "minimal models")): table(out, f"Descriptive: {l}, k < n", compare(S, [n for n in MAIN if n[0] == f], meta + POOL, "k<n", correct=False))
    ms = ["ideal", "ball_fewest", "ball_median", "ball_mean", "ball_lexmax", "ga", "sa", "color_fewest", "color_median", "de", "pso", "aco"]
    for mode in ("k<n", "k<=n"): table(out, f"Error by network, {mode}", [[n, len(choose(n, next(iter(S[n, "ga"].values())), mode)), *(f"{errors(S, n, m, mode)[0]:.3f}" for m in ms)] for n in sorted(MAIN + SMALL)], ["Network", "Radii", *ms])
    (H / "results-tables.md").write_text("\n".join(out)); print("\n".join(out))


def radii():
    R = H.parent / "radii"; C, P = read(R / "sums.csv"), read(R / "pools.csv"); out = ["# Experiment 16: tables", "", "Written by `../growth/analyze.py`. The last three columns are mean differences of the absolute error at that q.", ""]; sys.path.insert(0, str(H.parent / "boxes")); import boxes as B
    nc, na = (sorted({k[0] for k in S}) for S in (C, P)); D = {n: next(iter(P[n, "ideal"].values())) if (n, "ideal") in P else {} for n in na}; dia = {n: int(B.build(n)[1]) for n in nc + na}; DIA.update(dia)
    lc = {n: sorted({int(round(x)) for x in np.geomspace(1, dia[n] / 2, 8)}) for n in nc}; la = {n: sorted({int(round(x)) for x in np.geomspace(1, dia[n] / 2, 12)}) for n in na}
    for t, m in (("radii of the article", "article"), ("k up to n", "k<=n"), ("k < n", "k<n"), ("radii of the article, 2r+1", "article 2r+1"), ("k up to n, 2r+1", "k<=n 2r+1"), ("logarithmic radii, box size r", "log r"), ("logarithmic radii, box size 2r+1", "log 2r+1")):
        table(out, f"Set C, {t}", compare(C, nc, list(REF.items()), m, lc) + compare(C, nc, POOL[:2], m, lc, False)); table(out, f"Sets A and B, {t}", compare(P, na, [POOL[0], *POOL[2:]], m, la, False))
    ok = [n for n in na if D[n]]
    for m in ("k<=n", "k<n"): table(out, f"Ideal covering on sets A and B, {m}, by network", [[n, *(f"{errors(P, n, k, m)[0]:.3f}" for k in ("ideal", "ball_fewest", "ball_median"))] for n in ok if set(choose(n, next(iter(P[n, "ball_fewest"].values())), m)) <= set(D[n])], ["Network", "Ideal", "Fewest", "Median"])
    (R / "results-tables.md").write_text("\n".join(out)); print("\n".join(out))


if __name__ == "__main__": (radii if "radii" in sys.argv else growth)()
