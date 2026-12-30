# Experiment 16: do the results depend on the radii and on the box size?

> Copy of the design kept in the private working repository of the author. Design: commit d3b23b0a, 29 December 2026, 23:06. First results: commit 529ec497, 30 December 2026, 05:53 (UTC-5). The tables of `second.py` were added later and were not planned. Nothing was removed from this copy.

Written on 29 December 2026, after the results of experiments 1 to 15 and three reviews of the manuscript, and before this run. It is a sensitivity analysis and confirms nothing on new data.

**Known before writing.** The reviews and our check had already shown the following:

- four flowers of set C and four of set D use radii beyond the construction, r = 2^k with k > n;
- without those four flowers of set C, particle swarm, the genetic algorithm and annealing keep the larger error;
- in set D, with k up to n, the integer program and the random pool have errors of 1.325 and 1.392 in the flowers (p = 0.97);
- in the minimal models of set D without the last radius, the two errors are 0.318 and 0.320.

**Question.** Do the comparisons of the earlier experiments keep their sign and their p-value with other radii and another box size?

**Runs.**

- Set C: experiment 13 again with the same random numbers, because it did not store the partition sums. If an error differs from the stored one, the program stops.
- Sets A and B: pools of 200 balls, seeds 1 to 10, new random numbers. We keep the same coverings as in experiment 17.
- Set D: no run. The stored centers are fitted again.

**Variants of the fit.**

1. The radii of the article.
2. Radii of the construction, k up to n.
3. The same without the last scale, k < n. The networks with three generations keep two radii, so the slope comes from two points.
4. Box size 2r + 1 in the flowers, in variants 1 and 2.
5. Logarithmic radii with box size r and with 2r + 1.

**Outcome and tests.** As in the original experiments: largest absolute error of D(q), exact Wilcoxon over networks, Holm over the five metaheuristics of set C within each variant. For sets A and B, fewest against median, without correction. The p-values describe the sensitivity of a known result.

**Reading.** The article gives as robust only a comparison with the same sign and p below 0.05 in variants 1 to 3. For any other it says which variant changes it.
