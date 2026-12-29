# Experiments 6 to 9: radii, sizes, thesis heuristics and Liu's table

> Copy of the design kept in the private working repository of the author. Design: commit fe9ac208, 28 December 2026, 21:15. First results: commit decebc05, 21:57 (UTC-5). Removed from this copy: one paragraph on a descriptive measure of goodness of fit, which the article does not use. Nothing else was changed.

Written on 28 December 2026, after experiments 1 to 5 and before running any of these. Outcome, unit of analysis and test are those of `../boxes/DESIGN.md`: largest error of D(q) over integer q from 0 to 10, networks as units, seeds averaged, exact two-sided Wilcoxon. The networks are the 30 of experiments 1 and 2, so these results are not a confirmation in new networks, except in the last step of experiment 7. The seeds are new: 201 to 210.

`run.py` covers experiments 6 and 7: 1000 coverings with random centers per network, radius and seed. All rules choose among the first 200. Tests use the natural radii.

## Experiment 6: does one radius decide the result?

The fits have three to five natural radii, so one of them can carry the slope. In the networks with four or more natural radii (14) we fit again without each radius, one at a time.

Removing a radius also shortens the range and changes the weight of the others, so the test speaks of these two removals and nothing else. Two tests with Holm's correction, the fewest boxes against the median: without the smallest radius, and without the largest. The advantage is said to survive the removal only if both pass with the same sign as in the full fit. The full fit in these 14 networks and the removal of the middle radii are descriptive.

## Experiment 7: choosing by sizes instead of by number

Experiment 3 found that the largest box explains D(q) at high q better than the number of boxes. Here the sizes choose the covering. Z(2) is the sum of the squared box masses.

- *Smallest Z(2)*: the most even sizes.
- *Largest Z(2)*: the most uneven sizes.
- *Central*: the covering whose ln Z(q), q = 0 to 10, is closest to the mean ln Z(q) of the 200, with each q divided by its standard deviation in the pool.

None of the three uses the exact D(q). Three tests with Holm's correction, each rule against the fewest boxes, over the 30 networks. By family, descriptive.

Z(2) and the number of boxes go together, so the tests compare whole rules and do not isolate the sizes. To isolate them we also take, among the coverings with the most frequent number of boxes, the one with the smallest and the one with the largest Z(2). Descriptive.

*Held-out networks.* If a rule beats the fewest boxes after the correction, the one with the largest mean advantage is tested once more, with the same rule and a new exact test at 0.05, in eight networks that no experiment has used: minimal model with m = 12 and 13 (three steps) and m = 5 (four steps), and flowers (2,9), (2,10), (3,8), (4,7) and (5,6) of four generations. Without that second result the article does not recommend the rule. If none beats the fewest boxes, these networks stay unused.

## Experiment 8: heuristics of the 2018 thesis

`thesis.py`, on the 15 networks of experiment 1, with the natural and the log radii. The genetic algorithm and the annealing use the parameters of Appendix B, in the `lamFria` version, which follows the text of the thesis. Each run gives one set of centers for all radii. The set goes first in each of the 200 orders, shuffled, and the other nodes follow at random. The baseline is 200 random orders built with the same random draws. Fixing any set also reduces the variety of the 200 orders, so two controls fix a random set of the size that the genetic algorithm and the annealing return. A third search cools from 0.01 to 0.000001 in 20 000 steps, because at the initial temperature of the thesis almost every move is accepted.

Two tests with Holm's correction, both with the fewest boxes among 200: genetic against random centers, and thesis annealing against random centers. These tests compare whole strategies; the controls tell whether an effect comes from which centers are chosen or from fixing them. The controls, the cooled annealing, the mean of the sums and the log radii are descriptive. We report processor seconds spent choosing centers and covering, measured per process, with the number of processes that shared the machine.

## Experiment 9: Table 1 of Liu et al. with 1000 coverings

`../authors/liu2015.py 1000`. Same networks, radii and three seeds as the first run, which used 200. The seeds repeat, so the first 200 coverings of the first radius coincide with the earlier run and the rest do not. Descriptive. If BCC stays far from the published value, the article says that we could not reproduce it and gives both numbers.

## Review before running

Kiro reviewed this design and the code before the run. We took from it the count of radii after a removal, the common random draws, the fixed random sets, the same-number comparison of experiment 7 and the held-out networks. We did not take a random set drawn again for each order as a control, because it is the same as a random order.
