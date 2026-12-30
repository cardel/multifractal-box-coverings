# Experiment 17: do the results hold in larger networks and below the last scale?

> Copy of the design kept in the private working repository of the author. Design: commit d3b23b0a, 29 December 2026, 23:06. First results: commit 529ec497, 30 December 2026, 05:53 (UTC-5). Nothing was removed from this copy.

Written on 29 December 2026, before the run. Three reviews of the manuscript (`../../reviews/agents/`) asked for it. The networks of experiment 13 have three generations, some of its radii exceed the construction, and at the last scale of the minimal model two boxes cover the whole network.

**Question.** With more generations, and with radii below the last scale, do the five metaheuristics still give no gain in D(q), and do three of them still give a larger error?

**Networks.** Fifteen, with four to six generations and at least three radii below the last scale:

- flowers (2,2,6), (2,3,5), (2,4,5), (2,5,4), (2,6,4), (2,7,4), (3,3,5), (3,4,4), (3,5,4), (3,6,4), (4,4,4) and (4,5,4), written (u, v, n);
- minimal models (2,5), (3,4) and (4,4), written (m, n).

All of them belong to set A or B, where random pools ran before. The genetic algorithm and annealing ran on set A with 200 coverings per radius. Particle swarm, differential evolution and the ant colony have not run on any of them. Five smaller networks, (2,2,5), (2,3,4), (2,4,4), (3,3,4) and minimal (2,4), show the change with size and enter no test.

**Runs.** The methods and settings of experiment 13, about 9900 coverings per radius, seeds 1 to 5, new random numbers. From each pool of balls we keep the first covering with the fewest boxes, the median, the lexicographically largest among those tied at the fewest, and the mean of the partition sums. The pool of colorings gives the fewest and the median. The ideal covering is computed as in experiment 10.

**Radii.** The construction gives a scale for each k from 1 to n. The main analysis uses k < n. A second one uses every k up to n whose radius is below half the diameter.

**Outcome.** Largest absolute error of D(q), integer q from 0 to 10, averaged over seeds within each network.

**Tests.** Two-sided exact Wilcoxon over the 15 networks, radii with k < n.

1. Each metaheuristic against the fewest boxes of the random pool of its own kind. Holm over the five.
2. The pool rule: fewest against median for balls and for colorings, and, for balls, fewest against the mean of the sums and against the lexicographically largest. Holm over the four.

**Reading.**

- A method is worse, or better, than random coverings if its Holm p is below 0.05, by the sign of the mean difference.
- If the harm of particle swarm, the genetic algorithm or annealing is not established here, the article limits that claim to the networks and radii of experiment 13.
- If a method is better, the article says so and its main claim changes.
- The article recommends the pool rule only for the comparisons with Holm p below 0.05.
- A difference that is not established is reported with its interval and is not called equality.

**Descriptive.** Errors at q = 0, 2 and 10, 95% intervals (Hodges and Lehmann), the second set of radii, box size 2r + 1 in the flowers, the error of the ideal covering, and the change of each difference with the number of generations.

**Limits.** The families are the same two, and only three networks are minimal models. The networks are not new for the random pools. The parameters of the metaheuristics stay fixed.
