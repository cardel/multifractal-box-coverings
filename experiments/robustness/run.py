"""Experiments 6 and 7, see DESIGN.md. Needs ../boxes/cover.so.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick | --held-out]
-> errors.csv (one row per rule and radii used), fit.csv (R squared), curves.csv (D(q))
"""
import csv, sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "mechanism"))
from run import B, NEW, OLD, Q, fit

HELD_OUT = ["minimal-12-3", "minimal-13-3", "minimal-5-4", "flower-2-9-4", "flower-2-10-4", "flower-3-8-4", "flower-4-7-4", "flower-5-6-4"]


def rank(a):
    """Mean ranks, so that ties do not depend on the order."""
    _, i, c = np.unique(a, return_inverse=True, return_counts=True)
    return (np.cumsum(c) - (c - 1) / 2)[i]


def spearman(a, b):
    a, b = rank(a), rank(b)
    return float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else float("nan")


def rsq(x, z):
    """R squared of ln Z against ln r; z has shape (radii, estimates, q)."""
    x = x - x.mean(); y = z - z.mean(0); b = np.tensordot(x, y, 1) / (x @ x)
    return 1 - ((y - x[:, None, None] * b) ** 2).sum(0) / (y ** 2).sum(0)


def rules(z, k):
    """Index of the covering each rule takes; z is ln Z (coverings, q) and k the number of boxes."""
    g = np.flatnonzero(k == np.bincount(k).argmax())   # coverings with the most frequent number of boxes
    s = z.std(0); u = (z - z.mean(0)) / np.where(s > 1e-12, s, 1)
    return {"fewest": k.argmin(), "median": np.argsort(k, kind="stable")[len(k) // 2],
            "z2_small": z[:, 2].argmin(), "z2_large": z[:, 2].argmax(), "central": (u ** 2).sum(1).argmin(),
            "same_k_z2_small": g[z[g, 2].argmin()], "same_k_z2_large": g[z[g, 2].argmax()]}


def job(name, seed, T):
    D, d, _, nat, log = B.build(name); n = len(D); ex = B.exact(name)
    rng = np.random.default_rng([seed, *name.encode()]); radii = sorted(set(nat) | set(log))
    Z, K, I = {}, {}, {}
    for r in radii:
        pool = [B.cov(D, rng.permutation(n), r) for _ in range(T)]
        zz = [B.logz(s, n) for s in pool]
        Z[r] = np.array([np.where(Q == 1, h, np.log(a)) for a, h in zz]); K[r] = np.array([len(s) for s in pool])
        I[r] = rules(Z[r][:200], K[r][:200])
    out, good, curves = [], [], []
    for rs, scale in (("natural", nat), ("log", {r: r for r in log})):
        rr = sorted(scale)
        sets = [("all", rr)] + ([(f"without_{i + 1}", rr[:i] + rr[i + 1:]) for i in range(len(rr))] if rs == "natural" and len(rr) >= 4 else [])
        for used, ss in sets:
            x = np.log([scale[r] for r in ss])
            for rule in I[rr[0]]:
                D_q = fit(x, np.array([Z[r][I[r][rule]] for r in ss])); e = D_q - ex
                out.append([name, n, seed, rs, len(ss), used, rule, round(float(np.mean([K[r][I[r][rule]] / K[r][:200].mean() for r in ss])), 4),
                            *(round(float(v), 4) for v in (np.abs(e).max(), np.abs(e).mean(), e[0], e[2], e[10])), int(np.abs(e).argmax())])
                if used == "all": curves += [[name, seed, rs, rule, int(q), round(float(v), 4), round(float(w), 4)] for q, v, w in zip(Q, D_q, ex)]
        x, z = np.log([scale[r] for r in rr]), np.array([Z[r] for r in rr])
        e, R = np.abs(fit(x, z) - ex), rsq(x, z)
        for q in (0, 2, 10):
            ok = R[:, q] >= .9
            good.append([name, seed, rs, q, round(spearman(R[:, q], e[:, q]), 4), round(float(ok.mean()), 4), round(float(R[:, q].mean()), 4),
                         round(float(e[ok, q].mean()), 4) if ok.any() else "", round(float(e[:, q].mean()), 4)])
    return out, good, curves


if __name__ == "__main__":
    a = np.array([3., 1, 1, 2]); assert rank(a).tolist() == [4, 1.5, 1.5, 3] and abs(spearman(a, -a) + 1) < 1e-12
    quick = "--quick" in sys.argv; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    names = ["minimal-2-4", "flower-2-4-4", "flower-2-2-5"] if quick else HELD_OUT if "--held-out" in sys.argv else OLD + NEW
    jobs = [(c, s, 1000) for c in names for s in ((1, 2) if quick else range(201, 211))]
    H = {"errors": "network nodes seed radii n_radii used rule boxes_rel err_max err_mean e0 e2 e10 q_max", "fit": "network seed radii q rho_r2_error share_r2_90 r2_mean err_r2_90 err_all",
         "curves": "network seed radii rule q D exact"}
    files = {k: open(HERE / f"{'quick-' if quick else 'held-out-' if '--held-out' in sys.argv else ''}{k}.csv", "w", newline="") for k in H}
    ws = {k: csv.writer(f) for k, f in files.items()}
    for k in H: ws[k].writerow(H[k].split())
    with ProcessPoolExecutor(w) as pool:
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            for k, rows in zip(H, fu.result()): ws[k].writerows(rows); files[k].flush()
            print(rows[0][:2], flush=True)
    for f in files.values(): f.close()
