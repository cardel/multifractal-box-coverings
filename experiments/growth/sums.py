"""Partition sums on disk, and the fit of D(q) on any set of radii. Shared by experiments 16 and 17."""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
X = Path(__file__).parent.parent; sys.path.insert(0, str(X / "robustness"))
from tools import holm, wilcoxon  # noqa: E402,F401
Q = np.arange(11)
HEAD = "network seed method r boxes".split() + [f"z{q}" for q in Q]


def lnz(s, n):
    """ln of the partition sum for each q; at q = 1, the sum of mu ln mu."""
    mu = s / n; return np.where(Q == 1, (mu * np.log(mu)).sum(), np.log((mu[:, None] ** Q.astype(float)).sum(0)))


def read(path):
    """{(network, method): {seed: {r: (boxes, lnz)}}}"""
    out = defaultdict(lambda: defaultdict(dict))
    for t in csv.reader(open(path)):
        if t[0] != "network": out[t[0], t[2]][int(t[1])][int(t[3])] = float(t[4]), np.array(t[5:], float)
    return out


def scales(name):
    """Every radius of the construction up to the number of steps, with its box size, in order of k."""
    kind, *a = name.split("-"); a = list(map(int, a))
    return {a[0] ** k: a[0] ** k for k in range(1, a[-1] + 1)} if kind == "flower" else {(3 ** k - 1) // 2: 3 ** k for k in range(1, a[-1] + 1)}


def exact(name):
    kind, *a = name.split("-"); a = list(map(int, a))
    df, g = (np.log(a[0] + a[1]) / np.log(a[0]), 1 + np.log(a[0] + a[1]) / np.log(2)) if kind == "flower" else (np.log(2 * a[0] + 1) / np.log(3), 1 + np.log(2 * a[0] + 1) / np.log(a[0]))
    return np.array([df if q < g - 1 else q / (q - 1) * (g - 2) / (g - 1) * df for q in Q])


def fit(z, scale, ex):
    """Signed error of D(q); z maps radius to lnz and scale maps radius to box size."""
    r = sorted(scale); x = np.log([scale[i] for i in r]); x = x - x.mean()
    y = np.array([z[i] for i in r]) / np.where(Q == 1, 1, Q - 1)
    return x @ (y - y.mean(0)) / (x @ x) - ex


def interval(d, level=.95):
    """Hodges-Lehmann estimate and the interval that inverts the exact signed-rank test."""
    n = len(d); w = np.sort([(d[i] + d[j]) / 2 for i in range(n) for j in range(i, n)]); c = np.ones(1)
    for r in range(1, n + 1): c = (np.append(c, np.zeros(r)) + np.append(np.zeros(r), c)) / 2
    k = int((np.cumsum(c) <= (1 - level) / 2).sum())
    return (float(np.median(w)), float(w[k - 1]), float(w[-k])) if k else (float(np.median(w)), float("nan"), float("nan"))
