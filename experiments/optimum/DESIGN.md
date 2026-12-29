# Experiment 14: do solver coverings with very few boxes improve D(q)?

> Copy of the design kept in the private working repository of the author. Design: commit fdc5008b, 29 December 2026, 11:05. First results: commit d8bd8066, 14:34 (UTC-5). Removed from this copy: a remark on the approval of the run and a reference to an internal note, replaced by a description. Nothing else was changed.

Written on 29 December 2026, after experiment 13 and before this run. Third version, after two reviews by Kiro.

**Question.** Metaheuristics search for the fewest boxes. Do coverings that an integer program finds, at or near the minimum number of boxes, give a D(q) error different from that of the best random covering? The test compares two ways of choosing centers. It does not isolate the number of boxes, and it does not describe all minimum coverings.

**Networks.** Eleven flowers with three generations and at least three natural radii, in no earlier experiment: (2,6), (2,8), (2,12), (2,14), (2,15), (3,7), (3,13), (3,14), (4,12), (4,13) and (5,12); 440 to 4607 nodes. The five minimal models of experiment 13 (m = 4 to 8, three steps) run too, descriptive, because they are not new.

**Sets of centers.** Balls of radius r, natural radii.

- *Solver*, first stage: integer program with one binary variable per possible center, HiGHS, 600 s per radius. It gives a covering with k centers and a lower bound.
- *Solver*, second stage: the same constraints with exactly k centers, maximizing a sum of random weights, 60 s, ten draws. If a draw returns no covering, it takes the one of the first stage and we count it. The ten draws depend on one k per radius and are not a uniform sample of the coverings with k boxes.
- *Reference*: fewest boxes among 9900 random orders. *Median*: median of the same pool. *Genetic* and *annealing*: as in experiment 13. Ten seeds each.

**Assignment, the same for all.** Each node goes to its nearest chosen center, and ties are drawn at random. This rule replaces the order of arrival of experiment 13, so errors are not comparable between the two experiments. The program checks that centers are distinct, that every node is within r of its center, that no box is empty and that the sizes sum to n.

**Outcome.** Largest absolute error of D(q), integer q from 0 to 10. A draw is a complete network: draw j uses one vector of weights, or one seed, at all the radii. One error per draw, then the mean of the ten within each network.

**Test.** One: solver against reference, two-sided exact Wilcoxon over the 11 flowers, p < 0.05. All networks enter, proved or not. We report the 11 differences, their mean and their median, the gap to the bound at each radius, and where k is not below the reference. We call a covering minimum only where the solver proved it.

**Reading.**

- Lower error: these solver coverings are more accurate than the reference in these flowers.
- Higher error: they are less accurate.
- Not established: no evidence of a difference, which does not show equality.

None of the three says that the number of boxes is the cause, nor that every minimum covering behaves the same.

Descriptive: boxes and error of the four other sets against the solver, number of distinct draws and spread of their error, networks with every radius proved, minimal models, and signed error at q = 0, 2 and 10.
