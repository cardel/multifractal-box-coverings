"""Exact signed-rank test and Holm's correction, shared by the analyses."""
import numpy as np


def wilcoxon(d):
    """Exact two-sided signed-rank p; the null distribution of the doubled rank sum comes from a convolution."""
    d = np.round(d[np.abs(d) > 1e-9], 9)
    if not len(d): return 1.0
    a = np.abs(d); rank = np.array([2 * (a < x).sum() + (a == x).sum() + 1 for x in a])
    p = np.ones(1)
    for r in rank: p = (np.append(p, np.zeros(r)) + np.append(np.zeros(r), p)) / 2
    s, c = np.arange(len(p)), rank.sum() / 2
    return float(p[np.abs(s - c) >= abs(rank[d > 0].sum() - c) - 1e-9].sum())


def holm(ps):
    o, out, m = np.argsort(ps), [0.0] * len(ps), 0.0
    for i, j in enumerate(o): m = max(m, min(1.0, (len(ps) - i) * ps[j])); out[j] = m
    return out


assert abs(wilcoxon(np.arange(1., 7)) - 2 / 64) < 1e-12 and abs(wilcoxon(np.array([1., -2, 3])) - .75) < 1e-12
assert np.allclose(holm([.01, .04, .03]), [.03, .06, .06])
