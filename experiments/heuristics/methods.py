"""Published metaheuristics for box covering by colouring, and the ball searches of ../boxes. See DESIGN.md."""
import ctypes, sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "boxes"))
import boxes as B  # noqa: E402

C = ctypes.CDLL(str(HERE / "color.so"))
P, I, U = ctypes.c_void_p, ctypes.c_int, ctypes.c_uint64
C.greedy.argtypes = [P, I, P, I, U, P]
C.pso_step.argtypes = [P, I, P, P, I, P, P, P, P, P]
C.aco.argtypes = [P, I, P, I, I, I, U, P]
a = lambda v: v.ctypes.data
sizes = lambda box: np.sort(np.unique(box, return_counts=True)[1])[::-1].astype(float)
big = lambda rng: int(rng.integers(1, 2**63))


def color(D, order, l, rng):
    n = len(D); box = np.empty(n, np.int32); order = np.ascontiguousarray(order, np.int32)
    return C.greedy(a(D), n, a(order), l, big(rng), a(box)), box


def pool(D, l, rng, T):
    """T random orders; the coverings with the fewest boxes, the median and one at random."""
    s = [color(D, rng.permutation(len(D)), l, rng) for _ in range(T)]
    o = np.argsort([k for k, _ in s], kind="stable")
    return {"fewest": sizes(s[o[0]][1]), "median": sizes(s[o[T // 2]][1])}


def de(D, l, rng, T, NP=40, F=.9, CR=.85):
    """Differential evolution, DE/rand/1 with binomial crossover (Kuang et al. 2014)."""
    n = len(D); X = rng.random((NP, n)); s = [color(D, np.argsort(x), l, rng) for x in X]
    for _ in range(T // NP - 1):
        V = []
        for i in range(NP):
            r = rng.choice(np.delete(np.arange(NP), i), 3, replace=False)
            m = rng.random(n) < CR; m[rng.integers(n)] = True
            V.append(np.where(m, X[r[0]] + F * (X[r[1]] - X[r[2]]), X[i]))
        for i, v in enumerate(V):
            t = color(D, np.argsort(v), l, rng)
            if t[0] <= s[i][0]: X[i], s[i] = v, t
    return sizes(min(s, key=lambda t: t[0])[1])


def pso(D, l, rng, T, ptr, adj, pop=99):
    """Discrete particle swarm (Kuang et al. 2015)."""
    n = len(D); s = [color(D, rng.permutation(n), l, rng) for _ in range(pop)]
    x = [b.copy() for _, b in s]; p = [b.copy() for _, b in s]; kp = [k for k, _ in s]
    v = [rng.integers(0, 2, n).astype(np.int8) for _ in range(pop)]
    j = int(np.argmin(kp)); g, kg = p[j].copy(), kp[j]; seed = np.array([big(rng)], np.uint64)
    for _ in range(T // pop - 1):
        for i in range(pop):
            k = C.pso_step(a(D), n, a(ptr), a(adj), l, a(seed), a(x[i]), a(v[i]), a(p[i]), a(g))
            if k < kp[i]: kp[i], p[i] = k, x[i].copy()
            if k < kg: kg, g = k, x[i].copy()
    return sizes(g)


def aco(D, l, rng, T, ants=30):
    n = len(D); box = np.empty(n, np.int32); order = rng.permutation(n).astype(np.int32)
    C.aco(a(D), n, a(order), l, ants, T // ants, big(rng), a(box))
    return sizes(box)


def valid(D, l, box): return all(D[np.ix_(i, i)].max() < l for i in (np.flatnonzero(box == b) for b in np.unique(box)))
