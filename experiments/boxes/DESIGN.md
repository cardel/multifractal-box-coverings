# Experiment 1: number of boxes and error of D(q)

> Copy of the design kept in the private working repository of the author. Design: commit ca4b1294, 28 December 2026, 19:08. First results: commit 23d83cdb, 19:33 (UTC-5). Removed from this copy: a remark on who adopted the question. Nothing else was changed.

Written on 28 December 2026, before the first full run. The question: does a covering with fewer boxes give a more accurate D(q)?

**Networks.** (u,v)-flowers and the minimal model with e = 0, between 600 and 6600 nodes. D(q) is known (Furuya and Yakubo 2011).

**Part A, same pool.** For each radius we draw 200 coverings with random centers. From that pool we take the covering with the fewest boxes, the median, the one with the most, and one at random. Among the coverings tied at the fewest boxes we also take the lexicographically smallest (Rosenberg 2017) and the largest. The mean of the partition sums over the pool is the method of Wang et al. (2012). All of them come from the same draws, so only the choice differs.

**Part B, ladder.** The number of boxes is moved with MCWR (Liao et al. 2019), p = 0, 0.25, 0.5, 0.75 and 1, with centers in increasing order of degree, and with a genetic algorithm and annealing that minimize the number of boxes. Each strategy builds 200 coverings per radius. MCWR and the low-degree order report the covering with the fewest boxes and the mean of the partition sums.

**Radii.** Two sets, reported separately. *Natural*: u^k below half the diameter for flowers; for the minimal model, r = (3^k - 1)/2, whose box size is 3^k. *Log*: up to twelve radii evenly spaced in ln r from 1 to half the diameter.

**Outcome.** Largest absolute error of D(q) for integer q from 0 to 10. Secondary: mean absolute error, and signed error at q = 0, 2 and 10.

**Analysis.** Ten seeds, averaged within each network. The network is the unit: Wilcoxon signed-rank test across networks, two-sided. The main comparison is fewest against median on the natural radii. The others are secondary and carry Holm's correction.

**What would answer the question.** Yes, if fewest has a lower error than median. No, if it has a higher error or if the difference changes sign between networks.
