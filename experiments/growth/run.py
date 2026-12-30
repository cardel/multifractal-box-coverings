"""Experiment 17, see DESIGN.md. Needs ../boxes/cover.so and ../heuristics/color.so.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick]   -> sums.csv
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
H = Path(__file__).parent; sys.path[:0] = [str(H), str(H.parent / "heuristics")]
import methods as M  # noqa: E402
from methods import B  # noqa: E402
from sums import HEAD, lnz, scales  # noqa: E402

MAIN = [f"flower-{x}" for x in "2-2-6 2-3-5 2-4-5 2-5-4 2-6-4 2-7-4 3-3-5 3-4-4 3-5-4 3-6-4 4-4-4 4-5-4".split()] + ["minimal-2-5", "minimal-3-4", "minimal-4-4"]
SMALL = ["flower-2-2-5", "flower-2-3-4", "flower-2-4-4", "flower-3-3-4", "minimal-2-4"]


def ideal(D, name, k):
    """Balls around the nodes that existed k steps before; ties to the older one. As in ../smallest."""
    kind, *a = name.split("-"); a = list(map(int, a)); s = a[-1] - k
    old = ((a[0] + a[1] - 2) * (a[0] + a[1]) ** s + a[0] + a[1]) // (a[0] + a[1] - 1) if kind == "flower" else (2 * a[0] + 1) ** s + 1
    return np.bincount(D[:old].argmin(0), minlength=old).astype(float)


def balls(D, r, rng, T):
    n = len(D); pool = [B.cov(D, rng.permutation(n), r) for _ in range(T)]; c = np.array([len(s) for s in pool]); o = np.argsort(c, kind="stable")
    tied = [pool[i] for i in np.flatnonzero(c == c.min())]; z = [B.logz(s, n) for s in pool]
    mean = np.where(B.Q == 1, np.mean([b for _, b in z]), np.log(np.mean([a for a, _ in z], 0)))
    return {"ball_fewest": pool[o[0]], "ball_median": pool[o[T // 2]], "ball_lexmax": max(tied, key=tuple)}, (c.mean(), mean)


def job(name, seed, T):
    t0 = time.perf_counter(); B.T = T; D, _, _, nat, _ = B.build(name); n = len(D); rng = np.random.default_rng([17, seed, *name.encode()]); rows = []
    e = np.argwhere(D == 1); ptr = np.r_[0, np.cumsum(np.bincount(e[:, 0], minlength=n))].astype(np.int32); adj = e[:, 1].astype(np.int32).copy()
    for k, r in enumerate(scales(name), 1):
        if r not in nat: continue
        l = 2 * r + 1; s, (c, z) = balls(D, r, rng, T); rows.append([name, seed, "ball_mean", r, c, *z])
        s |= {f"color_{a}": b for a, b in M.pool(D, l, rng, T).items()}
        s |= {"de": M.de(D, l, rng, T), "pso": M.pso(D, l, rng, T, ptr, adj), "aco": M.aco(D, l, rng, T), "ga": B.ga(D, r, rng), "sa": B.sa(D, r, rng), "ideal": ideal(D, name, k)}
        for m, v in s.items(): assert v.sum() == n; rows.append([name, seed, m, r, len(v), *lnz(v, n)])
    return rows, time.perf_counter() - t0


if __name__ == "__main__":
    quick = "--quick" in sys.argv; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
    jobs = [(c, s, 400 if quick else 9900) for c in (["flower-2-2-5", "minimal-2-4"] if quick else sorted(MAIN + SMALL, key=lambda c: c not in MAIN)) for s in range(1, 2 if quick else 6)]
    with open(H / ("quick-sums.csv" if quick else "sums.csv"), "w", newline="") as f, ProcessPoolExecutor(w) as pool:
        o = csv.writer(f); o.writerow(HEAD)
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            rows, t = fu.result(); o.writerows([[*x[:4], round(float(x[4]), 2), *(f"{v:.10g}" for v in x[5:])] for x in rows]); f.flush(); print(rows[0][:2], round(t), time.strftime("%H:%M"), flush=True)
