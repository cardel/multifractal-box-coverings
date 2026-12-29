"""Does a covering with fewer boxes give a more accurate D(q)? See DESIGN.md.

gcc -O3 -march=native -shared -fPIC -o cover.so cover.c -lm
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python boxes.py [workers] [--quick]   -> boxes.csv
"""
import csv, ctypes, math, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import igraph as ig
import numpy as np
from lamfria import generadores as G

HERE = Path(__file__).parent
LIB = ctypes.CDLL(str(HERE / "cover.so"))
P, I = ctypes.c_void_p, ctypes.c_int
LIB.cover.argtypes = [P, I, P, I, P]
LIB.mcwr.argtypes = [P, I, P, I, ctypes.c_double, ctypes.c_uint64, P]
Q = np.arange(0, 11)
T = 200
CASES = ["flower-2-2-5", "flower-2-2-6", "flower-2-3-5", "flower-2-4-4", "flower-2-4-5", "flower-2-5-4",
         "flower-3-3-4", "flower-3-3-5", "flower-3-4-4", "flower-3-5-4", "flower-4-4-4",
         "minimal-2-4", "minimal-2-5", "minimal-3-4", "minimal-4-4"]


def exact(name):
    kind, a, b, *_ = name.split("-")
    a, b = int(a), int(b)
    if kind == "flower":
        df, g = math.log(a + b) / math.log(a), 1 + math.log(a + b) / math.log(2)
    else:
        df, g = math.log(2 * a + 1) / math.log(3), 1 + math.log(2 * a + 1) / math.log(a)
    return np.array([df if q < g - 1 else q / (q - 1) * df * (g - 2) / (g - 1) for q in Q])


def minimal(m, steps):
    e, n = [(0, 1)], 2
    for _ in range(steps):
        f = []
        for a, b in e:
            f += [((a, b)[j % 2], n + j) for j in range(2 * m)] + [(n, n + 1)]
            n += 2 * m
        e = f
    return ig.Graph(n=n, edges=e)


