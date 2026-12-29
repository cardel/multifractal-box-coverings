"""Experiment 14, step 2: coverings from the integer program. Needs scipy (1.18.1 used). See DESIGN.md.

OMP_NUM_THREADS=1 python solver.py FOLDER [workers] [--quick]   -> solver.csv, FOLDER/ilp-*.npz
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

LIMIT = (600, 60)


def job(folder, name, r, limit):
    D = np.load(f"{folder}/net-{name}.npz")["D"]; n, one = len(D), np.ones(len(D)); t0 = time.time()
    cover = LinearConstraint(csr_matrix((D <= r).astype(float)), 1, np.inf); opt = dict(integrality=one, bounds=Bounds(0, 1))
    s = milp(one, constraints=cover, options=dict(time_limit=limit[0]), **opt); assert s.x is not None, (name, r, s.message)
    first = np.flatnonzero(s.x > .5).astype(np.int32); k = len(first); t1 = time.time() - t0; assert (D[first].min(0) <= r).all()
    out, back = {"first": first}, 0
    for j in range(1, 11):
        w = np.random.default_rng([14, 99, j, *name.encode()]).random(n)
        t = milp(-w, constraints=[cover, LinearConstraint(np.ones((1, n)), k, k)], options=dict(time_limit=limit[1]), **opt)
        c = first if t.x is None else np.flatnonzero(t.x > .5).astype(np.int32)
        if len(c) != k or not (D[c].min(0) <= r).all(): c, t.x = first, None
        back += t.x is None; out[str(j)] = c
    np.savez(f"{folder}/ilp-{name}-{r}.npz", **out)
    return [name, n, r, k, round(float(s.mip_dual_bound), 3), int(s.status == 0), back, len({tuple(out[str(j)]) for j in range(1, 11)}), round(t1, 1), round(time.time() - t0, 1)]


if __name__ == "__main__":
    folder = Path(sys.argv[1]); quick = "--quick" in sys.argv; w = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 6
    todo = [(p.stem[4:], int(r), len(np.load(p)["D"])) for p in folder.glob("net-*.npz") for r in np.load(p)["r"]]
    with open((folder if quick else Path(__file__).parent) / "solver.csv", "w", newline="") as f, ProcessPoolExecutor(w) as pool:
        o = csv.writer(f); o.writerow("network nodes r boxes bound proved fallbacks distinct seconds_first seconds".split())
        for x in as_completed([pool.submit(job, folder, a, r, (20, 5) if quick else LIMIT) for a, r, n in sorted(todo, key=lambda t: -t[2])]):
            o.writerow(x.result()); f.flush(); print(*x.result(), time.strftime("%H:%M"), flush=True)
