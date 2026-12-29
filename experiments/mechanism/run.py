"""Experiments 2 to 5, see README.md. Needs ../boxes/cover.so.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick]
-> errors.csv (one row per rule) and variance.csv (R squared)
"""
import csv, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "boxes"))
import boxes as B

OLD = B.CASES
NEW = [f"minimal-{m}-3" for m in range(5, 12)] + [f"flower-{a}-4" for a in ("2-6", "2-7", "2-8", "3-6", "3-7", "4-5", "4-6", "5-5")]
GROW = ["flower-2-2-7", "flower-2-3-4", "flower-2-3-6", "flower-2-4-3", "minimal-2-3", "minimal-3-3"]
Q, QF = B.Q, B.Q.astype(float)


class Rows:
    """igraph returns lists of Python objects; hand them over by blocks so a 12 000-node matrix fits."""
    def __init__(self, g): self.g = g
    def distances(self):
        n = self.g.vcount(); D = np.empty((n, n), np.int16)
        for i in range(0, n, 256): D[i:i + 256] = self.g.distances(source=range(i, min(n, i + 256)))
        return D
    def degree(self): return self.g.degree()


_minimal, _flor = B.minimal, B.G.flor
B.minimal = lambda *a: Rows(_minimal(*a))


class _G:
    flor = staticmethod(lambda *a: Rows(_flor(*a)))


B.G = _G


def fit(x, z):
    """D(q) from log partition sums; z has shape (radii, ..., q), with the entropy sum at q = 1."""
    x = x - x.mean(); y = z / np.where(Q == 1, 1, Q - 1)
    return np.tensordot(x, y, 1) / (x @ x)


def r2(X, y):
    X = X - X.mean(0); y = y - y.mean()
    if (y @ y) < 1e-12: return float("nan")
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return 1 - (e @ e) / (y @ y)


def job(name, seed, T):
    D, d, _, nat, log = B.build(name); n = len(D); ex = B.exact(name)
    rng = np.random.default_rng([seed, *name.encode()]); radii = sorted(set(nat) | set(log))
    Z, K, F, M, G = {}, {}, {}, {}, {}
    for r in radii:
        pool = [B.cov(D, rng.permutation(n), r) for _ in range(T)]
        zz = [B.logz(s, n) for s in pool]
        Z[r] = np.array([np.where(Q == 1, h, np.log(a)) for a, h in zz])
        K[r] = np.array([len(s) for s in pool]); F[r] = np.array([s[0] for s in pool])
        m = min((B.mcwr(D, r, 1.0, rng) for _ in range(10)), key=len); a, h = B.logz(m, n)
        G[r] = np.where(Q == 1, h, np.log(a)), len(m)
        a = np.exp(Z[r][:200]).mean(0); M[r] = np.where(Q == 1, Z[r][:200].mean(0), np.log(a))
    out, var = [], []
    for rs, scale in (("natural", nat), ("log", {r: r for r in log})):
        rr = sorted(scale); x = np.log([scale[r] for r in rr])

        def put(rule, z, k):
            e = fit(x, np.array(z)) - ex
            out.append([name, n, d, seed, rs, len(rr), rule, round(float(np.mean([a / K[r][:200].mean() for a, r in zip(k, rr)])), 4),
                        *(round(float(v), 4) for v in (np.abs(e).max(), np.abs(e).mean(), e[0], e[2], e[10]))])

        def pick(rule, f):
            i = [int(f(r)) for r in rr]; put(rule, [Z[r][j] for r, j in zip(rr, i)], [K[r][j] for r, j in zip(rr, i)])

        for t in (10, 50, 200, 1000):
            pick(f"fewest_{t}", lambda r: K[r][:t].argmin())
        pick("median_200", lambda r: np.argsort(K[r][:200], kind="stable")[len(K[r][:200]) // 2])
        put("mean_200", [M[r] for r in rr], [K[r][:200].mean() for r in rr])
        put("memb", [G[r][0] for r in rr], [G[r][1] for r in rr])

        def within(key, val, big):
            def f(r):
                g = np.flatnonzero(key[r] == Counter(key[r].tolist()).most_common(1)[0][0])
                return g[val[r][g].argmax() if big else val[r][g].argmin()]
            return f

        pick("same_k_small_first", within(K, F, False)); pick("same_k_large_first", within(K, F, True))
        pick("same_first_fewest", within(F, K, False)); pick("same_first_most", within(F, K, True))
        e = fit(x, np.array([Z[r] for r in rr])) - ex
        lk, lf = (np.log(np.array([V[r] for r in rr], float)).T for V in (K, F))
        for q in (0, 2, 10):
            var.append([name, seed, rs, q, *(round(r2(X, e[:, q]), 4) for X in (lk, lf, np.hstack([lk, lf])))])
    return out, var


if __name__ == "__main__":
    quick = "--quick" in sys.argv; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    names = ["minimal-2-3", "flower-2-2-5"] if quick else sorted(OLD + NEW + GROW, key=lambda s: s in NEW or s in GROW)
    jobs = [(c, s, 100 if quick else 1000) for c in names for s in ((1, 2) if quick else range(101, 111))]
    tag = "quick-" if quick else ""
    with open(HERE / f"{tag}errors.csv", "w", newline="") as f, open(HERE / f"{tag}variance.csv", "w", newline="") as g, ProcessPoolExecutor(w) as ex:
        a, b = csv.writer(f), csv.writer(g)
        a.writerow("network nodes diameter seed radii n_radii rule boxes_rel err_max err_mean e0 e2 e10".split())
        b.writerow("network seed radii q r2_number r2_first r2_both".split())
        for fu in as_completed([ex.submit(job, *j) for j in jobs]):
            o, v = fu.result(); a.writerows(o); b.writerows(v); f.flush(); g.flush(); print(o[0][:4], flush=True)