def build(name):
    kind, *a = name.split("-")
    g = G.flor(*map(int, a)) if kind == "flower" else minimal(*map(int, a))
    D = np.ascontiguousarray(np.array(g.distances(), dtype=np.int16))
    d = int(D.max())
    if kind == "flower":
        u = int(a[0])
        nat = {u**k: u**k for k in range(1, 20) if 2 * u**k < d}
    else:
        nat = {(3**k - 1) // 2: 3**k for k in range(1, 20) if 3**k - 1 < d}
    log = sorted({int(round(x)) for x in np.geomspace(1, d / 2, 12)})
    return D, d, np.array(g.degree()), nat, log


def logz(s, n):
    mu = s / n
    return (mu[:, None] ** Q.astype(float)).sum(0), (mu * np.log(mu)).sum()


def cov(D, order, r):
    out = np.empty(len(D), np.int32)
    order = np.ascontiguousarray(order, np.int32)
    return np.sort(out[:LIB.cover(D.ctypes.data, len(D), order.ctypes.data, r, out.ctypes.data)])[::-1].astype(float)


def mcwr(D, r, p, rng):
    out = np.empty(len(D), np.int32)
    prio = rng.permutation(len(D)).astype(np.int32)
    k = LIB.mcwr(D.ctypes.data, len(D), prio.ctypes.data, r, p, int(rng.integers(1, 2**63)), out.ctypes.data)
    return np.sort(out[:k])[::-1].astype(float)


def sa(D, r, rng):
    """Annealing on the order of centres; cost = number of boxes; T evaluations."""
    n = len(D); cur = rng.permutation(n); s = best = cov(D, cur, r); c = len(s)
    for t in np.geomspace(max(1, .02 * c), .05, T - 1):
        i = np.unique(rng.integers(n, size=max(1, n // 100)))
        new = np.concatenate([cur[i], np.delete(cur, i)])
        s = cov(D, new, r)
        if len(s) <= c or rng.random() < np.exp((c - len(s)) / t):
            cur, c = new, len(s)
            if c < len(best): best = s
    return best


def ga(D, r, rng, pop=20):
    """Genetic algorithm on random keys; cost = number of boxes; T evaluations."""
    n = len(D); keys = rng.random((pop, n)); sol = [cov(D, np.argsort(k), r) for k in keys]
    cost = np.array([len(s) for s in sol])
    for _ in range(T - pop):
        a, b = (min(rng.integers(pop, size=2), key=lambda i: cost[i]) for _ in range(2))
        child = np.where(rng.random(n) < .5, keys[a], keys[b])
        m = rng.random(n) < .01
        child[m] = rng.random(m.sum())
        s = cov(D, np.argsort(child), r); w = int(cost.argmax())
        if len(s) <= cost[w]: keys[w], sol[w], cost[w] = child, s, len(s)
    return sol[int(cost.argmin())]


def choose(pool, rng):
    """Coverings picked from one pool: the choice is the only difference."""
    k = np.array([len(s) for s in pool]); o = np.argsort(k, kind="stable")
    tied = sorted((pool[i] for i in np.flatnonzero(k == k.min())), key=tuple)
    return {"fewest": pool[o[0]], "median": pool[o[len(o) // 2]], "most": pool[o[-1]], "one": pool[int(rng.integers(len(pool)))],
            "fewest_lexmin": tied[0], "fewest_lexmax": tied[-1]}, len(tied)


def job(name, seed):
    D, d, deg, nat, log = build(name)
    n, ex, rng = len(D), exact(name), np.random.default_rng([seed, *name.encode()])
    radii = sorted(set(nat) | set(log))
    z, count, secs, ties = {}, {}, {}, {}

    def put(key, r, val, k):
        z.setdefault(key, {})[r] = val; count.setdefault(key, {})[r] = k

    for r in radii:
        for strat in ("random", "low_degree", "p0.25", "p0.5", "p0.75", "p1"):
            t0 = time.perf_counter()
            if strat[0] == "p":
                pool = [mcwr(D, r, float(strat[1:]), rng) for _ in range(T)]
            else:
                pool = [cov(D, np.argsort(rng.random(n) + (2 * deg if strat == "low_degree" else 0)), r) for _ in range(T)]
            secs[strat] = secs.get(strat, 0) + time.perf_counter() - t0
            zz = [logz(s, n) for s in pool]
            put((strat, "mean"), r, (np.mean([a for a, _ in zz], 0), np.mean([b for _, b in zz])), np.mean([len(s) for s in pool]))
            pick, tie = choose(pool, rng)
            if strat == "random": ties[r] = tie
            for rule, s in pick.items():
                if strat == "random" or rule == "fewest": put((strat, rule), r, logz(s, n), len(s))
        for strat, f in (("sa_boxes", sa), ("ga_boxes", ga)):
            t0 = time.perf_counter(); s = f(D, r, rng)
            secs[strat] = secs.get(strat, 0) + time.perf_counter() - t0
            put((strat, "fewest"), r, logz(s, n), len(s))
    rows = []
    for (strat, rule), zr in z.items():
        for rs, scale in (("natural", nat), ("log", {r: r for r in log})):
            rr = sorted(scale); x = np.log([scale[r] for r in rr]); x = x - x.mean()
            y = np.array([np.where(Q == 1, zr[r][1], np.log(zr[r][0]) / np.where(Q == 1, 1, Q - 1)) for r in rr])
            e = x @ (y - y.mean(0)) / (x @ x) - ex
            rows.append([name, n, d, seed, strat, rule, rs, len(rr), round(np.mean([count[strat, rule][r] / count["random", "mean"][r] for r in rr]), 4),
                         *(round(float(v), 4) for v in (np.abs(e).max(), np.abs(e).mean(), e[0], e[2], e[10])), round(np.mean([ties[r] for r in rr]), 1), round(secs[strat], 1)])
    return rows


HEAD = "network nodes diameter seed strategy rule radii n_radii boxes_rel err_max err_mean e0 e2 e10 ties seconds".split()

if __name__ == "__main__":
    quick = "--quick" in sys.argv
    if quick: T = 40
    jobs = [(c, s) for c in (["flower-2-2-5", "flower-3-3-4", "minimal-2-4"] if quick else CASES) for s in range(1, 3 if quick else 11)]
    with open(HERE / ("quick.csv" if quick else "boxes.csv"), "w", newline="") as f, ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6) as pool:
        w = csv.writer(f); w.writerow(HEAD)
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            w.writerows(fu.result()); f.flush(); print(fu.result()[0][:4], flush=True)
