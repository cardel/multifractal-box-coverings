"""Validity of every returned colouring: all pairs in a box below l. Networks used before experiment 13, short budget."""
import numpy as np, methods as M
from methods import B
seen = []; M.sizes = (lambda f: lambda box: (seen.append(box.copy()), f(box))[1])(M.sizes)
for name in ("flower-2-2-5", "flower-3-3-4", "minimal-3-3"):
    D, d, _, nat, _ = B.build(name); rng = np.random.default_rng(1); n = len(D)
    e = np.argwhere(D == 1); ptr = np.r_[0, np.cumsum(np.bincount(e[:, 0], minlength=n))].astype(np.int32); adj = e[:, 1].astype(np.int32).copy()
    for r in nat:
        l = 2 * r + 1
        for m, f in (("pool", lambda: M.pool(D, l, rng, 990)), ("de", lambda: M.de(D, l, rng, 990)), ("pso", lambda: M.pso(D, l, rng, 990, ptr, adj)), ("aco", lambda: M.aco(D, l, rng, 990))):
            seen.clear(); f(); print(name, r, m, len(seen), all(M.valid(D, l, b) for b in seen))
