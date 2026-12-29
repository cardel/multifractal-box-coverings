"""Experiment 13. See README.md.

gcc -O3 -march=native -shared -fPIC -o color.so color.c -lm
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick]   -> errors.csv, boxes.csv
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

import methods as M
from methods import B, HERE

CASES = [f"flower-{u}-{v}-3" for u, vs in ((2, (7, 9, 11, 13)), (3, (8, 9, 10, 11, 12)), (4, (9, 10, 11))) for v in vs] + [f"minimal-{m}-3" for m in (4, 5, 6, 7, 8)]
QUICK = ["flower-2-2-5", "minimal-3-3"]
Q = B.Q


def job(name, seed, T):
    B.T = T
    D, d, _, nat, _ = B.build(name); n, ex, rng = len(D), B.exact(name), np.random.default_rng([13, seed, *name.encode()])
    log = sorted({int(round(x)) for x in np.geomspace(1, d / 2, 8)})
    e = np.argwhere(D == 1); ptr = np.r_[0, np.cumsum(np.bincount(e[:, 0], minlength=n))].astype(np.int32); adj = e[:, 1].astype(np.int32).copy()

    def ball(r):
        s = [B.cov(D, rng.permutation(n), r) for _ in range(T)]; o = np.argsort([len(x) for x in s], kind="stable")
        return {"fewest": s[o[0]], "median": s[o[T // 2]]}
    todo = {"color": lambda r: M.pool(D, 2 * r + 1, rng, T), "de": lambda r: M.de(D, 2 * r + 1, rng, T), "pso": lambda r: M.pso(D, 2 * r + 1, rng, T, ptr, adj),
            "aco": lambda r: M.aco(D, 2 * r + 1, rng, T), "ball": ball, "ga": lambda r: B.ga(D, r, rng), "sa": lambda r: B.sa(D, r, rng)}
    z, k, sec = {}, {}, {}
    for r in sorted(set(nat) | set(log)):
        for m, f in todo.items():
            t0 = time.perf_counter(); out = f(r); sec[m, r] = time.perf_counter() - t0
            for key, s in ({f"{m}_{a}": b for a, b in out.items()} if isinstance(out, dict) else {m: out}).items():
                assert s.sum() == n
                z.setdefault(key, {})[r] = B.logz(s, n); k[key, r] = (len(s), s[0], sec[m, r])
    err = []
    for key, zr in z.items():
        for rs, scale in (("natural", nat), ("log", {r: 2 * r + 1 for r in log})):
            rr = sorted(scale); x = np.log([scale[r] for r in rr]); x = x - x.mean()
            y = np.array([np.where(Q == 1, zr[r][1], np.log(zr[r][0]) / np.where(Q == 1, 1, Q - 1)) for r in rr])
            v = x @ (y - y.mean(0)) / (x @ x) - ex
            err.append([name, n, d, seed, key, rs, len(rr), *(round(float(t), 4) for t in (np.abs(v).max(), np.abs(v).mean(), v[0], v[2], v[10]))])
    return err, [[name, seed, key, r, int(r in nat), c, int(b), round(s, 2)] for (key, r), (c, b, s) in k.items()]


if __name__ == "__main__":
    quick = "--quick" in sys.argv; tag, T = ("quick-", 400) if quick else ("", 9900)
    jobs = [(c, s, T) for c in (QUICK if quick else CASES[::-1]) for s in range(1, 3 if quick else 6)]
    with open(HERE / f"{tag}errors.csv", "w", newline="") as f, open(HERE / f"{tag}boxes.csv", "w", newline="") as g, ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10) as pool:
        e, b = csv.writer(f), csv.writer(g)
        e.writerow("network nodes diameter seed method radii n_radii err_max err_mean e0 e2 e10".split()); b.writerow("network seed method r natural boxes largest seconds".split())
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            x, y = fu.result(); e.writerows(x); b.writerows(y); f.flush(); g.flush(); print(x[0][:4], time.strftime("%H:%M"), flush=True)
