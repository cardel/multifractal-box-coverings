"""Tables for experiments 6 to 8. Written while the run was going, before reading it.
python analyze.py [--held-out RULE] > results-tables.md
"""
import csv, sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from tools import wilcoxon, holm

H = "| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p | p, Holm |\n|---|---|---|---|---|---|---|---|"
fam = lambda ns, f: [n for n in ns if n.startswith(f)]


def load(path, keys, vals):
    E = defaultdict(list)
    for r in csv.DictReader(open(HERE / path)):
        for v in vals:
            if r[v] != "": E[(*(r[k] for k in keys), v)].append(float(r[v]))
    return E


def block(tests, get):
    """tests: (label, networks, A, B); Holm over the whole block."""
    ps, rows = [], []
    for l, ns, a, b in tests:
        A, B = (np.array([get(n, x) for n in ns]) for x in (a, b)); d = A - B; ps.append(wilcoxon(d))
        rows.append(f"| {l} | {len(ns)} | {A.mean():.3f} | {B.mean():.3f} | {d.mean():+.3f} | {(d < 0).sum()} |")
    print(H)
    for r, p, h in zip(rows, ps, holm(ps)): print(f"{r} {p:.5f} | {h:.5f} |")


def plain(tests, get):
    print("| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in |\n|---|---|---|---|---|---|")
    for l, ns, a, b in tests:
        A, B = (np.array([get(n, x) for n in ns]) for x in (a, b)); d = A - B
        print(f"| {l} | {len(ns)} | {A.mean():.3f} | {B.mean():.3f} | {d.mean():+.3f} | {(d < 0).sum()} |")


def goodness(tag, nets):
    F = load(f"{tag}fit.csv", ("network", "radii", "q"), ("rho_r2_error", "share_r2_90", "r2_mean", "err_r2_90", "err_all"))
    print("\n### R squared and error, mean over networks\n\n| Family | Radii | q | Mean R2 | Share with R2 of 0.9 or more | Error of those | Error of all | Rank correlation, mean (range) | Networks with negative correlation |\n|---|---|---|---|---|---|---|---|---|")
    for f in ("minimal", "flower"):
        for rs in ("natural", "log"):
            for q in ("0", "2", "10"):
                v = lambda k: np.array([np.mean(F[(n, rs, q, k)]) for n in fam(nets, f) if (n, rs, q, k) in F]); rho = v("rho_r2_error")
                print(f"| {f} | {rs} | {q} | {v('r2_mean').mean():.3f} | {v('share_r2_90').mean():.2f} | {v('err_r2_90').mean():.3f} | {v('err_all').mean():.3f} | {np.nanmean(rho):+.2f} ({np.nanmin(rho):+.2f} to {np.nanmax(rho):+.2f}) | {(rho < 0).sum()} of {len(rho)} |")


