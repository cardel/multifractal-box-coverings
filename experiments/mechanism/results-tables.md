## Experiment 2

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p |
|---|---|---|---|---|---|---|
| 1. minimal: fewest, median | 7 | 0.643 | 1.644 | -1.002 | 7 | 0.01562 |
| 2. flowers: fewest, median | 8 | 0.608 | 0.663 | -0.055 | 6 | 0.03906 |
| 3. all: MEMB, fewest | 15 | 0.656 | 0.624 | +0.032 | 5 | 0.42120 |
| log radii, minimal: fewest_200, median_200 | 7 | 0.459 | 0.597 | -0.138 | 7 |  |
| log radii, flowers: fewest_200, median_200 | 8 | 0.664 | 0.730 | -0.065 | 6 |  |
| log radii, minimal: memb, fewest_200 | 7 | 1.010 | 0.459 | +0.551 | 0 |  |
| log radii, flowers: memb, fewest_200 | 8 | 0.694 | 0.664 | +0.030 | 3 |  |
| not planned, all: fewest, mean of the sums | 15 | 0.624 | 0.992 | -0.368 | 14 |  |

| Network | Nodes | Radii | Fewest | Median | Mean of the sums | MEMB | Boxes, fewest | Boxes, MEMB |
|---|---|---|---|---|---|---|---|---|
| minimal-5-3 | 1332 | 3 | 0.230 | 1.182 | 0.806 | 0.530 | 0.814 | 0.134 |
| minimal-6-3 | 2198 | 3 | 0.292 | 1.294 | 1.035 | 0.584 | 0.871 | 0.111 |
| minimal-7-3 | 3376 | 3 | 0.482 | 1.397 | 1.243 | 0.632 | 0.823 | 0.095 |
| minimal-8-3 | 4914 | 3 | 0.447 | 1.660 | 1.400 | 0.674 | 0.888 | 0.083 |
| minimal-9-3 | 6860 | 3 | 1.009 | 1.840 | 1.578 | 0.713 | 0.888 | 0.074 |
| minimal-10-3 | 9262 | 3 | 0.860 | 2.048 | 1.709 | 0.748 | 0.919 | 0.066 |
| minimal-11-3 | 12168 | 3 | 1.180 | 2.089 | 1.832 | 0.781 | 0.913 | 0.060 |
| flower-2-6-4 | 3512 | 4 | 1.144 | 1.272 | 1.271 | 1.155 | 0.897 | 0.686 |
| flower-2-7-4 | 5742 | 5 | 1.179 | 1.309 | 1.316 | 1.139 | 0.867 | 0.557 |
| flower-2-8-4 | 8890 | 5 | 1.333 | 1.450 | 1.451 | 1.139 | 0.895 | 0.527 |
| flower-3-6-4 | 5742 | 3 | 0.327 | 0.361 | 0.354 | 0.442 | 0.885 | 0.768 |
| flower-3-7-4 | 8890 | 4 | 0.349 | 0.375 | 0.367 | 0.443 | 0.838 | 0.702 |
| flower-4-5-4 | 5742 | 3 | 0.216 | 0.211 | 0.202 | 0.332 | 0.896 | 0.827 |
| flower-4-6-4 | 8890 | 3 | 0.190 | 0.207 | 0.198 | 0.304 | 0.875 | 0.743 |
| flower-5-5-4 | 8890 | 3 | 0.124 | 0.117 | 0.124 | 0.217 | 0.901 | 0.929 |

## Experiment 3

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p |
|---|---|---|---|---|---|---|
| same number: large first box, small | 30 | 0.774 | 0.741 | +0.033 | 15 | 0.56703 |
| same first box: fewest, most | 30 | 0.778 | 0.886 | -0.108 | 25 | 0.00000 |

Holm: same first box: fewest, most, 0.00000; same number: large first box, small, 0.56703

By family, no test:

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p |
|---|---|---|---|---|---|---|
| minimal, same number: large first box, small | 11 | 1.147 | 0.992 | +0.155 | 2 |  |
| flower, same number: large first box, small | 19 | 0.558 | 0.595 | -0.037 | 13 |  |
| minimal, same first box: fewest, most | 11 | 1.243 | 1.413 | -0.170 | 11 |  |
| flower, same first box: fewest, most | 19 | 0.509 | 0.581 | -0.072 | 14 |  |

