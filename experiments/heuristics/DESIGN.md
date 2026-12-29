# Experiment 13: do metaheuristic coverings improve D(q)?

> Copy of the design kept in the private working repository of the author. Design: commit df1e208e, 29 December 2026, 07:16. First results: commit 4fa97e83, 11:00 (UTC-5). Removed from this copy: two sentences on the plan of the articles. Nothing else was changed.

Written on 29 December 2026, before the run.

**Question.** Metaheuristics for box covering are scored by the number of boxes. Do their coverings also give a more accurate D(q) than random orders with the same number of coverings?

**Networks.** Seventeen with known D(q), 639 to 4914 nodes. No metaheuristic has run on any of them.

- Not used in any experiment: twelve flowers with three generations, (2,7), (2,9), (2,11), (2,13), (3,8), (3,9), (3,10), (3,11), (3,12), (4,9), (4,10) and (4,11), and the minimal model with m = 4 and three steps.
- Used before with other coverings: the minimal model with m = 5, 6, 7 and 8 and three steps. No unused minimal model with three natural radii or more fits in memory.

The flowers were chosen because they have at least three natural radii.

**Coverings.** Two kinds of box, never compared with each other in the tests.

| Kind | Random reference | Metaheuristics |
|---|---|---|
| Colouring: every pair in a box at distance below l = 2r + 1 | greedy colouring, random orders | differential evolution (Kuang et al. 2014), particle swarm (Kuang et al. 2015), max-min ant colony (Li et al. 2017) |
| Ball of radius r around a center | random centers | genetic algorithm and annealing on the order of the centers, both minimizing the number of boxes (`../boxes/boxes.py`) |

Each method builds about 9900 coverings per radius (differential evolution 9880). Parameters are those published: NP = 40, F = 0.9, CR = 0.85; 99 particles, c1 = c2 = 1.494, random inertia; 30 ants, alpha = beta = 1, P = 0.5, rho = 0.1, box size as heuristic. Nothing is tuned here.

Choices where the ant colony paper leaves room: the best ant of each iteration deposits, as its text says (its Table 1 updates only after an improvement); evaporation acts on every pair; the order of the nodes is random and fixed in a run; there are 330 iterations and not 30, to equal the number of coverings.

**Radii.** Natural, as in experiment 1, with the same radii and the same scale for both kinds of box. Second set: up to eight radii evenly spaced in ln r from 1 to half the diameter, fitted against ln(2r + 1).

**Outcome.** Largest absolute error of D(q), integer q from 0 to 10, one line per q. Five seeds, averaged within each network.

**Tests.** Each of the five metaheuristics against the fewest boxes of its random reference, on the natural radii. Two-sided exact Wilcoxon over the 17 networks, Holm over the five.

**Reading.**

- A metaheuristic improves D(q) if its error is lower with Holm p < 0.05.
- It harms if the error is higher with Holm p < 0.05.
- Otherwise the difference is not established, which does not show that they are equal.

Descriptive, without tests: number of boxes against the reference, comparison with the median covering, results by family, the second set of radii, signed error at q = 0, 2 and 10, and time.
