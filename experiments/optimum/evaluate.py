"""Experiment 14, step 3: error of D(q) with one assignment rule for every set of centers. See README.md.

python evaluate.py FOLDER [--quick]   -> errors.csv, boxes.csv
"""
import csv, sys
from pathlib import Path
import numpy as np

Q = np.arange(0, 11)


def sizes(D, c, r, rng):
    """Each node goes to its nearest center; ties at random."""
    d = D[c]; best = d.min(0); assert len(set(c.tolist())) == len(c) and best.max() <= r
    s = np.bincount(np.where(d == best, rng.random(d.shape), 2).argmin(0), minlength=len(c)); assert s.min() > 0 and s.sum() == D.shape[1]
    return s


def error(sz, scale, ex):
    x = np.log(scale) - np.mean(np.log(scale)); y = []
    for s in sz:
        mu = s / s.sum(); y.append(np.where(Q == 1, (mu * np.log(mu)).sum(), np.log((mu[:, None] ** Q.astype(float)).sum(0)) / np.where(Q == 1, 1, Q - 1)))
    y = np.array(y); return x @ (y - y.mean(0)) / (x @ x) - ex


if __name__ == "__main__":
    F = Path(sys.argv[1]); out = F if "--quick" in sys.argv else Path(__file__).parent
    with open(out / "errors.csv", "w", newline="") as f, open(out / "boxes.csv", "w", newline="") as g:
        e, b = csv.writer(f), csv.writer(g); e.writerow("network nodes method draw err_max e0 e2 e10".split()); b.writerow("network method draw r boxes".split())
        for p in sorted(F.glob("net-*.npz")):
            z, name = np.load(p), p.stem[4:]; D, R = z["D"], z["r"]; ilp = {r: np.load(F / f"ilp-{name}-{r}.npz") for r in R}
            for j in range(1, 11):
                S = np.load(F / f"sets-{name}-{j}.npz")
                for m, key in enumerate(("fewest", "median", "ga", "sa", "solver")):
                    C = [ilp[r][str(j)] if key == "solver" else S[f"{key}-{r}"] for r in R]; rng = np.random.default_rng([14, 7, j, m, *name.encode()])
                    v = error([sizes(D, c, r, rng) for c, r in zip(C, R)], z["scale"], z["exact"])
                    e.writerow([name, len(D), key, j, *(round(float(t), 4) for t in (np.abs(v).max(), v[0], v[2], v[10]))])
                    b.writerows([name, key, j, r, len(c)] for c, r in zip(C, R))
