## Experiment 6: one radius less

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p | p, Holm |
|---|---|---|---|---|---|---|---|
| without the smallest: fewest, median | 14 | 0.519 | 0.551 | -0.032 | 8 | 0.35754 | 0.35754 |
| without the largest: fewest, median | 14 | 0.721 | 0.877 | -0.156 | 13 | 0.00037 | 0.00073 |

Descriptive:

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in |
|---|---|---|---|---|---|
| all radii: fewest, median | 14 | 0.579 | 0.709 | -0.130 | 12 |
| minimal, all radii: fewest, median | 4 | 0.178 | 0.439 | -0.260 | 4 |
| minimal, without the smallest: fewest, median | 4 | 0.227 | 0.205 | +0.022 | 1 |
| minimal, without the largest: fewest, median | 4 | 0.281 | 0.641 | -0.360 | 4 |
| flower, all radii: fewest, median | 10 | 0.740 | 0.817 | -0.077 | 8 |
| flower, without the smallest: fewest, median | 10 | 0.636 | 0.689 | -0.053 | 7 |
| flower, without the largest: fewest, median | 10 | 0.897 | 0.971 | -0.074 | 9 |

| Network | Rule | All | Without 1 | Without 2 | Without 3 | Without 4 | Without 5 |
|---|---|---|---|---|---|---|---|
| flower-2-2-6 | fewest | 0.499 | 0.521 | 0.493 | 0.498 | 0.490 |  |
| flower-2-2-6 | median | 0.454 | 0.436 | 0.465 | 0.457 | 0.462 |  |
| flower-2-3-5 | fewest | 0.518 | 0.515 | 0.524 | 0.529 | 0.587 |  |
| flower-2-3-5 | median | 0.599 | 0.548 | 0.621 | 0.592 | 0.718 |  |
| flower-2-4-4 | fewest | 0.724 | 0.686 | 0.737 | 0.728 | 0.777 |  |
| flower-2-4-4 | median | 0.823 | 0.721 | 0.840 | 0.811 | 0.938 |  |
| flower-2-4-5 | fewest | 0.517 | 0.461 | 0.535 | 0.517 | 0.514 | 0.679 |
| flower-2-4-5 | median | 0.669 | 0.559 | 0.690 | 0.669 | 0.663 | 0.786 |
| flower-2-5-4 | fewest | 0.923 | 0.839 | 0.960 | 0.891 | 1.235 |  |
| flower-2-5-4 | median | 1.013 | 0.835 | 1.056 | 0.971 | 1.312 |  |
| flower-3-3-5 | fewest | 0.217 | 0.254 | 0.212 | 0.224 | 0.172 |  |
| flower-3-3-5 | median | 0.198 | 0.212 | 0.196 | 0.200 | 0.183 |  |
| minimal-2-4 | fewest | 0.150 | 0.257 | 0.136 | 0.161 | 0.106 |  |
| minimal-2-4 | median | 0.272 | 0.231 | 0.283 | 0.261 | 0.373 |  |
| minimal-2-5 | fewest | 0.122 | 0.188 | 0.110 | 0.122 | 0.127 | 0.092 |
| minimal-2-5 | median | 0.241 | 0.164 | 0.275 | 0.241 | 0.239 | 0.312 |
| minimal-3-4 | fewest | 0.173 | 0.205 | 0.198 | 0.164 | 0.366 |  |
| minimal-3-4 | median | 0.467 | 0.219 | 0.530 | 0.453 | 0.683 |  |
| minimal-4-4 | fewest | 0.268 | 0.259 | 0.300 | 0.247 | 0.561 |  |
| minimal-4-4 | median | 0.774 | 0.205 | 0.903 | 0.748 | 1.196 |  |
| flower-2-6-4 | fewest | 1.143 | 0.880 | 1.215 | 1.109 | 1.467 |  |
| flower-2-6-4 | median | 1.267 | 1.012 | 1.336 | 1.247 | 1.520 |  |
| flower-2-7-4 | fewest | 1.186 | 0.906 | 1.246 | 1.186 | 1.142 | 1.454 |
| flower-2-7-4 | median | 1.309 | 1.077 | 1.363 | 1.309 | 1.262 | 1.556 |
| flower-2-8-4 | fewest | 1.332 | 0.972 | 1.391 | 1.332 | 1.252 | 1.726 |
| flower-2-8-4 | median | 1.451 | 1.154 | 1.506 | 1.451 | 1.391 | 1.775 |
| flower-3-7-4 | fewest | 0.341 | 0.327 | 0.347 | 0.348 | 0.380 |  |
| flower-3-7-4 | median | 0.389 | 0.339 | 0.406 | 0.389 | 0.461 |  |

## Experiment 7: choosing by sizes

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p | p, Holm |
|---|---|---|---|---|---|---|---|
| smallest Z(2), fewest | 30 | 0.789 | 0.494 | +0.295 | 0 | 0.00000 | 0.00000 |
| largest Z(2), fewest | 30 | 0.511 | 0.494 | +0.017 | 11 | 0.10484 | 0.10484 |
| central, fewest | 30 | 0.782 | 0.494 | +0.288 | 4 | 0.00000 | 0.00000 |