def main(tag=""):
    E = load(f"{tag}errors.csv", ("network", "radii", "used", "rule"), ("err_max", "boxes_rel", "e0", "e2", "e10"))
    nets = list(dict.fromkeys(k[0] for k in E)); long = [n for n in nets if (n, "natural", "without_1", "fewest", "err_max") in E]
    g = lambda n, x, v="err_max": float(np.mean(E[(n, "natural", *x, v)]))
    last = {n: max(k[2] for k in E if k[0] == n and k[2] != "all") for n in long}
    al = lambda r: ("all", r)
    if tag:
        rule = sys.argv[2]; print("## Held-out networks\n")
        block([(f"{rule}, fewest", nets, al(rule), al("fewest"))], g)
        print("\n| Network | Fewest | " + rule + " | Median |\n|---|---|---|---|")
        for n in nets: print(f"| {n} | " + " | ".join(f"{g(n, al(r)):.3f}" for r in ("fewest", rule, "median")) + " |")
        return
    print("## Experiment 6: one radius less\n")
    cut = lambda n, x: g(n, (last[n] if x[0] == "last" else x[0], x[1]))
    block([("without the smallest: fewest, median", long, ("without_1", "fewest"), ("without_1", "median")), ("without the largest: fewest, median", long, ("last", "fewest"), ("last", "median"))], cut)
    print("\nDescriptive:\n")
    plain([("all radii: fewest, median", long, al("fewest"), al("median"))] + [(f"{f}, {l}: fewest, median", fam(long, f), (u, "fewest"), (u, "median")) for f in ("minimal", "flower") for l, u in (("all radii", "all"), ("without the smallest", "without_1"), ("without the largest", "last"))], cut)
    print("\n| Network | Rule | All | " + " | ".join(f"Without {i}" for i in range(1, 6)) + " |\n|---|---|---|" + "---|" * 5)
    for n in long:
        for r in ("fewest", "median"): print(f"| {n} | {r} | {g(n, al(r)):.3f} | " + " | ".join(f"{g(n, (f'without_{i}', r)):.3f}" if (n, "natural", f"without_{i}", r, "err_max") in E else "" for i in range(1, 6)) + " |")
    if (HERE / f"{tag}fit.csv").exists(): goodness(tag, nets)
    print("\n## Experiment 7: choosing by sizes\n")
    R = (("z2_small", "smallest Z(2)"), ("z2_large", "largest Z(2)"), ("central", "central"))
    block([(f"{l}, fewest", nets, al(r), al("fewest")) for r, l in R], g)
    print("\nDescriptive:\n")
    plain([(f"{f}: {l}, fewest", fam(nets, f), al(r), al("fewest")) for f in ("minimal", "flower") for r, l in R] +
          [(f"{f}: same number, smallest Z(2), largest", fam(nets, f), al("same_k_z2_small"), al("same_k_z2_large")) for f in ("minimal", "flower")] +
          [("all: fewest, median", nets, al("fewest"), al("median"))], g)
    print("\n| Rule | Family | Boxes | Signed error, q=0 | q=2 | q=10 | Largest error | SD across seeds |\n|---|---|---|---|---|---|---|---|")
    for r in ("fewest", "median", "z2_small", "z2_large", "central"):
        for f in ("minimal", "flower"):
            sd = np.mean([np.std(E[(n, "natural", "all", r, "err_max")], ddof=1) for n in fam(nets, f)])
            print(f"| {r} | {f} | " + " | ".join(f"{np.mean([g(n, al(r), v) for n in fam(nets, f)]):.3f}" for v in ("boxes_rel", "e0", "e2", "e10", "err_max")) + f" | {sd:.3f} |")


def thesis():
    E = load("thesis.csv", ("network", "radii", "centers", "rule"), ("err_max", "boxes", "s_choose", "s_cover", "fitness", "iterations"))
    nets = list(dict.fromkeys(k[0] for k in E)); g = lambda n, x, v="err_max": float(np.mean(E[(n, *x, v)])); N = lambda c, r="fewest", rs="natural": (rs, c, r)
    C = ("genetic", "annealing", "annealing_cooled", "fixed_genetic_size", "fixed_annealing_size")
    print("\n## Experiment 8: thesis heuristics\n")
    block([(f"{c}, random", nets, N(c), N("random")) for c in C[:2]], g)
    print("\nDescriptive:\n")
    plain([(f"{f}: {c}, random", fam(nets, f), N(c), N("random")) for f in ("minimal", "flower") for c in C] + [(f"all: {c}, random", nets, N(c), N("random")) for c in C[2:]] +
          [("all: genetic, fixed random set of its size", nets, N("genetic"), N("fixed_genetic_size")), ("all: annealing, fixed random set of its size", nets, N("annealing"), N("fixed_annealing_size"))] +
          [(f"mean of the sums: {c}, random", nets, N(c, "mean"), N("random", "mean")) for c in C[:3]] + [(f"log radii: {c}, random", nets, N(c, rs="log"), N("random", rs="log")) for c in C[:3]], g)
    print("\n| Centers | Boxes against random | Fitness | Iterations | Seconds choosing, mean (max) | Seconds covering |\n|---|---|---|---|---|---|")
    for c in ("random", *C):
        v = lambda k: np.array([np.mean(E[(n, "natural", c, "fewest", k)]) if E.get((n, "natural", c, "fewest", k)) else np.nan for n in nets])
        o = lambda k, d: "" if np.isnan(v(k)).all() else f"{np.nanmean(v(k)):.{d}f}"
        print(f"| {c} | {np.mean([g(n, N(c), 'boxes') / g(n, N('random'), 'boxes') for n in nets]):.3f} | {o('fitness', 3)} | {o('iterations', 0)} | {v('s_choose').mean():.1f} ({v('s_choose').max():.1f}) | {v('s_cover').mean():.1f} |")


if __name__ == "__main__":
    if "--held-out" in sys.argv: main("held-out-")
    else:
        main()
        if (HERE / "thesis.csv").exists() and "--no-thesis" not in sys.argv: thesis()
