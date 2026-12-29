"""Experiment 14, step 1: distances and the sets of centers that do not need the solver. See README.md.

OMP_NUM_THREADS=1 python centers.py FOLDER [workers] [--quick | --nets]   (--nets writes only the distances)
"""
import sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent.parent / "boxes"))
import boxes as B

FLOWERS = [(2, 6), (2, 8), (2, 12), (2, 14), (2, 15), (3, 7), (3, 13), (3, 14), (4, 12), (4, 13), (5, 12)]
CASES = [f"flower-{u}-{v}-3" for u, v in FLOWERS] + [f"minimal-{m}-3" for m in (4, 5, 6, 7, 8)]
QUICK = ["flower-2-2-5", "flower-3-3-4", "minimal-3-3"]


class Sizes(np.ndarray):
    """Box sizes that remember the order that produced them, so that the genetic algorithm and annealing return it."""
    order = None


raw = B.cov
def cov(D, order, r):
    s = raw(D, order, r).view(Sizes); s.order = np.asarray(order, np.int32).copy()
    return s


def chosen(D, order, r):
    """Centers that open a box when nodes are visited in this order."""
    free, out = np.ones(len(D), bool), []
    for c in order:
        if free[c]: out.append(c); free &= D[c] > r
    return np.array(out, np.int32)


def job(folder, name, seed, T):
    B.T, B.cov = T, cov
    D, d, _, nat, _ = B.build(name); n, rng = len(D), np.random.default_rng([14, seed, *name.encode()]); out = {}
    if seed == 1: np.savez(f"{folder}/net-{name}.npz", D=D, r=list(nat), scale=[nat[r] for r in nat], exact=B.exact(name))
    if T == 0: return name, seed, time.strftime("%H:%M")
    for r in nat:
        s = [cov(D, rng.permutation(n), r) for _ in range(T)]; o = np.argsort([len(x) for x in s], kind="stable")
        for key, x in (("fewest", s[o[0]]), ("median", s[o[T // 2]]), ("ga", B.ga(D, r, rng)), ("sa", B.sa(D, r, rng))):
            c = chosen(D, x.order, r); assert len(c) == len(x); out[f"{key}-{r}"] = c
        del s
    np.savez(f"{folder}/sets-{name}-{seed}.npz", **out)
    return name, seed, time.strftime("%H:%M")


if __name__ == "__main__":
    quick = "--quick" in sys.argv; folder = sys.argv[1]; Path(folder).mkdir(parents=True, exist_ok=True)
    w = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 8
    with ProcessPoolExecutor(w) as pool:
        for f in [pool.submit(job, folder, c, s, 0 if "--nets" in sys.argv else 400 if quick else 9900) for c in (QUICK if quick else CASES) for s in range(1, 2 if "--nets" in sys.argv else 11)]: print(*f.result(), flush=True)
