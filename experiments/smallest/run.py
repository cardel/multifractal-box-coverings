"""Experiment 10, see DESIGN.md. Needs ../boxes/cover.so.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick | --tables]
-> errors.csv, gaps.csv and results-tables.md
"""
import csv, importlib.util, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent


def module(name, path):
    s = importlib.util.spec_from_file_location(name, HERE.parent / path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m


M, T = module("mechanism_run", "mechanism/run.py"), module("tools", "robustness/tools.py")
B, Q, fit = M.B, M.Q, M.fit


def lnz(s, n):
    a, h = B.logz(s, n); return np.where(Q == 1, h, np.log(a))


def ideal(D, m, steps, k):
    """Sizes of the balls around the nodes that existed k steps before."""
    old = (2 * m + 1) ** (steps - k) + 1; d = D[:old]; near = d.min(0)
    assert near.max() <= (3 ** k - 1) // 2 and ((d == near).sum(0) == 1).all()
    return np.bincount(d.argmin(0), minlength=old).astype(float)


def ideal_flower(D, w, steps, k, deg):
    """Scheme II of Furuya and Yakubo: nearest of the nodes that existed k steps before; ties to the older one."""
    old = ((w - 2) * w ** (steps - k) + w) // (w - 1)
    if k < steps: assert deg[:old].min() >= 2 ** (k + 1) > deg[old:].max()   # older nodes come first
    else: assert k == steps and old == 2 and deg[:2].min() == deg.max()   # the two initial nodes, equal in degree to the next ones
    return np.bincount(D[:old].argmin(0), minlength=old).astype(float)


def job(name, seed):
    D, _, deg, nat, _ = B.build(name); n = len(D); ex = B.exact(name); rng = np.random.default_rng([seed, *name.encode()])
    rr = sorted(nat); x = np.log([nat[r] for r in rr]); few, med, memb = [], [], []
    for r in rr:
        pool = [B.cov(D, rng.permutation(n), r) for _ in range(200)]; k = np.array([len(s) for s in pool])
        few.append(pool[k.argmin()]); med.append(pool[np.argsort(k, kind="stable")[100]]); memb.append(B.mcwr(D, r, 1.0, rng))
    sets = {"median": med, "fewest": few, "fewest_smallest": few[:1] + med[1:], "fewest_others": med[:1] + few[1:]}
    gaps = []
    if name[0] == "f":
        u, v, steps = map(int, name.split("-")[1:]); best = [ideal_flower(D, u + v, steps, k + 1, deg) for k in range(len(rr))] if len(rr) <= steps else []
    else: m, steps = map(int, name.split("-")[1:]); best = [ideal(D, m, steps, k + 1) for k in range(len(rr))]
    if best: sets |= {"ideal": best, "ideal_smallest": best[:1] + med[1:]}
    if name[0] == "m":
        for r, i, *o in zip(rr, best, few, med, memb):
            for rule, s in zip(("fewest", "median", "memb"), o):
                z = lnz(s, n) - lnz(i, n); gaps.append([name, seed, r, rule, len(i), len(s), round(float(z[2]), 4), round(float(z[10]), 4)])
    out = []
    for rule, v in sets.items():
        e = fit(x, np.array([lnz(s, n) for s in v])) - ex
        out.append([name, seed, rule, *(round(float(a), 4) for a in (np.abs(e).max(), e[0], e[2], e[10]))])
    return out, gaps


def tables():
    E, G = defaultdict(list), defaultdict(list)
    for r in csv.DictReader(open(HERE / "errors.csv")): E[r["network"], r["rule"]].append([float(r[k]) for k in ("err_max", "e0", "e2", "e10")])
    for r in csv.DictReader(open(HERE / "gaps.csv")): G[r["network"], int(r["radius"]), r["rule"]].append([int(r["boxes"]) / int(r["boxes_ideal"]), float(r["dlnZ2"]), float(r["dlnZ10"])])
    nets = list(dict.fromkeys(k[0] for k in E)); g = lambda n, a: np.mean(E[n, a], 0)[0]; o = ["## Exchange\n"]
    R = [("fewest_smallest", "median"), ("fewest_others", "median")]
    d = lambda ns, a, b: np.array([g(n, a) - g(n, b) for n in ns]); ps = [T.wilcoxon(d(nets, a, b)) for a, b in R]; h = T.holm(ps)
    o.append("| Family | A against B | Networks | Error A | Error B | Mean difference | A better in | p | p, Holm |\n|---|---|---|---|---|---|---|---|---|")
    for f in ("all", "minimal", "flower"):
        ns = [n for n in nets if f == "all" or n.startswith(f)]
        for i, (a, b) in enumerate(R + [("fewest", "median"), ("fewest", "fewest_smallest")] + [("ideal", "fewest"), ("ideal_smallest", "median"), ("fewest_smallest", "ideal_smallest")]):
            ns_ = [n for n in ns if (n, a) in E and (n, b) in E]; v = d(ns_, a, b); o.append(f"| {f} | {a}, {b} | {len(ns_)} | {np.mean([g(n, a) for n in ns_]):.3f} | {np.mean([g(n, b) for n in ns_]):.3f} | {v.mean():+.3f} | {(v < 0).sum()} | " + (f"{ps[i]:.5f} | {h[i]:.5f} |" if f == "all" and i < 2 else " | |"))
    mi = [n for n in nets if n[0] == "m"]; rules = ("ideal", "fewest", "fewest_smallest", "ideal_smallest", "fewest_others", "median")
    o.append("\n## Largest error by network\n\n| Network | " + " | ".join(rules) + " |\n|---|" + "---|" * 6)
    o += [f"| {n} | " + " | ".join(f"{g(n, r):.3f}" if (n, r) in E else "" for r in rules) + " |" for n in nets]
    o.append("\nSigned error, mean over the networks with an ideal covering:\n\n| Family | Set | q=0 | q=2 | q=10 |\n|---|---|---|---|---|")
    o += [f"| {f} | {r} | " + " | ".join(f"{x:+.3f}" for x in np.mean([np.mean(E[n, r], 0)[1:] for n in nets if n.startswith(f) and (n, "ideal") in E], 0)) + " |" for f in ("minimal", "flower") for r in rules]
    o.append("\n## Distance to the ideal covering\n\n| Radius | Networks | Rule | Boxes against ideal | ln Z(2) minus ideal | ln Z(10) minus ideal |\n|---|---|---|---|---|---|")
    for r in sorted({k[1] for k in G}):
        for rule in ("fewest", "median", "memb"):
            v = [np.mean(G[n, r, rule], 0) for n in mi if (n, r, rule) in G]; a = np.mean(v, 0); o.append(f"| {r} | {len(v)} | {rule} | {a[0]:.3f} | {a[1]:+.3f} | {a[2]:+.3f} |")
    (HERE / "results-tables.md").write_text("\n".join(o) + "\n")


if __name__ == "__main__":
    if "--tables" in sys.argv: tables(); sys.exit()
    quick = "--quick" in sys.argv; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    jobs = [(c, s) for c in (["minimal-2-3", "minimal-2-4", "flower-2-2-5"] if quick else M.OLD + M.NEW) for s in ((1, 2) if quick else range(301, 311))]
    tag = "quick-" if quick else ""
    with open(HERE / f"{tag}errors.csv", "w", newline="") as f, open(HERE / f"{tag}gaps.csv", "w", newline="") as h, ProcessPoolExecutor(w) as pool:
        a, b = csv.writer(f), csv.writer(h); a.writerow("network seed rule err_max e0 e2 e10".split()); b.writerow("network seed radius rule boxes_ideal boxes dlnZ2 dlnZ10".split())
        for fu in as_completed([pool.submit(job, *j) for j in jobs]): x, y = fu.result(); a.writerows(x); b.writerows(y)
    if not quick: tables()
