# Experiment 10: what the smallest radius does

> Copy of the design kept in the private working repository of the author. Design: commit 82e3e58a, 28 December 2026, 22:09. First results: commit 41a0cea3, 22:26 (UTC-5). Two later commits, b12be823 (22:12) and e9b7b486 (22:15), changed the ideal covering of the flowers, which is descriptive: they fixed the centers when k equals the number of steps and left two flowers without that covering. The tests did not change. Nothing was removed from this copy.

Written on 28 December 2026, after experiments 1 to 9 and before running this one. Experiment 6 removed the smallest radius and the advantage of the fewest boxes disappeared, but removing a radius also shortens the range. Here the range stays and only the covering of one radius changes.

Outcome, unit of analysis and test are those of `../boxes/DESIGN.md`. Networks: the 30 of experiments 1 and 2. Seeds 301 to 310, not used before. 200 coverings with random centers per radius, natural radii.

## Exchange

From one pool we build four sets of coverings:

- *median* at every radius;
- *fewest* at every radius;
- *fewest at the smallest*: fewest at the smallest radius and median at the others;
- *fewest at the others*: median at the smallest radius and fewest at the others.

Two tests with Holm's correction, over the 30 networks: fewest at the smallest against median, and fewest at the others against median. If the first passes, changing the smallest radius alone is enough to lower the error; how much of the whole gain it carries is read from the difference between fewest and *fewest at the smallest*, descriptive. A second test that does not pass does not show that the other radii have no effect. By family, descriptive.

## Ideal covering

The minimal model with e = 0 grows by adding m nodes to each end of every edge. At the radius (3^k - 1)/2 the nodes that existed k steps before are centers of disjoint balls that cover the network. That covering follows the construction and we call it ideal. The program checks that every node has one nearest center, within the radius.

For the flowers we follow the covering scheme II of Furuya and Yakubo (2011), the one they use to derive the exact D(q): at the size u^k the centers are the nodes that existed k steps before. Each other node goes to its nearest center, and ties go to the older one. When k equals the number of steps, the centers are the two initial nodes. In flower-2-7-4 and flower-2-8-4 the largest radius goes beyond the number of steps, so they have no ideal covering. These boxes follow the construction and not a fixed radius, so they are a reference and not a competing algorithm.

For the other 28 networks, descriptive:

- error of D(q) of the ideal covering at every radius, which is the part of the error that comes from the finite size;
- error of the median set with the ideal covering at the smallest radius only;
- number of boxes over that of the ideal, and ln Z(2) and ln Z(10) minus those of the ideal, for fewest, median and MEMB (one covering), at each radius of the minimal model.

The error of the ideal covering is the room that a better algorithm has: it can approach that value, and what remains is due to the finite size and the fit.
