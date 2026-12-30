# Experiment 15: does the population size of the genetic algorithm change the result?

> Copy of the design kept in the private working repository of the author. Design: commit 90b6f1d0, 29 December 2026, 22:23. First results: commit b022c314, 22:46 (UTC-5). Nothing was removed from this copy.

Written on 29 December 2026, before the run and after the results of experiment 13. Reading the manuscript, the author asked why the genetic algorithm has 20 individuals. No document gives a reason: the value was set in experiment 1 and never tuned.

**Question.** In experiment 13 the genetic algorithm used fewer boxes than the fewest of 9900 random orders and had a larger error of D(q). Does that hold with other population sizes?

**Runs.** The genetic algorithm of `../boxes/boxes.py` with 10, 20, 50 and 100 individuals and nothing else changed. Each run builds 9900 coverings per radius, so a larger population has fewer replacements. Same 17 networks and seeds 1 to 5 as experiment 13, natural radii. The size 20 runs again with new random numbers, as a check of repeatability.

**Reference.** The fewest boxes among 9900 random orders of centers, stored by experiment 13 (`ball_fewest` in `../heuristics/errors.csv` and `boxes.csv`).

**Outcome.** Largest absolute error of D(q), integer q from 0 to 10, averaged over seeds within each network.

**Tests.** Sizes 10, 50 and 100 against the reference. Two-sided exact Wilcoxon over the 17 networks, Holm over the three. Size 20 was tested in experiment 13 and is reported without a new test.

**Reading.**

- The result of experiment 13 does not depend on the size, in this range, if the three sizes have a larger error with Holm p < 0.05.
- If a size has a lower error with Holm p < 0.05, that size improves D(q), and the article has to say so.
- In any other case the article says for which sizes the harm was established and for which it was not.

**Limits.** The networks are those of experiment 13, so this measures sensitivity and does not confirm the result on new data. Only the size changes; mutation, crossover and selection stay fixed.