Signed error at q = 0, 2, 10, and boxes:

| Rule | Family | q=0 | q=2 | q=10 | Boxes |
|---|---|---|---|---|---|
| fewest_200 | minimal | -0.033 | 0.269 | 0.137 | 0.867 |
| fewest_200 | flower | -0.403 | -0.458 | -0.125 | 0.868 |
| median_200 | minimal | -0.102 | 0.967 | 1.060 | 1.005 |
| median_200 | flower | -0.497 | -0.494 | -0.125 | 0.998 |
| mean_200 | minimal | -0.099 | 0.914 | 0.354 | 1.000 |
| mean_200 | flower | -0.500 | -0.489 | -0.131 | 1.000 |
| memb | minimal | -0.283 | -0.116 | 0.038 | 0.159 |
| memb | flower | -0.460 | -0.560 | -0.219 | 0.670 |
| same_k_small_first | minimal | -0.104 | 0.731 | 0.863 | 1.009 |
| same_k_small_first | flower | -0.493 | -0.569 | -0.167 | 0.996 |
| same_k_large_first | minimal | -0.104 | 1.027 | 0.860 | 1.009 |
| same_k_large_first | flower | -0.493 | -0.449 | -0.144 | 0.996 |
| same_first_fewest | minimal | -0.070 | 1.004 | 1.154 | 0.930 |
| same_first_fewest | flower | -0.403 | -0.446 | -0.081 | 0.869 |
| same_first_most | minimal | -0.119 | 1.135 | 1.216 | 1.060 |
| same_first_most | flower | -0.552 | -0.462 | -0.075 | 1.109 |

## Experiment 4

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p |
|---|---|---|---|---|---|---|
| fewest of 1000, of 10 | 30 | 0.417 | 0.649 | -0.231 | 24 | 0.00002 |

| Coverings | Boxes, minimal | Error, minimal | Boxes, flowers | Error, flowers |
|---|---|---|---|---|
| 10 | 0.945 | 0.850 | 0.921 | 0.532 |
| 50 | 0.906 | 0.620 | 0.889 | 0.522 |
| 200 | 0.867 | 0.461 | 0.868 | 0.518 |
| 1000 | 0.802 | 0.263 | 0.845 | 0.506 |

## Experiment 5

| Network | Nodes | Radii | Fewest | Median | Mean of the sums | MEMB |
|---|---|---|---|---|---|---|
| flower-2-2-5 | 684 | 3 | 0.562 | 0.519 | 0.537 | 0.615 |
| flower-2-2-6 | 2732 | 4 | 0.482 | 0.487 | 0.464 | 0.520 |
| flower-2-2-7 | 10924 | 5 | 0.418 | 0.418 | 0.412 | 0.451 |
| flower-2-3-4 | 470 | 3 | 0.682 | 0.764 | 0.750 | 1.038 |
| flower-2-3-5 | 2345 | 4 | 0.559 | 0.603 | 0.572 | 0.809 |
| flower-2-3-6 | 11720 | 5 | 0.404 | 0.472 | 0.461 | 0.653 |
| flower-2-4-3 | 174 | 3 | 0.982 | 1.000 | 0.992 | 1.131 |
| flower-2-4-4 | 1038 | 4 | 0.667 | 0.840 | 0.816 | 0.877 |
| flower-2-4-5 | 6222 | 5 | 0.534 | 0.668 | 0.666 | 0.699 |
| flower-3-3-4 | 1038 | 3 | 0.238 | 0.250 | 0.256 | 0.402 |
| flower-3-3-5 | 6222 | 4 | 0.206 | 0.201 | 0.197 | 0.302 |
| minimal-2-3 | 126 | 3 | 0.266 | 0.252 | 0.219 | 0.482 |
| minimal-2-4 | 626 | 4 | 0.161 | 0.231 | 0.163 | 0.311 |
| minimal-2-5 | 3126 | 5 | 0.115 | 0.233 | 0.168 | 0.250 |
| minimal-3-3 | 344 | 3 | 0.153 | 0.540 | 0.378 | 0.403 |
| minimal-3-4 | 2402 | 4 | 0.108 | 0.494 | 0.410 | 0.295 |
