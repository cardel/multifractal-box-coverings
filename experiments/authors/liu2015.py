"""Table 1 of Liu et al. (2015), with their networks, q grid and error, next to the largest error of D(q).

Their E is the error of tau(q) over q = -10..10 (step 1/3) divided by the spread of tau(q).
Flower (2,2) of generation 7, radii 2 to 20 (their Fig. 4). Minimal model m = 2 of generation 5: they do not
give the radii, so two ranges are reported. T orders per radius; they do not give T either (Li et al. 2014 use 1000).
python liu2015.py [T]   -> liu2015.csv
"""
import csv, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "boxes"))
import boxes as B

QQ = np.linspace(-10, 10, 61)
CASES = [("flower-2-2-7", "r = 2..20 (Liu)", range(2, 21)), ("flower-2-2-7", "r = 2, 4, 8, 16, 32", (2, 4, 8, 16, 32)),
         ("minimal-2-5", "r = 1..121", range(1, 122)), ("minimal-2-5", "r = 1, 4, 13, 40, 121", (1, 4, 13, 40, 121))]
TABLE1 = {("flower-2-2-7", "BCC"): 0.01406849, ("flower-2-2-7", "SB"): 0.01408235, ("minimal-2-5", "BCC"): 0.00533030, ("minimal-2-5", "SB"): 0.00623890}


def tau_exact(name):
    _, a, b, *_ = name.split("-"); a, b = int(a), int(b)
    df, g = (math.log(a + b) / math.log(a), 1 + math.log(a + b) / math.log(2)) if name[0] == "f" else (math.log(2 * a + 1) / math.log(3), 1 + math.log(2 * a + 1) / math.log(a))
    return np.array([(q - 1) * df if q < g - 1 else q * df * (g - 2) / (g - 1) for q in QQ])


def lnz(s, n):
    return np.log(((s / n)[:, None] ** QQ).sum(0))


def job(a):
    name, label, radii, seed, T = a
    D, d, deg, nat, _ = B.build(name); n = len(D); rng = np.random.default_rng([seed, *name.encode()])
    box = {r: (nat.get(r, 2 * r + 1) if name[0] == "m" else r) for r in radii}   # abscissa: 2r + 1 for the minimal model
    y = {k: [] for k in ("BCFS", "BCC", "MEMB", "SB")}
    for r in radii:
        pool = [B.cov(D, rng.permutation(n), r) for _ in range(T)]
        y["BCFS"].append(np.log(np.mean([np.exp(lnz(s, n)) for s in pool], 0)))
        y["BCC"].append(lnz(min(pool, key=len), n))
        y["MEMB"].append(lnz(B.mcwr(D, r, 1.0, rng), n))
        m = (D[rng.permutation(n)[:1000]] <= r).sum(1) / n   # 1000 sandboxes
        y["SB"].append(np.log((m[:, None] ** (QQ - 1)).mean(0)))
    x = np.log([box[r] for r in radii]); x = x - x.mean(); te = tau_exact(name); out = []
    for k, v in y.items():
        v = np.array(v); t = x @ (v - v.mean(0)) / (x @ x)
        E = np.sqrt(((te - t) ** 2).mean() / ((te - te.mean()) ** 2).mean())
        i = np.isclose(QQ, np.round(QQ)) & (QQ > -.5) & ~np.isclose(QQ, 1)
        e = np.abs((t - te)[i] / (QQ[i] - 1))
        out.append([name, label, k, seed, T, round(float(E), 5), TABLE1.get((name, k), ""), round(float(e.max()), 4), int(round(QQ[i][e.argmax()])), round(float(-t[np.isclose(QQ, 0)][0]), 4), round(float(-te[np.isclose(QQ, 0)][0]), 4)])
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as p, open(HERE / "liu2015.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("network range method seed T E E_published max_error_Dq at_q D0 D0_exact".split())
        for rows in p.map(job, [(*c, s, int(sys.argv[1]) if len(sys.argv) > 1 else 200) for c in CASES for s in (1, 2, 3)]):
            w.writerows(rows); f.flush()