Descriptive:

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in |
|---|---|---|---|---|---|
| minimal: smallest Z(2), fewest | 11 | 1.086 | 0.460 | +0.627 | 0 |
| minimal: largest Z(2), fewest | 11 | 0.503 | 0.460 | +0.043 | 3 |
| minimal: central, fewest | 11 | 1.165 | 0.460 | +0.705 | 0 |
| flower: smallest Z(2), fewest | 19 | 0.617 | 0.514 | +0.103 | 0 |
| flower: largest Z(2), fewest | 19 | 0.516 | 0.514 | +0.002 | 8 |
| flower: central, fewest | 19 | 0.561 | 0.514 | +0.047 | 4 |
| minimal: same number, smallest Z(2), largest | 11 | 0.991 | 1.270 | -0.279 | 10 |
| flower: same number, smallest Z(2), largest | 19 | 0.600 | 0.535 | +0.065 | 0 |
| all: fewest, median | 30 | 0.494 | 0.798 | -0.304 | 26 |

| Rule | Family | Boxes | Signed error, q=0 | q=2 | q=10 | Largest error | SD across seeds |
|---|---|---|---|---|---|---|---|
| fewest | minimal | 0.866 | -0.034 | 0.286 | 0.162 | 0.460 | 0.280 |
| fewest | flower | 0.867 | -0.402 | -0.457 | -0.120 | 0.514 | 0.033 |
| median | minimal | 1.005 | -0.102 | 0.966 | 1.067 | 1.205 | 0.146 |
| median | flower | 0.998 | -0.497 | -0.498 | -0.136 | 0.563 | 0.022 |
| z2_small | minimal | 1.026 | -0.109 | 0.766 | 0.996 | 1.086 | 0.030 |
| z2_small | flower | 1.057 | -0.532 | -0.584 | -0.161 | 0.617 | 0.017 |
| z2_large | minimal | 0.940 | -0.114 | 0.454 | 0.220 | 0.503 | 0.303 |
| z2_large | flower | 0.935 | -0.457 | -0.413 | -0.158 | 0.516 | 0.025 |
| central | minimal | 1.001 | -0.099 | 0.938 | 1.043 | 1.165 | 0.017 |
| central | flower | 0.995 | -0.495 | -0.492 | -0.124 | 0.561 | 0.004 |

## Experiment 8: thesis heuristics

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in | p | p, Holm |
|---|---|---|---|---|---|---|---|
| genetic, random | 15 | 0.385 | 0.376 | +0.009 | 4 | 0.13538 | 0.27075 |
| annealing, random | 15 | 0.380 | 0.376 | +0.004 | 6 | 0.20776 | 0.27075 |

Descriptive:

| Comparison (A against B) | Networks | Error A | Error B | Mean difference | A better in |
|---|---|---|---|---|---|
| minimal: genetic, random | 4 | 0.151 | 0.165 | -0.013 | 2 |
| minimal: annealing, random | 4 | 0.166 | 0.165 | +0.001 | 1 |
| minimal: annealing_cooled, random | 4 | 0.191 | 0.165 | +0.027 | 1 |
| minimal: fixed_genetic_size, random | 4 | 0.161 | 0.165 | -0.004 | 2 |
| minimal: fixed_annealing_size, random | 4 | 0.178 | 0.165 | +0.013 | 2 |
| flower: genetic, random | 11 | 0.471 | 0.453 | +0.017 | 2 |
| flower: annealing, random | 11 | 0.459 | 0.453 | +0.005 | 5 |
| flower: annealing_cooled, random | 11 | 0.446 | 0.453 | -0.007 | 8 |
| flower: fixed_genetic_size, random | 11 | 0.444 | 0.453 | -0.009 | 7 |
| flower: fixed_annealing_size, random | 11 | 0.455 | 0.453 | +0.002 | 6 |
| all: annealing_cooled, random | 15 | 0.378 | 0.376 | +0.002 | 9 |
| all: fixed_genetic_size, random | 15 | 0.369 | 0.376 | -0.007 | 9 |
| all: fixed_annealing_size, random | 15 | 0.381 | 0.376 | +0.005 | 8 |
| all: genetic, fixed random set of its size | 15 | 0.385 | 0.369 | +0.017 | 4 |
| all: annealing, fixed random set of its size | 15 | 0.380 | 0.381 | -0.000 | 5 |
| mean of the sums: genetic, random | 15 | 0.444 | 0.449 | -0.005 | 4 |
| mean of the sums: annealing, random | 15 | 0.430 | 0.449 | -0.019 | 8 |
| mean of the sums: annealing_cooled, random | 15 | 0.420 | 0.449 | -0.028 | 10 |
| log radii: genetic, random | 15 | 0.442 | 0.422 | +0.020 | 0 |
| log radii: annealing, random | 15 | 0.451 | 0.422 | +0.029 | 0 |
| log radii: annealing_cooled, random | 15 | 0.475 | 0.422 | +0.053 | 0 |

| Centers | Boxes against random | Fitness | Iterations | Seconds choosing, mean (max) | Seconds covering |
|---|---|---|---|---|---|
| random | 1.000 |  |  | 0.0 (0.0) | 1.3 |
| genetic | 0.986 | 0.583 | 80 | 68.9 (230.9) | 1.2 |
| annealing | 0.966 | 0.581 | 1000 | 0.0 (0.1) | 1.2 |
| annealing_cooled | 0.936 | 0.600 | 20000 | 0.4 (0.7) | 1.1 |
| fixed_genetic_size | 1.004 |  |  | 0.0 (0.0) | 1.2 |
| fixed_annealing_size | 1.006 |  |  | 0.0 (0.0) | 1.2 |
