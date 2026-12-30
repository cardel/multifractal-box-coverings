"""Experiment 16, see DESIGN.md. Needs ../boxes/cover.so and ../heuristics/color.so.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python run.py [workers] [--quick]   -> sums.csv, pools.csv
"""
import csv, importlib.util, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
H = Path(__file__).parent; X = H.parent; sys.path[:0] = [str(X / "growth"), str(X / "heuristics")]
from sums import HEAD, lnz, scales  # noqa: E402


def module(name, path):
    s = importlib.util.spec_from_file_location(name, X / path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m


R13, G, M5 = module("run13", "heuristics/run.py"), module("run17", "growth/run.py"), module("run2", "mechanism/run.py"); B = R13.B
SAVED = {(t["network"], t["seed"], t["method"], t["radii"]): t["err_max"] for t in csv.DictReader(open(X / "heuristics/errors.csv"))}


def again(name, seed, T):
    """Experiment 13 with the same random numbers; keeps the box sizes that it did not store."""
    raw, seen = B.logz, []
    def keep(s, n): seen.append(lnz(s, n)); return raw(s, n)
    B.logz = keep
    try: err, box = R13.job(name, seed, T)
    finally: B.logz = raw
    assert len(seen) == len(box)
    if T == 9900:
        for e in err: assert float(SAVED[name, str(seed), e[4], e[5]]) == e[7], (name, seed, e[4])
    return [[name, seed, b[2], b[3], b[5], *z] for b, z in zip(box, seen)]


def pools(name, seed, T):
    """Pools of 200 on sets A and B, with new random numbers, on construction and logarithmic radii."""
    D, _, _, nat, log = B.build(name); n = len(D); rng = np.random.default_rng([16, seed, *name.encode()]); rows = []; con = scales(name)
    for r in sorted(set(nat) | set(log)):
        s, (c, z) = G.balls(D, r, rng, 200); rows.append([name, seed, "ball_mean", r, c, *z])
        if r in con: s["ideal"] = G.ideal(D, name, list(con).index(r) + 1)
        for m, v in s.items(): rows.append([name, seed, m, r, len(v), *lnz(v, n)])
    return rows


if __name__ == "__main__":
    quick = "--quick" in sys.argv; tag = "quick-" if quick else ""; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
    a = [(again, c, s, 400 if quick else 9900) for c in (R13.QUICK if quick else R13.CASES[::-1]) for s in range(1, 2 if quick else 6)]
    b = [(pools, c, s, 200) for c in (R13.QUICK if quick else M5.OLD + M5.NEW) for s in range(1, 2 if quick else 11)]
    for file, jobs in (("pools.csv", b), ("sums.csv", a)):
        with open(H / (tag + file), "w", newline="") as f, ProcessPoolExecutor(w) as pool:
            o = csv.writer(f); o.writerow(HEAD)
            for fu in as_completed([pool.submit(*j) for j in jobs]):
                rows = fu.result(); o.writerows([[*x[:4], round(float(x[4]), 2), *(f"{v:.10g}" for v in x[5:])] for x in rows]); f.flush(); print(file, rows[0][:2], time.strftime("%H:%M"), flush=True)
