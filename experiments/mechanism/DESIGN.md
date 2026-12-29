# Experiments 2 to 5: confirmation, mechanism, effort and growth

> Copy of the design kept in the private working repository of the author. Design: commit ecbe1d99, 28 December 2026, 20:13. First results: commit 42da155a, 20:33 (UTC-5). Nothing was removed from this copy.

Written on 28 December 2026, after experiment 1 and before running any of these. All four read the same run, `run.py`: for each network, radius and seed, 1000 coverings with random centers, plus 10 MEMB coverings. Seeds 101 to 110, none of them used before. Outcome, radii and unit of analysis are those of `../boxes/DESIGN.md`. All tests use the natural radii; the log radii are reported without tests.

## Experiment 2: confirmation in new networks

Experiment 1 found a lower error for the covering with the fewest boxes, and most of the difference came from four networks of the minimal model. Here no pair (u,v) and no m repeats.

- Minimal model, three steps: m = 5, 6, 7, 8, 9, 10 and 11.
- Flowers, four generations: (2,6), (2,7), (2,8), (3,6), (3,7), (4,5), (4,6) and (5,5).

Rule: fewest boxes among the first 200 coverings, against the median of the same 200. Exact two-sided Wilcoxon across networks at 0.05, in this order; a step is tested only if the previous one passed.

1. Minimal model: fewest is better than median.
2. Flowers: fewest is better than median.
3. All 15 networks: MEMB is worse than the fewest random covering.

If step 1 fails, the article does not claim that fewer boxes help. If only step 1 passes, the claim is limited to the minimal model.

## Experiment 3: number of boxes or their sizes

At q = 0 only the number of boxes counts, and at q of 2 or more the large boxes dominate. We separate the two inside the pool of 1000.

- *Same number, different sizes.* At each radius we keep the coverings with the most frequent number of boxes and take the one with the smallest and the one with the largest first box.
- *Same first box, different number.* At each radius we keep the coverings with the most frequent size of the largest box and take the one with the fewest and the one with the most boxes.
- *Explained variance.* We form 1000 estimates by joining the i-th covering of every radius, and regress the signed error at q = 0, 2 and 10 on the logarithm of the number of boxes at each radius, on the logarithm of the largest box, and on both. We report R squared per network. At q = 0 the number of boxes explains everything by definition.

Two tests with Holm's correction, over the 30 networks of experiments 1 and 2: large against small first box, and fewest against most boxes. The regression is descriptive.

## Experiment 4: number of coverings

Fewest boxes among the first 10, 50, 200 and 1000 coverings, on the same 30 networks. One test: 1000 against 10. The rest is descriptive.

## Experiment 5: growth

Error of fewest, median and mean of the sums as each network grows: (2,2) generations 5 to 7, (2,3) 4 to 6, (2,4) 3 to 5, (3,3) 4 and 5, and the minimal model with m = 2, 3 to 5 steps, and m = 3, 3 and 4 steps. Networks with fewer than three natural radii are left out. Descriptive: six families are too few to test.
