"""Experiment 8, see DESIGN.md: centers of the 2018 thesis heuristics against random centers.

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python thesis.py [workers] [--quick]   -> thesis.csv
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
from lamfria import generadores as G, heuristicas as H

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "mechanism"))
from run import B, OLD, Q, fit, _flor, _minimal

T = 200


def job(name, seed, workers, gens):
    D, d, _, nat, log = B.build(name); n = len(D); ex = B.exact(name)
    kind, *a = name.split("-"); g = (_flor if kind == "flower" else _minimal)(*map(int, a))
    assert g.is_connected() and g.vcount() == n   # otherwise the heuristics would number the nodes differently
    radii, out, size = sorted(set(nat) | set(log)), [], {}
    for kind, search in {
        "random": lambda: None,
        "genetic": lambda: H.genetico(g, semilla=seed, distancias=D, iteraciones=gens),
        "annealing": lambda: H.recocido(g, semilla=seed, distancias=D),
        "annealing_cooled": lambda: H.recocido(g, semilla=seed, distancias=D, iteraciones=20000, temperatura_inicial=1e-2, temperatura_final=1e-6),
        "fixed_genetic_size": lambda: size["genetic"], "fixed_annealing_size": lambda: size["annealing"],
    }.items():
        t0 = time.process_time(); s = search(); t1 = time.process_time()
        if isinstance(s, int): c, s = np.random.default_rng([seed, 1, *name.encode()]).choice(n, s, replace=False), None
        else: c = s.centros if s else None
        if s: size[kind] = len(c)
        rng = np.random.default_rng([seed, *name.encode()])   # the same draws for every set of centers
        best, mean = {}, {}
        for r in radii:
            pool = []
            for _ in range(T):
                u = rng.random(n)
                if c is not None: u[c] -= 1
                pool.append(B.cov(D, np.argsort(u), r))
            zz = [B.logz(p, n) for p in pool]; k = np.array([len(p) for p in pool]); j = int(k.argmin())
            best[r] = np.where(Q == 1, zz[j][1], np.log(zz[j][0])), k[j]
            mean[r] = np.where(Q == 1, np.mean([h for _, h in zz]), np.log(np.mean([z for z, _ in zz], 0))), k.mean()
        t2 = time.process_time()
        for rs, scale in (("natural", nat), ("log", {r: r for r in log})):
            rr = sorted(scale); x = np.log([scale[r] for r in rr])
            for rule, v in (("fewest", best), ("mean", mean)):
                e = fit(x, np.array([v[r][0] for r in rr])) - ex
                out.append([name, n, seed, rs, len(rr), kind, rule, round(float(np.mean([v[r][1] for r in rr])), 3), *(round(float(y), 4) for y in (np.abs(e).max(), e[0], e[2], e[10])),
                            len(c) if c is not None else "", round(s.aptitud, 4) if s else "", s.iteraciones if s else "", round(t1 - t0, 2), round(t2 - t1, 2), workers])
    return out


if __name__ == "__main__":
    quick = "--quick" in sys.argv; w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
    jobs = [(c, s, w, 5 if quick else 250) for c in (["flower-2-2-5", "minimal-2-4"] if quick else OLD) for s in ((1, 2) if quick else range(201, 211))]
    with open(HERE / ("quick-thesis.csv" if quick else "thesis.csv"), "w", newline="") as f, ProcessPoolExecutor(w) as pool:
        c = csv.writer(f); c.writerow("network nodes seed radii n_radii centers rule boxes err_max e0 e2 e10 n_centers fitness iterations s_choose s_cover workers".split())
        for fu in as_completed([pool.submit(job, *j) for j in jobs]):
            c.writerows(fu.result()); f.flush(); print(fu.result()[0][:3], flush=True)
