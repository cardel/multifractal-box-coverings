"""Experiment 15. See DESIGN.md.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick]   -> errors.csv, boxes.csv
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "heuristics"))
from run import B, CASES, Q, QUICK  # noqa: E402

SIZES = (10, 20, 50, 100)


def job(name, seed, T):
    B.T = T
    D, d, _, nat, _ = B.build(name); n, ex, rng = len(D), B.exact(name), np.random.default_rng([15, seed, *name.encode()])
    rr = sorted(nat); x = np.log([nat[r] for r in rr]); x = x - x.mean(); err, box = [], []
    for pop in SIZES:
        z = []
        for r in rr:
            t0 = time.perf_counter(); s = B.ga(D, r, rng, pop); sec = time.perf_counter() - t0
            assert s.sum() == n
            z.append(B.logz(s, n)); box.append([name, seed, pop, r, len(s), int(s[0]), round(sec, 2)])
        y = np.array([np.where(Q == 1, a[1], np.log(a[0]) / np.where(Q == 1, 1, Q - 1)) for a in z])
        v = x @ (y - y.mean(0)) / (x @ x) - ex
        err.append([name, seed, pop, len(rr), *(round(float(t), 4) for t in (np.abs(v).max(), v[0], v[2], v[10]))])
    return err, box


if __name__ == "__main__":
    quick = "--quick" in sys.argv; tag, T = ("quick-", 400) if quick else ("", 9900)
    jobs = [(c, s, T) for c in (QUICK if quick else CASES[::-1]) for s in range(1, 3 if quick else 6)]
    with open(HERE / f"{tag}errors.csv", "w", newline="") as f, open(HERE / f"{tag}boxes.csv", "w", newline="") as g, ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10) as pool:
        e, b = csv.writer(f), csv.writer(g)
        e.writerow("network seed population n_radii err_max e0 e2 e10".split()); b.writerow("network seed population r boxes largest seconds".split())
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            x, y = fu.result(); e.writerows(x); b.writerows(y); f.flush(); g.flush(); print(x[0][:2], time.strftime("%H:%M"), flush=True)
