# Second round of reviews: further tables

Written by `second.py`. Unplanned, after all the results were known.

## Outcome largest: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.833 | 0.843 | -0.010 | -0.000 (-0.030, +0.010) | 7 / 5 / 5 | 0.7334 | 1.0000 |
| pso | color_fewest | 0.928 | 0.843 | +0.085 | +0.079 (+0.037, +0.125) | 1 / 5 / 11 | 0.0010 | 0.0029 |
| aco | color_fewest | 0.859 | 0.843 | +0.016 | +0.020 (-0.041, +0.066) | 7 / 1 / 9 | 0.5619 | 1.0000 |
| ga | ball_fewest | 0.914 | 0.722 | +0.192 | +0.094 (+0.048, +0.313) | 1 / 0 / 16 | 0.0002 | 0.0006 |
| sa | ball_fewest | 0.787 | 0.722 | +0.065 | +0.035 (+0.016, +0.115) | 1 / 0 / 16 | 0.0000 | 0.0002 |

## Outcome largest, pool rule: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.722 | 1.167 | -0.445 | -0.303 (-0.748, -0.122) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.843 | 0.951 | -0.108 | -0.111 (-0.159, -0.053) | 11 / 0 / 6 | 0.0067 |  |

## Outcome mean: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.557 | 0.566 | -0.009 | -0.000 (-0.028, +0.012) | 7 / 5 / 5 | 0.5186 | 1.0000 |
| pso | color_fewest | 0.638 | 0.566 | +0.072 | +0.067 (+0.020, +0.108) | 2 / 5 / 10 | 0.0024 | 0.0098 |
| aco | color_fewest | 0.553 | 0.566 | -0.013 | +0.001 (-0.062, +0.063) | 7 / 1 / 9 | 0.8999 | 1.0000 |
| ga | ball_fewest | 0.556 | 0.462 | +0.094 | +0.067 (+0.034, +0.157) | 1 / 0 / 16 | 0.0004 | 0.0019 |
| sa | ball_fewest | 0.474 | 0.462 | +0.012 | +0.014 (-0.002, +0.026) | 3 / 0 / 14 | 0.0505 | 0.1516 |

## Outcome mean, pool rule: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.462 | 0.817 | -0.355 | -0.235 (-0.593, -0.089) | 16 / 0 / 1 | 0.0000 |  |
| color_fewest | color_median | 0.566 | 0.665 | -0.098 | -0.085 (-0.152, -0.049) | 14 / 0 / 3 | 0.0008 |  |

## Outcome q=0: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.707 | 0.717 | -0.010 | +0.000 (-0.030, +0.008) | 5 / 5 / 7 | 0.9097 | 0.9097 |
| pso | color_fewest | 0.833 | 0.717 | +0.116 | +0.112 (+0.055, +0.180) | 0 / 5 / 12 | 0.0005 | 0.0020 |
| aco | color_fewest | 0.749 | 0.717 | +0.032 | +0.032 (-0.003, +0.076) | 4 / 1 / 12 | 0.0739 | 0.1478 |
| ga | ball_fewest | 0.839 | 0.667 | +0.173 | +0.146 (+0.071, +0.274) | 1 / 0 / 16 | 0.0000 | 0.0002 |
| sa | ball_fewest | 0.720 | 0.667 | +0.054 | +0.046 (+0.017, +0.077) | 1 / 0 / 16 | 0.0017 | 0.0050 |

## Outcome q=0, pool rule: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.667 | 0.803 | -0.137 | -0.124 (-0.208, -0.053) | 14 / 0 / 3 | 0.0005 |  |
| color_fewest | color_median | 0.717 | 0.841 | -0.124 | -0.128 (-0.186, -0.064) | 11 / 0 / 6 | 0.0067 |  |

## Outcome q=2: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.677 | 0.686 | -0.009 | +0.000 (-0.028, +0.008) | 6 / 5 / 6 | 0.7910 | 1.0000 |
| pso | color_fewest | 0.768 | 0.686 | +0.082 | +0.081 (+0.028, +0.124) | 2 / 5 / 10 | 0.0024 | 0.0098 |
| aco | color_fewest | 0.650 | 0.686 | -0.036 | -0.007 (-0.092, +0.051) | 7 / 1 / 9 | 0.8209 | 1.0000 |
| ga | ball_fewest | 0.657 | 0.586 | +0.071 | +0.072 (+0.033, +0.109) | 1 / 0 / 16 | 0.0007 | 0.0033 |
| sa | ball_fewest | 0.604 | 0.586 | +0.018 | +0.020 (+0.001, +0.037) | 4 / 0 / 13 | 0.0395 | 0.1186 |

## Outcome q=2, pool rule: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.586 | 0.941 | -0.355 | -0.257 (-0.622, -0.105) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.686 | 0.795 | -0.110 | -0.103 (-0.164, -0.055) | 11 / 0 / 6 | 0.0067 |  |

## Outcome q=10: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.392 | 0.400 | -0.008 | -0.001 (-0.026, +0.010) | 7 / 5 / 5 | 0.4697 | 1.0000 |
| pso | color_fewest | 0.447 | 0.400 | +0.047 | +0.034 (+0.000, +0.084) | 3 / 5 / 9 | 0.0425 | 0.1699 |
| aco | color_fewest | 0.398 | 0.400 | -0.003 | +0.012 (-0.055, +0.078) | 8 / 1 / 8 | 0.5619 | 1.0000 |
| ga | ball_fewest | 0.384 | 0.310 | +0.074 | +0.044 (+0.014, +0.139) | 2 / 0 / 15 | 0.0026 | 0.0129 |
| sa | ball_fewest | 0.308 | 0.310 | -0.002 | -0.001 (-0.017, +0.014) | 10 / 0 / 7 | 0.7467 | 1.0000 |

## Outcome q=10, pool rule: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.310 | 0.702 | -0.392 | -0.206 (-0.683, -0.060) | 15 / 0 / 2 | 0.0005 |  |
| color_fewest | color_median | 0.400 | 0.486 | -0.086 | -0.071 (-0.134, -0.033) | 16 / 0 / 1 | 0.0002 |  |

## Relative to the exact D(0), largest: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.300 | 0.303 | -0.003 | -0.000 (-0.011, +0.004) | 7 / 5 / 5 | 0.7334 | 0.8664 |
| pso | color_fewest | 0.339 | 0.303 | +0.036 | +0.033 (+0.014, +0.058) | 1 / 5 / 11 | 0.0010 | 0.0029 |
| aco | color_fewest | 0.313 | 0.303 | +0.010 | +0.008 (-0.012, +0.032) | 7 / 1 / 9 | 0.4332 | 0.8664 |
| ga | ball_fewest | 0.332 | 0.249 | +0.083 | +0.039 (+0.019, +0.137) | 1 / 0 / 16 | 0.0001 | 0.0004 |
| sa | ball_fewest | 0.277 | 0.249 | +0.028 | +0.014 (+0.006, +0.057) | 1 / 0 / 16 | 0.0001 | 0.0004 |

## Without the flowers with u = 2, largest: set C, article, 13 networks

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.530 | 0.531 | -0.001 | +0.000 (-0.005, +0.010) | 5 / 5 / 3 | 1.0000 | 1.0000 |
| pso | color_fewest | 0.624 | 0.531 | +0.093 | +0.090 (+0.028, +0.149) | 0 / 5 / 8 | 0.0078 | 0.0234 |
| aco | color_fewest | 0.578 | 0.531 | +0.046 | +0.048 (-0.002, +0.100) | 3 / 1 / 9 | 0.0771 | 0.1543 |
| ga | ball_fewest | 0.617 | 0.377 | +0.240 | +0.272 (+0.054, +0.341) | 0 / 0 / 13 | 0.0002 | 0.0012 |
| sa | ball_fewest | 0.457 | 0.377 | +0.080 | +0.046 (+0.017, +0.147) | 1 / 0 / 12 | 0.0007 | 0.0029 |

## Searches against the median of the pool, largest: set C, article

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_median | 0.833 | 0.951 | -0.118 | -0.116 (-0.176, -0.044) | 11 / 0 / 6 | 0.0067 |  |
| pso | color_median | 0.928 | 0.951 | -0.024 | -0.014 (-0.069, +0.023) | 8 / 0 / 9 | 0.4874 |  |
| aco | color_median | 0.859 | 0.951 | -0.093 | -0.081 (-0.150, -0.023) | 12 / 0 / 5 | 0.0056 |  |
| ga | ball_median | 0.914 | 1.167 | -0.252 | -0.181 (-0.459, -0.074) | 17 / 0 / 0 | 0.0000 |  |
| sa | ball_median | 0.787 | 1.167 | -0.380 | -0.279 (-0.628, -0.103) | 17 / 0 / 0 | 0.0000 |  |

## Outcome largest: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.886 | 0.899 | -0.013 | -0.002 (-0.025, +0.005) | 8 / 5 / 4 | 0.2036 | 0.4072 |
| pso | color_fewest | 0.970 | 0.899 | +0.071 | +0.074 (+0.020, +0.120) | 2 / 5 / 10 | 0.0049 | 0.0195 |
| aco | color_fewest | 0.914 | 0.899 | +0.015 | +0.014 (-0.042, +0.064) | 6 / 1 / 10 | 0.4954 | 0.4954 |
| ga | ball_fewest | 0.996 | 0.829 | +0.167 | +0.088 (+0.019, +0.304) | 3 / 0 / 14 | 0.0174 | 0.0523 |
| sa | ball_fewest | 0.891 | 0.829 | +0.062 | +0.034 (+0.014, +0.113) | 3 / 0 / 14 | 0.0026 | 0.0129 |

## Outcome largest, pool rule: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.829 | 1.258 | -0.429 | -0.239 (-0.737, -0.108) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.899 | 1.006 | -0.108 | -0.106 (-0.151, -0.052) | 12 / 0 / 5 | 0.0021 |  |

## Outcome mean: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.609 | 0.619 | -0.010 | -0.002 (-0.023, +0.007) | 8 / 5 / 4 | 0.3394 | 0.6787 |
| pso | color_fewest | 0.680 | 0.619 | +0.061 | +0.060 (+0.000, +0.108) | 3 / 5 / 9 | 0.0210 | 0.0630 |
| aco | color_fewest | 0.591 | 0.619 | -0.029 | -0.006 (-0.118, +0.063) | 7 / 1 / 9 | 0.8209 | 0.8209 |
| ga | ball_fewest | 0.584 | 0.500 | +0.084 | +0.060 (+0.017, +0.153) | 3 / 0 / 14 | 0.0067 | 0.0278 |
| sa | ball_fewest | 0.523 | 0.500 | +0.022 | +0.020 (+0.006, +0.037) | 3 / 0 / 14 | 0.0056 | 0.0278 |

## Outcome mean, pool rule: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.500 | 0.850 | -0.350 | -0.187 (-0.588, -0.088) | 16 / 0 / 1 | 0.0000 |  |
| color_fewest | color_median | 0.619 | 0.715 | -0.095 | -0.081 (-0.143, -0.045) | 14 / 0 / 3 | 0.0007 |  |

## Outcome q=0: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.768 | 0.781 | -0.013 | -0.002 (-0.025, +0.006) | 6 / 5 / 6 | 0.4697 | 0.5489 |
| pso | color_fewest | 0.877 | 0.781 | +0.096 | +0.103 (+0.022, +0.151) | 2 / 5 / 10 | 0.0024 | 0.0122 |
| aco | color_fewest | 0.804 | 0.781 | +0.023 | +0.027 (-0.035, +0.075) | 5 / 1 / 11 | 0.2744 | 0.5489 |
| ga | ball_fewest | 0.923 | 0.781 | +0.142 | +0.122 (+0.042, +0.264) | 3 / 0 / 14 | 0.0093 | 0.0374 |
| sa | ball_fewest | 0.828 | 0.781 | +0.047 | +0.033 (+0.012, +0.070) | 3 / 0 / 14 | 0.0129 | 0.0386 |

## Outcome q=0, pool rule: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.781 | 0.895 | -0.114 | -0.112 (-0.171, -0.048) | 14 / 0 / 3 | 0.0005 |  |
| color_fewest | color_median | 0.781 | 0.902 | -0.121 | -0.121 (-0.168, -0.062) | 12 / 0 / 5 | 0.0021 |  |

## Outcome q=2: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.730 | 0.741 | -0.011 | -0.002 (-0.024, +0.005) | 7 / 5 / 5 | 0.3804 | 0.7607 |
| pso | color_fewest | 0.808 | 0.741 | +0.067 | +0.071 (+0.000, +0.122) | 3 / 5 / 9 | 0.0210 | 0.0630 |
| aco | color_fewest | 0.697 | 0.741 | -0.045 | -0.024 (-0.140, +0.051) | 7 / 1 / 9 | 0.7057 | 0.7607 |
| ga | ball_fewest | 0.696 | 0.640 | +0.056 | +0.055 (+0.016, +0.102) | 3 / 0 / 14 | 0.0093 | 0.0374 |
| sa | ball_fewest | 0.669 | 0.640 | +0.029 | +0.025 (+0.007, +0.047) | 4 / 0 / 13 | 0.0046 | 0.0232 |

## Outcome q=2, pool rule: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.640 | 0.993 | -0.353 | -0.224 (-0.618, -0.108) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.741 | 0.847 | -0.106 | -0.097 (-0.153, -0.048) | 12 / 0 / 5 | 0.0021 |  |

## Outcome q=10: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.443 | 0.451 | -0.007 | -0.004 (-0.022, +0.007) | 7 / 5 / 5 | 0.4697 | 1.0000 |
| pso | color_fewest | 0.491 | 0.451 | +0.041 | +0.034 (+0.000, +0.085) | 3 / 5 / 9 | 0.0923 | 0.3691 |
| aco | color_fewest | 0.428 | 0.451 | -0.023 | -0.003 (-0.123, +0.078) | 8 / 1 / 8 | 0.8603 | 1.0000 |
| ga | ball_fewest | 0.395 | 0.326 | +0.070 | +0.040 (+0.010, +0.139) | 2 / 0 / 15 | 0.0038 | 0.0192 |
| sa | ball_fewest | 0.335 | 0.326 | +0.010 | +0.008 (-0.009, +0.026) | 8 / 0 / 9 | 0.3778 | 1.0000 |

## Outcome q=10, pool rule: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.326 | 0.712 | -0.386 | -0.165 (-0.683, -0.051) | 15 / 0 / 2 | 0.0004 |  |
| color_fewest | color_median | 0.451 | 0.535 | -0.084 | -0.072 (-0.129, -0.035) | 16 / 0 / 1 | 0.0003 |  |

## Relative to the exact D(0), largest: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.315 | 0.319 | -0.004 | -0.001 (-0.009, +0.002) | 8 / 5 / 4 | 0.2661 | 0.5322 |
| pso | color_fewest | 0.352 | 0.319 | +0.033 | +0.030 (+0.007, +0.056) | 2 / 5 / 10 | 0.0049 | 0.0195 |
| aco | color_fewest | 0.329 | 0.319 | +0.010 | +0.008 (-0.012, +0.029) | 6 / 1 / 10 | 0.3484 | 0.5322 |
| ga | ball_fewest | 0.355 | 0.279 | +0.076 | +0.039 (+0.011, +0.133) | 3 / 0 / 14 | 0.0110 | 0.0330 |
| sa | ball_fewest | 0.306 | 0.279 | +0.027 | +0.014 (+0.005, +0.056) | 3 / 0 / 14 | 0.0017 | 0.0084 |

## Without the flowers with u = 2, largest: set C, k<=n, 13 networks

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.530 | 0.531 | -0.001 | +0.000 (-0.005, +0.010) | 5 / 5 / 3 | 1.0000 | 1.0000 |
| pso | color_fewest | 0.624 | 0.531 | +0.093 | +0.090 (+0.028, +0.149) | 0 / 5 / 8 | 0.0078 | 0.0234 |
| aco | color_fewest | 0.578 | 0.531 | +0.046 | +0.048 (-0.002, +0.100) | 3 / 1 / 9 | 0.0771 | 0.1543 |
| ga | ball_fewest | 0.617 | 0.377 | +0.240 | +0.272 (+0.054, +0.341) | 0 / 0 / 13 | 0.0002 | 0.0012 |
| sa | ball_fewest | 0.457 | 0.377 | +0.080 | +0.046 (+0.017, +0.147) | 1 / 0 / 12 | 0.0007 | 0.0029 |

## Searches against the median of the pool, largest: set C, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_median | 0.886 | 1.006 | -0.120 | -0.118 (-0.175, -0.059) | 12 / 0 / 5 | 0.0021 |  |
| pso | color_median | 0.970 | 1.006 | -0.036 | -0.036 (-0.075, +0.007) | 9 / 0 / 8 | 0.1594 |  |
| aco | color_median | 0.914 | 1.006 | -0.093 | -0.089 (-0.146, -0.038) | 13 / 0 / 4 | 0.0021 |  |
| ga | ball_median | 0.996 | 1.258 | -0.262 | -0.202 (-0.461, -0.078) | 17 / 0 / 0 | 0.0000 |  |
| sa | ball_median | 0.891 | 1.258 | -0.367 | -0.243 (-0.625, -0.093) | 17 / 0 / 0 | 0.0000 |  |

## Outcome largest: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 1.001 | 1.009 | -0.008 | +0.000 (-0.035, +0.006) | 5 / 5 / 7 | 0.9697 | 1.0000 |
| pso | color_fewest | 1.088 | 1.009 | +0.079 | +0.082 (+0.000, +0.159) | 2 / 5 / 10 | 0.0342 | 0.1367 |
| aco | color_fewest | 0.965 | 1.009 | -0.043 | -0.045 (-0.083, +0.008) | 10 / 0 / 7 | 0.1324 | 0.3971 |
| ga | ball_fewest | 1.154 | 1.083 | +0.070 | +0.025 (-0.111, +0.232) | 10 / 0 / 7 | 0.7819 | 1.0000 |
| sa | ball_fewest | 1.022 | 1.083 | -0.061 | -0.049 (-0.107, -0.020) | 14 / 0 / 3 | 0.0026 | 0.0129 |

## Outcome largest, pool rule: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 1.083 | 1.770 | -0.687 | -0.184 (-1.236, -0.098) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 1.009 | 1.108 | -0.099 | -0.098 (-0.121, -0.083) | 17 / 0 / 0 | 0.0000 |  |

## Outcome mean: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.763 | 0.777 | -0.014 | -0.006 (-0.035, +0.002) | 8 / 5 / 4 | 0.1294 | 0.5176 |
| pso | color_fewest | 0.799 | 0.777 | +0.022 | +0.019 (-0.015, +0.057) | 3 / 5 / 9 | 0.2661 | 0.7983 |
| aco | color_fewest | 0.656 | 0.777 | -0.121 | -0.065 (-0.223, -0.021) | 14 / 0 / 3 | 0.0007 | 0.0033 |
| ga | ball_fewest | 0.683 | 0.604 | +0.079 | +0.021 (-0.036, +0.212) | 9 / 0 / 8 | 0.6112 | 1.0000 |
| sa | ball_fewest | 0.606 | 0.604 | +0.003 | -0.010 (-0.029, +0.023) | 11 / 0 / 6 | 0.5477 | 1.0000 |

## Outcome mean, pool rule: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.604 | 1.197 | -0.593 | -0.174 (-1.120, -0.069) | 16 / 0 / 1 | 0.0001 |  |
| color_fewest | color_median | 0.777 | 0.847 | -0.070 | -0.067 (-0.107, -0.032) | 13 / 0 / 4 | 0.0017 |  |

## Outcome q=0: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.914 | 0.920 | -0.006 | +0.000 (-0.037, +0.012) | 6 / 5 / 6 | 1.0000 | 1.0000 |
| pso | color_fewest | 0.992 | 0.920 | +0.072 | +0.082 (-0.007, +0.169) | 3 / 5 / 9 | 0.1514 | 0.7568 |
| aco | color_fewest | 0.878 | 0.920 | -0.043 | -0.039 (-0.091, +0.016) | 9 / 0 / 8 | 0.1743 | 0.7568 |
| ga | ball_fewest | 1.078 | 0.965 | +0.113 | +0.039 (-0.115, +0.341) | 9 / 0 / 8 | 0.6441 | 1.0000 |
| sa | ball_fewest | 0.974 | 0.965 | +0.009 | +0.005 (-0.025, +0.041) | 9 / 0 / 8 | 0.6777 | 1.0000 |

## Outcome q=0, pool rule: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.965 | 1.083 | -0.118 | -0.123 (-0.148, -0.087) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.920 | 1.016 | -0.096 | -0.098 (-0.113, -0.079) | 17 / 0 / 0 | 0.0000 |  |

## Outcome q=2: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.893 | 0.908 | -0.015 | -0.006 (-0.038, +0.000) | 9 / 5 / 3 | 0.0342 | 0.1367 |
| pso | color_fewest | 0.935 | 0.908 | +0.027 | +0.037 (-0.026, +0.083) | 3 / 5 / 9 | 0.3394 | 0.6787 |
| aco | color_fewest | 0.763 | 0.908 | -0.146 | -0.129 (-0.218, -0.068) | 15 / 0 / 2 | 0.0003 | 0.0014 |
| ga | ball_fewest | 0.829 | 0.806 | +0.022 | -0.011 (-0.054, +0.076) | 11 / 0 / 6 | 0.5171 | 0.6787 |
| sa | ball_fewest | 0.774 | 0.806 | -0.032 | -0.027 (-0.071, +0.011) | 10 / 0 / 7 | 0.1743 | 0.5228 |

## Outcome q=2, pool rule: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.806 | 1.409 | -0.603 | -0.189 (-1.135, -0.110) | 17 / 0 / 0 | 0.0000 |  |
| color_fewest | color_median | 0.908 | 0.990 | -0.082 | -0.082 (-0.115, -0.051) | 16 / 0 / 1 | 0.0001 |  |

## Outcome q=10: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.591 | 0.600 | -0.009 | -0.011 (-0.026, +0.010) | 8 / 5 / 4 | 0.3804 | 1.0000 |
| pso | color_fewest | 0.603 | 0.600 | +0.004 | -0.028 (-0.064, +0.079) | 8 / 5 / 4 | 0.7334 | 1.0000 |
| aco | color_fewest | 0.492 | 0.600 | -0.108 | -0.015 (-0.271, +0.023) | 11 / 0 / 6 | 0.3060 | 1.0000 |
| ga | ball_fewest | 0.478 | 0.382 | +0.096 | +0.033 (-0.019, +0.210) | 5 / 0 / 12 | 0.1743 | 0.8713 |
| sa | ball_fewest | 0.400 | 0.382 | +0.018 | +0.004 (-0.019, +0.037) | 10 / 0 / 7 | 0.7819 | 1.0000 |

## Outcome q=10, pool rule: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.382 | 1.048 | -0.665 | -0.168 (-1.266, -0.014) | 12 / 0 / 5 | 0.0129 |  |
| color_fewest | color_median | 0.600 | 0.663 | -0.063 | -0.054 (-0.117, -0.009) | 12 / 0 / 5 | 0.0305 |  |

## Relative to the exact D(0), largest: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.353 | 0.356 | -0.003 | +0.000 (-0.009, +0.002) | 5 / 5 / 7 | 0.9697 | 1.0000 |
| pso | color_fewest | 0.392 | 0.356 | +0.036 | +0.037 (+0.003, +0.066) | 2 / 5 / 10 | 0.0161 | 0.0645 |
| aco | color_fewest | 0.338 | 0.356 | -0.018 | -0.014 (-0.035, +0.003) | 10 / 0 / 7 | 0.0984 | 0.2951 |
| ga | ball_fewest | 0.410 | 0.377 | +0.033 | +0.007 (-0.045, +0.116) | 10 / 0 / 7 | 0.8536 | 1.0000 |
| sa | ball_fewest | 0.351 | 0.377 | -0.026 | -0.021 (-0.044, -0.008) | 14 / 0 / 3 | 0.0013 | 0.0067 |

## Without the flowers with u = 2, largest: set C, k<n, 13 networks

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.554 | 0.561 | -0.007 | +0.000 (-0.006, +0.004) | 3 / 5 / 5 | 0.8438 | 1.0000 |
| pso | color_fewest | 0.661 | 0.561 | +0.101 | +0.083 (+0.000, +0.166) | 1 / 5 / 7 | 0.0156 | 0.0625 |
| aco | color_fewest | 0.519 | 0.561 | -0.041 | -0.028 (-0.085, +0.008) | 8 / 0 / 5 | 0.1465 | 0.4395 |
| ga | ball_fewest | 0.709 | 0.611 | +0.098 | +0.088 (-0.146, +0.311) | 8 / 0 / 5 | 0.5417 | 1.0000 |
| sa | ball_fewest | 0.532 | 0.611 | -0.079 | -0.068 (-0.126, -0.033) | 11 / 0 / 2 | 0.0012 | 0.0061 |

## Searches against the median of the pool, largest: set C, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_median | 1.001 | 1.108 | -0.107 | -0.109 (-0.132, -0.081) | 15 / 0 / 2 | 0.0001 |  |
| pso | color_median | 1.088 | 1.108 | -0.020 | -0.011 (-0.100, +0.055) | 9 / 0 / 8 | 0.7819 |  |
| aco | color_median | 0.965 | 1.108 | -0.142 | -0.145 (-0.192, -0.097) | 16 / 0 / 1 | 0.0000 |  |
| ga | ball_median | 1.154 | 1.770 | -0.616 | -0.387 (-1.078, -0.188) | 16 / 0 / 1 | 0.0000 |  |
| sa | ball_median | 1.022 | 1.770 | -0.748 | -0.239 (-1.355, -0.120) | 16 / 0 / 1 | 0.0000 |  |

## Outcome largest: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.538 | 0.540 | -0.002 | +0.001 (-0.011, +0.009) | 7 / 0 / 8 | 0.8040 | 0.8040 |
| pso | color_fewest | 0.636 | 0.540 | +0.096 | +0.101 (+0.041, +0.157) | 2 / 0 / 13 | 0.0034 | 0.0168 |
| aco | color_fewest | 0.575 | 0.540 | +0.035 | +0.036 (-0.044, +0.117) | 5 / 0 / 10 | 0.3894 | 0.7788 |
| ga | ball_fewest | 0.570 | 0.526 | +0.044 | +0.032 (-0.007, +0.113) | 4 / 0 / 11 | 0.1070 | 0.3210 |
| sa | ball_fewest | 0.535 | 0.526 | +0.008 | +0.016 (+0.001, +0.028) | 4 / 0 / 11 | 0.0479 | 0.1917 |

## Outcome largest, pool rule: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.526 | 0.676 | -0.150 | -0.079 (-0.305, -0.034) | 14 / 0 / 1 | 0.0003 |  |
| color_fewest | color_median | 0.540 | 0.630 | -0.090 | -0.100 (-0.144, -0.033) | 13 / 0 / 2 | 0.0026 |  |
| ball_fewest | ball_mean | 0.526 | 0.649 | -0.122 | -0.071 (-0.245, -0.026) | 12 / 0 / 3 | 0.0009 |  |

## Outcome mean: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.355 | 0.359 | -0.004 | -0.001 (-0.010, +0.007) | 8 / 0 / 7 | 0.8469 | 1.0000 |
| pso | color_fewest | 0.384 | 0.359 | +0.025 | +0.018 (-0.068, +0.105) | 5 / 0 / 10 | 0.3591 | 1.0000 |
| aco | color_fewest | 0.344 | 0.359 | -0.015 | -0.002 (-0.087, +0.071) | 8 / 0 / 7 | 0.9780 | 1.0000 |
| ga | ball_fewest | 0.306 | 0.246 | +0.059 | +0.064 (+0.024, +0.087) | 1 / 0 / 14 | 0.0001 | 0.0006 |
| sa | ball_fewest | 0.265 | 0.246 | +0.019 | +0.015 (-0.003, +0.034) | 4 / 0 / 11 | 0.0833 | 0.3330 |

## Outcome mean, pool rule: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.246 | 0.371 | -0.125 | -0.080 (-0.242, -0.012) | 12 / 0 / 3 | 0.0054 |  |
| color_fewest | color_median | 0.359 | 0.415 | -0.056 | -0.050 (-0.095, -0.013) | 11 / 0 / 4 | 0.0084 |  |
| ball_fewest | ball_mean | 0.246 | 0.319 | -0.072 | -0.053 (-0.134, -0.009) | 12 / 0 / 3 | 0.0181 |  |

## Outcome q=0: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.408 | 0.409 | -0.001 | +0.001 (-0.008, +0.008) | 6 / 0 / 9 | 0.9341 | 0.9341 |
| pso | color_fewest | 0.556 | 0.409 | +0.147 | +0.151 (+0.101, +0.199) | 0 / 0 / 15 | 0.0001 | 0.0003 |
| aco | color_fewest | 0.459 | 0.409 | +0.050 | +0.056 (-0.005, +0.117) | 4 / 0 / 11 | 0.0946 | 0.1892 |
| ga | ball_fewest | 0.504 | 0.414 | +0.091 | +0.074 (+0.004, +0.171) | 4 / 0 / 11 | 0.0413 | 0.1238 |
| sa | ball_fewest | 0.443 | 0.414 | +0.029 | +0.025 (+0.016, +0.038) | 0 / 0 / 15 | 0.0001 | 0.0003 |

## Outcome q=0, pool rule: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.414 | 0.517 | -0.104 | -0.096 (-0.122, -0.074) | 15 / 0 / 0 | 0.0001 |  |
| color_fewest | color_median | 0.409 | 0.551 | -0.142 | -0.145 (-0.173, -0.111) | 15 / 0 / 0 | 0.0001 |  |
| ball_fewest | ball_mean | 0.414 | 0.517 | -0.103 | -0.096 (-0.124, -0.076) | 15 / 0 / 0 | 0.0001 |  |

## Outcome q=2: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.468 | 0.468 | +0.000 | +0.003 (-0.004, +0.010) | 5 / 0 / 10 | 0.2769 | 0.5048 |
| pso | color_fewest | 0.598 | 0.468 | +0.131 | +0.130 (+0.074, +0.190) | 2 / 0 / 13 | 0.0009 | 0.0043 |
| aco | color_fewest | 0.506 | 0.468 | +0.039 | +0.065 (-0.082, +0.174) | 5 / 0 / 10 | 0.2524 | 0.5048 |
| ga | ball_fewest | 0.470 | 0.419 | +0.051 | +0.031 (+0.011, +0.115) | 2 / 0 / 13 | 0.0256 | 0.1023 |
| sa | ball_fewest | 0.433 | 0.419 | +0.014 | +0.022 (-0.001, +0.040) | 5 / 0 / 10 | 0.0637 | 0.1912 |

## Outcome q=2, pool rule: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.419 | 0.526 | -0.106 | -0.063 (-0.160, -0.027) | 13 / 0 / 2 | 0.0015 |  |
| color_fewest | color_median | 0.468 | 0.599 | -0.131 | -0.140 (-0.155, -0.111) | 15 / 0 / 0 | 0.0001 |  |
| ball_fewest | ball_mean | 0.419 | 0.524 | -0.104 | -0.056 (-0.166, -0.017) | 12 / 0 / 3 | 0.0034 |  |

## Outcome q=10: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.285 | 0.292 | -0.006 | -0.002 (-0.030, +0.018) | 8 / 0 / 7 | 0.7197 | 1.0000 |
| pso | color_fewest | 0.227 | 0.292 | -0.064 | -0.055 (-0.199, +0.086) | 10 / 0 / 5 | 0.3028 | 0.9084 |
| aco | color_fewest | 0.243 | 0.292 | -0.049 | -0.025 (-0.161, +0.052) | 9 / 0 / 6 | 0.5995 | 1.0000 |
| ga | ball_fewest | 0.188 | 0.128 | +0.060 | +0.056 (+0.016, +0.097) | 1 / 0 / 14 | 0.0009 | 0.0043 |
| sa | ball_fewest | 0.154 | 0.128 | +0.026 | +0.018 (-0.007, +0.050) | 6 / 0 / 9 | 0.1354 | 0.5415 |

## Outcome q=10, pool rule: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.128 | 0.260 | -0.132 | -0.068 (-0.294, +0.009) | 10 / 0 / 5 | 0.1205 |  |
| color_fewest | color_median | 0.292 | 0.309 | -0.018 | -0.007 (-0.077, +0.048) | 6 / 0 / 9 | 0.8904 |  |
| ball_fewest | ball_mean | 0.128 | 0.175 | -0.047 | -0.039 (-0.100, +0.011) | 9 / 0 / 6 | 0.1514 |  |

## Relative to the exact D(0), largest: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.221 | 0.222 | -0.001 | +0.000 (-0.005, +0.004) | 7 / 0 / 8 | 0.8904 | 0.8904 |
| pso | color_fewest | 0.268 | 0.222 | +0.046 | +0.050 (+0.021, +0.076) | 2 / 0 / 13 | 0.0067 | 0.0336 |
| aco | color_fewest | 0.248 | 0.222 | +0.026 | +0.027 (-0.011, +0.066) | 5 / 0 / 10 | 0.2078 | 0.4155 |
| ga | ball_fewest | 0.246 | 0.217 | +0.029 | +0.019 (-0.001, +0.064) | 4 / 0 / 11 | 0.0833 | 0.2549 |
| sa | ball_fewest | 0.221 | 0.217 | +0.004 | +0.008 (-0.001, +0.015) | 4 / 0 / 11 | 0.0637 | 0.2549 |

## Without the flowers with u = 2, largest: set E, k<n, 9 networks

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.220 | 0.218 | +0.002 | +0.002 (-0.005, +0.008) | 4 / 0 / 5 | 0.4961 | 0.9922 |
| pso | color_fewest | 0.302 | 0.218 | +0.084 | +0.089 (-0.008, +0.173) | 1 / 0 / 8 | 0.0742 | 0.2227 |
| aco | color_fewest | 0.298 | 0.218 | +0.080 | +0.079 (+0.001, +0.166) | 1 / 0 / 8 | 0.0391 | 0.1562 |
| ga | ball_fewest | 0.294 | 0.225 | +0.069 | +0.039 (+0.015, +0.128) | 0 / 0 / 9 | 0.0039 | 0.0195 |
| sa | ball_fewest | 0.222 | 0.225 | -0.004 | +0.008 (-0.055, +0.029) | 4 / 0 / 5 | 0.4961 | 0.9922 |

## Searches against the median of the pool, largest: set E, k<n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_median | 0.538 | 0.630 | -0.092 | -0.101 (-0.144, -0.044) | 13 / 0 / 2 | 0.0026 |  |
| pso | color_median | 0.636 | 0.630 | +0.007 | +0.011 (-0.043, +0.063) | 5 / 0 / 10 | 0.7197 |  |
| aco | color_median | 0.575 | 0.630 | -0.055 | -0.046 (-0.124, +0.044) | 8 / 0 / 7 | 0.1514 |  |
| ga | ball_median | 0.570 | 0.676 | -0.106 | -0.072 (-0.198, +0.014) | 8 / 0 / 7 | 0.1688 |  |
| sa | ball_median | 0.535 | 0.676 | -0.142 | -0.062 (-0.296, -0.007) | 11 / 0 / 4 | 0.0084 |  |

## Outcome largest: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.517 | 0.523 | -0.006 | -0.003 (-0.018, +0.007) | 8 / 0 / 7 | 0.5245 | 0.5245 |
| pso | color_fewest | 0.627 | 0.523 | +0.104 | +0.114 (+0.060, +0.160) | 1 / 0 / 14 | 0.0034 | 0.0134 |
| aco | color_fewest | 0.574 | 0.523 | +0.051 | +0.061 (-0.019, +0.133) | 4 / 0 / 11 | 0.1688 | 0.3376 |
| ga | ball_fewest | 0.526 | 0.445 | +0.081 | +0.069 (+0.029, +0.138) | 1 / 0 / 14 | 0.0034 | 0.0134 |
| sa | ball_fewest | 0.479 | 0.445 | +0.034 | +0.033 (+0.019, +0.050) | 2 / 0 / 13 | 0.0006 | 0.0031 |

## Outcome largest, pool rule: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.445 | 0.577 | -0.132 | -0.095 (-0.207, -0.039) | 14 / 0 / 1 | 0.0003 |  |
| color_fewest | color_median | 0.523 | 0.623 | -0.100 | -0.112 (-0.150, -0.045) | 13 / 0 / 2 | 0.0026 |  |
| ball_fewest | ball_mean | 0.445 | 0.553 | -0.108 | -0.090 (-0.168, -0.024) | 12 / 0 / 3 | 0.0009 |  |

## Outcome mean: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.313 | 0.321 | -0.009 | -0.007 (-0.017, +0.002) | 10 / 0 / 5 | 0.0637 | 0.1274 |
| pso | color_fewest | 0.378 | 0.321 | +0.056 | +0.062 (+0.004, +0.122) | 3 / 0 / 12 | 0.0353 | 0.1060 |
| aco | color_fewest | 0.343 | 0.321 | +0.021 | +0.025 (-0.055, +0.098) | 6 / 0 / 9 | 0.4543 | 0.4543 |
| ga | ball_fewest | 0.286 | 0.227 | +0.059 | +0.046 (+0.028, +0.089) | 0 / 0 / 15 | 0.0001 | 0.0003 |
| sa | ball_fewest | 0.252 | 0.227 | +0.025 | +0.022 (+0.004, +0.046) | 3 / 0 / 12 | 0.0103 | 0.0410 |

## Outcome mean, pool rule: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.227 | 0.311 | -0.084 | -0.054 (-0.158, -0.010) | 12 / 0 / 3 | 0.0054 |  |
| color_fewest | color_median | 0.321 | 0.392 | -0.071 | -0.067 (-0.115, -0.021) | 12 / 0 / 3 | 0.0043 |  |
| ball_fewest | ball_mean | 0.227 | 0.275 | -0.049 | -0.042 (-0.084, -0.009) | 12 / 0 / 3 | 0.0181 |  |

## Outcome q=0: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.378 | 0.384 | -0.006 | -0.002 (-0.022, +0.008) | 6 / 0 / 9 | 0.7615 | 0.7615 |
| pso | color_fewest | 0.540 | 0.384 | +0.156 | +0.162 (+0.111, +0.202) | 0 / 0 / 15 | 0.0001 | 0.0003 |
| aco | color_fewest | 0.448 | 0.384 | +0.063 | +0.077 (+0.010, +0.120) | 2 / 0 / 13 | 0.0302 | 0.0603 |
| ga | ball_fewest | 0.443 | 0.336 | +0.108 | +0.090 (+0.051, +0.158) | 1 / 0 / 14 | 0.0034 | 0.0101 |
| sa | ball_fewest | 0.365 | 0.336 | +0.030 | +0.028 (+0.016, +0.041) | 2 / 0 / 13 | 0.0003 | 0.0012 |

## Outcome q=0, pool rule: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.336 | 0.458 | -0.123 | -0.116 (-0.157, -0.084) | 15 / 0 / 0 | 0.0001 |  |
| color_fewest | color_median | 0.384 | 0.539 | -0.155 | -0.153 (-0.186, -0.122) | 15 / 0 / 0 | 0.0001 |  |
| ball_fewest | ball_mean | 0.336 | 0.457 | -0.122 | -0.117 (-0.158, -0.085) | 15 / 0 / 0 | 0.0001 |  |

## Outcome q=2: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.441 | 0.444 | -0.002 | +0.002 (-0.016, +0.012) | 6 / 0 / 9 | 0.7615 | 0.7615 |
| pso | color_fewest | 0.591 | 0.444 | +0.148 | +0.150 (+0.097, +0.196) | 2 / 0 / 13 | 0.0003 | 0.0012 |
| aco | color_fewest | 0.524 | 0.444 | +0.081 | +0.100 (-0.011, +0.184) | 4 / 0 / 11 | 0.0833 | 0.1665 |
| ga | ball_fewest | 0.468 | 0.390 | +0.079 | +0.073 (+0.034, +0.117) | 0 / 0 / 15 | 0.0001 | 0.0003 |
| sa | ball_fewest | 0.432 | 0.390 | +0.042 | +0.037 (+0.024, +0.061) | 2 / 0 / 13 | 0.0003 | 0.0012 |

## Outcome q=2, pool rule: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.390 | 0.454 | -0.064 | -0.047 (-0.085, -0.015) | 13 / 0 / 2 | 0.0125 |  |
| color_fewest | color_median | 0.444 | 0.585 | -0.141 | -0.142 (-0.165, -0.118) | 15 / 0 / 0 | 0.0001 |  |
| ball_fewest | ball_mean | 0.390 | 0.454 | -0.065 | -0.045 (-0.084, -0.015) | 12 / 0 / 3 | 0.0125 |  |

## Outcome q=10: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.239 | 0.250 | -0.011 | -0.010 (-0.027, +0.006) | 9 / 0 / 6 | 0.1876 | 0.7505 |
| pso | color_fewest | 0.232 | 0.250 | -0.018 | -0.021 (-0.137, +0.096) | 7 / 0 / 8 | 0.8469 | 1.0000 |
| aco | color_fewest | 0.234 | 0.250 | -0.016 | -0.018 (-0.120, +0.090) | 9 / 0 / 6 | 0.8469 | 1.0000 |
| ga | ball_fewest | 0.168 | 0.126 | +0.041 | +0.028 (+0.004, +0.065) | 3 / 0 / 12 | 0.0151 | 0.0754 |
| sa | ball_fewest | 0.147 | 0.126 | +0.021 | +0.016 (-0.010, +0.048) | 7 / 0 / 8 | 0.2078 | 0.7505 |

## Outcome q=10, pool rule: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| ball_fewest | ball_median | 0.126 | 0.210 | -0.083 | -0.036 (-0.195, +0.010) | 10 / 0 / 5 | 0.1688 |  |
| color_fewest | color_median | 0.250 | 0.278 | -0.028 | -0.021 (-0.087, +0.044) | 7 / 0 / 8 | 0.4543 |  |
| ball_fewest | ball_mean | 0.126 | 0.150 | -0.024 | -0.021 (-0.054, +0.011) | 9 / 0 / 6 | 0.1514 |  |

## Relative to the exact D(0), largest: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.220 | 0.222 | -0.002 | -0.001 (-0.007, +0.004) | 8 / 0 / 7 | 0.6788 | 0.6788 |
| pso | color_fewest | 0.271 | 0.222 | +0.049 | +0.052 (+0.026, +0.074) | 1 / 0 / 14 | 0.0054 | 0.0161 |
| aco | color_fewest | 0.255 | 0.222 | +0.033 | +0.033 (-0.004, +0.071) | 4 / 0 / 11 | 0.0833 | 0.1665 |
| ga | ball_fewest | 0.232 | 0.188 | +0.044 | +0.033 (+0.013, +0.074) | 1 / 0 / 14 | 0.0026 | 0.0105 |
| sa | ball_fewest | 0.205 | 0.188 | +0.017 | +0.016 (+0.009, +0.025) | 2 / 0 / 13 | 0.0004 | 0.0021 |

## Without the flowers with u = 2, largest: set E, k<=n, 9 networks

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.266 | 0.261 | +0.005 | +0.006 (-0.004, +0.015) | 3 / 0 / 6 | 0.2031 | 0.2031 |
| pso | color_fewest | 0.343 | 0.261 | +0.082 | +0.089 (-0.008, +0.173) | 1 / 0 / 8 | 0.0742 | 0.1484 |
| aco | color_fewest | 0.348 | 0.261 | +0.087 | +0.096 (+0.005, +0.166) | 1 / 0 / 8 | 0.0273 | 0.1094 |
| ga | ball_fewest | 0.297 | 0.207 | +0.090 | +0.091 (+0.015, +0.169) | 0 / 0 / 9 | 0.0039 | 0.0195 |
| sa | ball_fewest | 0.234 | 0.207 | +0.028 | +0.025 (+0.005, +0.052) | 2 / 0 / 7 | 0.0273 | 0.1094 |

## Searches against the median of the pool, largest: set E, k<=n

| A | B | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p | Holm (5) |
|---|---|---|---|---|---|---|---|---|
| de | color_median | 0.517 | 0.623 | -0.106 | -0.117 (-0.156, -0.055) | 13 / 0 / 2 | 0.0015 |  |
| pso | color_median | 0.627 | 0.623 | +0.004 | +0.006 (-0.041, +0.058) | 6 / 0 / 9 | 0.7615 |  |
| aco | color_median | 0.574 | 0.623 | -0.049 | -0.035 (-0.127, +0.045) | 8 / 0 / 7 | 0.3303 |  |
| ga | ball_median | 0.526 | 0.577 | -0.050 | -0.033 (-0.136, +0.022) | 7 / 0 / 8 | 0.5614 |  |
| sa | ball_median | 0.479 | 0.577 | -0.098 | -0.059 (-0.154, -0.009) | 11 / 0 / 4 | 0.0084 |  |

## Ideal covering against the fewest boxes of the pool, largest error

| Set | Radii | Family | Networks | Ideal | Fewest | Mean diff. | Hodges-Lehmann (95%) | Ideal lower / equal / larger | p |
|---|---|---|---|---|---|---|---|---|---|
| A and B | article | flowers | 17 | 0.362 | 0.430 | -0.069 | -0.059 (-0.121, +0.005) | 14 / 0 / 3 | 0.0569 |
| A and B | article | minimal | 11 | 0.530 | 0.505 | +0.025 | +0.069 (-0.185, +0.225) | 3 / 0 / 8 | 0.5195 |
| A and B | article | all | 28 | 0.428 | 0.460 | -0.032 | -0.023 (-0.091, +0.053) | 17 / 0 / 11 | 0.5221 |
| A and B | k<=n | flowers | 19 | 0.381 | 0.552 | -0.171 | -0.077 (-0.281, -0.024) | 16 / 0 / 3 | 0.0160 |
| A and B | k<=n | minimal | 11 | 0.530 | 0.505 | +0.025 | +0.069 (-0.185, +0.225) | 3 / 0 / 8 | 0.5195 |
| A and B | k<=n | all | 30 | 0.436 | 0.535 | -0.099 | -0.043 (-0.176, +0.033) | 19 / 0 / 11 | 0.2367 |
| A and B | k<n | flowers | 19 | 0.318 | 0.624 | -0.306 | -0.155 (-0.562, -0.041) | 16 / 0 / 3 | 0.0062 |
| A and B | k<n | minimal | 11 | 0.300 | 1.036 | -0.736 | -0.638 (-1.201, -0.143) | 9 / 0 / 2 | 0.0049 |
| A and B | k<n | all | 30 | 0.312 | 0.775 | -0.463 | -0.335 (-0.671, -0.115) | 25 / 0 / 5 | 0.0000 |
| E | k<=n | flowers | 12 | 0.368 | 0.530 | -0.162 | -0.117 (-0.357, -0.002) | 9 / 0 / 3 | 0.0425 |
| E | k<=n | minimal | 3 | 0.293 | 0.104 | +0.189 | +0.188 (+nan, +nan) | 0 / 0 / 3 | 0.2500 |
| E | k<=n | all | 15 | 0.353 | 0.445 | -0.092 | -0.061 (-0.237, +0.066) | 9 / 0 / 6 | 0.3303 |
| E | k<n | flowers | 12 | 0.310 | 0.618 | -0.308 | -0.144 (-0.639, -0.033) | 10 / 0 / 2 | 0.0210 |
| E | k<n | minimal | 3 | 0.157 | 0.160 | -0.004 | -0.004 (+nan, +nan) | 2 / 0 / 1 | 0.7500 |
| E | k<n | all | 15 | 0.279 | 0.526 | -0.247 | -0.116 (-0.515, -0.024) | 12 / 0 / 3 | 0.0181 |

## Mechanism, set E, k<n (15 networks; largest gap of the identity 1.8e-15)

| A | B | Boxes A/B, smallest radius | Boxes A/B, largest radius | Ratio grows in | More boxes than B at the largest radius in | Change of D(0) (falls in) | Change of D(2) (falls in) | Change of D(10) (falls in) | Signed error of B at q=0 (too low in) | Signed error of B at q=2 (too low in) | Signed error of B at q=10 (too low in) | Two end radii give the sign, q=0 | Two end radii give the sign, q=2 | Two end radii give the sign, q=10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.979 | 0.985 | 11 | 0 | +0.000 (9) | -0.000 (10) | -0.013 (10) | -0.401 (14) | -0.468 (15) | -0.097 (6) | 13/15 | 14/15 | 13/15 |
| pso | color_fewest | 0.787 | 1.110 | 15 | 12 | -0.155 (15) | -0.131 (13) | -0.099 (12) | -0.401 (14) | -0.468 (15) | -0.097 (6) | 15/15 | 15/15 | 15/15 |
| aco | color_fewest | 0.903 | 1.086 | 11 | 10 | -0.057 (11) | -0.039 (10) | -0.126 (13) | -0.401 (14) | -0.468 (15) | -0.097 (6) | 15/15 | 15/15 | 15/15 |
| ga | ball_fewest | 0.750 | 0.929 | 11 | 4 | -0.091 (11) | -0.088 (14) | -0.060 (15) | -0.413 (15) | -0.380 (13) | -0.101 (10) | 15/15 | 15/15 | 15/15 |
| sa | ball_fewest | 0.906 | 0.968 | 15 | 2 | -0.029 (15) | -0.054 (11) | -0.032 (11) | -0.413 (15) | -0.380 (13) | -0.101 (10) | 15/15 | 15/15 | 15/15 |
| de | color_median | 0.923 | 0.665 | 0 | 0 | +0.150 (0) | +0.131 (0) | +0.085 (1) | -0.551 (15) | -0.599 (15) | -0.195 (9) | 15/15 | 15/15 | 15/15 |
| pso | color_median | 0.743 | 0.736 | 10 | 0 | -0.005 (11) | +0.001 (10) | -0.001 (9) | -0.551 (15) | -0.599 (15) | -0.195 (9) | 14/15 | 14/15 | 15/15 |
| aco | color_median | 0.852 | 0.714 | 1 | 0 | +0.092 (1) | +0.093 (7) | -0.028 (8) | -0.551 (15) | -0.599 (15) | -0.195 (9) | 15/15 | 15/15 | 15/15 |
| ga | ball_median | 0.710 | 0.700 | 8 | 0 | +0.013 (8) | -0.101 (9) | -0.162 (13) | -0.517 (15) | -0.367 (12) | +0.001 (8) | 15/15 | 15/15 | 15/15 |
| sa | ball_median | 0.856 | 0.732 | 1 | 0 | +0.075 (1) | -0.067 (7) | -0.134 (13) | -0.517 (15) | -0.367 (12) | +0.001 (8) | 15/15 | 14/15 | 15/15 |
| ball_fewest | ball_median | 0.943 | 0.757 | 0 | 0 | +0.104 (0) | -0.013 (4) | -0.101 (10) | -0.517 (15) | -0.367 (12) | +0.001 (8) | 15/15 | 15/15 | 15/15 |
| color_fewest | color_median | 0.942 | 0.675 | 0 | 0 | +0.149 (0) | +0.131 (0) | +0.098 (0) | -0.551 (15) | -0.599 (15) | -0.195 (9) | 15/15 | 15/15 | 15/15 |

## Mechanism, set E, k<=n (15 networks; largest gap of the identity 1.2e-15)

| A | B | Boxes A/B, smallest radius | Boxes A/B, largest radius | Ratio grows in | More boxes than B at the largest radius in | Change of D(0) (falls in) | Change of D(2) (falls in) | Change of D(10) (falls in) | Signed error of B at q=0 (too low in) | Signed error of B at q=2 (too low in) | Signed error of B at q=10 (too low in) | Two end radii give the sign, q=0 | Two end radii give the sign, q=2 | Two end radii give the sign, q=10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.979 | 0.967 | 10 | 0 | +0.006 (9) | +0.002 (9) | -0.013 (11) | -0.377 (14) | -0.444 (15) | -0.062 (6) | 14/15 | 14/15 | 15/15 |
| pso | color_fewest | 0.787 | 1.146 | 15 | 13 | -0.164 (15) | -0.148 (13) | -0.142 (11) | -0.377 (14) | -0.444 (15) | -0.062 (6) | 15/15 | 13/15 | 13/15 |
| aco | color_fewest | 0.903 | 1.129 | 13 | 11 | -0.071 (13) | -0.081 (11) | -0.164 (13) | -0.377 (14) | -0.444 (15) | -0.062 (6) | 15/15 | 15/15 | 14/15 |
| ga | ball_fewest | 0.750 | 1.006 | 14 | 5 | -0.118 (14) | -0.089 (15) | -0.052 (15) | -0.325 (13) | -0.379 (14) | -0.101 (10) | 15/15 | 15/15 | 15/15 |
| sa | ball_fewest | 0.906 | 0.986 | 14 | 2 | -0.034 (14) | -0.052 (13) | -0.031 (12) | -0.325 (13) | -0.379 (14) | -0.101 (10) | 15/15 | 15/15 | 15/15 |
| de | color_median | 0.923 | 0.603 | 0 | 0 | +0.168 (0) | +0.144 (0) | +0.091 (1) | -0.539 (15) | -0.585 (15) | -0.166 (9) | 15/15 | 15/15 | 14/15 |
| pso | color_median | 0.743 | 0.712 | 9 | 0 | -0.002 (10) | -0.006 (10) | -0.038 (9) | -0.539 (15) | -0.585 (15) | -0.166 (9) | 14/15 | 14/15 | 15/15 |
| aco | color_median | 0.852 | 0.690 | 1 | 0 | +0.091 (1) | +0.061 (7) | -0.060 (9) | -0.539 (15) | -0.585 (15) | -0.166 (9) | 15/15 | 15/15 | 14/15 |
| ga | ball_median | 0.710 | 0.676 | 8 | 0 | +0.015 (8) | -0.098 (11) | -0.138 (14) | -0.458 (15) | -0.370 (13) | -0.015 (8) | 15/15 | 15/15 | 14/15 |
| sa | ball_median | 0.856 | 0.667 | 1 | 0 | +0.099 (1) | -0.062 (8) | -0.117 (13) | -0.458 (15) | -0.370 (13) | -0.015 (8) | 15/15 | 14/15 | 15/15 |
| ball_fewest | ball_median | 0.943 | 0.675 | 0 | 0 | +0.133 (0) | -0.009 (4) | -0.086 (10) | -0.458 (15) | -0.370 (13) | -0.015 (8) | 15/15 | 14/15 | 14/15 |
| color_fewest | color_median | 0.942 | 0.626 | 0 | 0 | +0.162 (0) | +0.141 (0) | +0.104 (0) | -0.539 (15) | -0.585 (15) | -0.166 (9) | 15/15 | 15/15 | 15/15 |

## Mechanism, set C, k<=n (17 networks; largest gap of the identity 1.8e-15)

| A | B | Boxes A/B, smallest radius | Boxes A/B, largest radius | Ratio grows in | More boxes than B at the largest radius in | Change of D(0) (falls in) | Change of D(2) (falls in) | Change of D(10) (falls in) | Signed error of B at q=0 (too low in) | Signed error of B at q=2 (too low in) | Signed error of B at q=10 (too low in) | Two end radii give the sign, q=0 | Two end radii give the sign, q=2 | Two end radii give the sign, q=10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.977 | 0.962 | 6 | 1 | +0.013 (6) | +0.011 (5) | +0.008 (4) | -0.781 (17) | -0.741 (17) | -0.422 (11) | 12/12 | 12/12 | 12/12 |
| pso | color_fewest | 0.817 | 1.026 | 10 | 7 | -0.096 (10) | -0.067 (9) | -0.045 (10) | -0.781 (17) | -0.741 (17) | -0.422 (11) | 12/12 | 12/12 | 12/12 |
| aco | color_fewest | 0.948 | 1.033 | 11 | 9 | -0.023 (11) | +0.045 (9) | +0.024 (9) | -0.781 (17) | -0.741 (17) | -0.422 (11) | 16/16 | 16/16 | 16/16 |
| ga | ball_fewest | 0.730 | 1.128 | 14 | 7 | -0.206 (14) | -0.057 (14) | -0.012 (12) | -0.718 (12) | -0.586 (14) | -0.309 (12) | 17/17 | 17/17 | 17/17 |
| sa | ball_fewest | 0.871 | 0.929 | 13 | 2 | -0.012 (13) | -0.065 (15) | -0.011 (11) | -0.718 (12) | -0.586 (14) | -0.309 (12) | 17/17 | 17/17 | 17/17 |
| de | color_median | 0.916 | 0.728 | 5 | 0 | +0.133 (5) | +0.117 (5) | +0.095 (6) | -0.902 (17) | -0.847 (17) | -0.509 (12) | 17/17 | 17/17 | 17/17 |
| pso | color_median | 0.768 | 0.750 | 10 | 0 | +0.025 (10) | +0.038 (8) | +0.041 (8) | -0.902 (17) | -0.847 (17) | -0.509 (12) | 17/17 | 17/17 | 17/17 |
| aco | color_median | 0.888 | 0.762 | 5 | 3 | +0.098 (5) | +0.150 (4) | +0.110 (7) | -0.902 (17) | -0.847 (17) | -0.509 (12) | 17/17 | 17/17 | 17/17 |
| ga | ball_median | 0.679 | 0.694 | 5 | 0 | -0.028 (5) | -0.271 (7) | -0.314 (9) | -0.895 (17) | -0.372 (12) | -0.007 (12) | 17/17 | 17/17 | 17/17 |
| sa | ball_median | 0.801 | 0.600 | 0 | 0 | +0.166 (0) | -0.279 (7) | -0.313 (7) | -0.895 (17) | -0.372 (12) | -0.007 (12) | 17/17 | 17/17 | 17/17 |
| ball_fewest | ball_median | 0.913 | 0.642 | 0 | 0 | +0.178 (0) | -0.214 (5) | -0.302 (7) | -0.895 (17) | -0.372 (12) | -0.007 (12) | 17/17 | 17/17 | 17/17 |
| color_fewest | color_median | 0.936 | 0.751 | 5 | 0 | +0.121 (5) | +0.106 (5) | +0.086 (5) | -0.902 (17) | -0.847 (17) | -0.509 (12) | 17/17 | 17/17 | 17/17 |

## Mechanism, set C, article (17 networks; largest gap of the identity 1.6e-15)

| A | B | Boxes A/B, smallest radius | Boxes A/B, largest radius | Ratio grows in | More boxes than B at the largest radius in | Change of D(0) (falls in) | Change of D(2) (falls in) | Change of D(10) (falls in) | Signed error of B at q=0 (too low in) | Signed error of B at q=2 (too low in) | Signed error of B at q=10 (too low in) | Two end radii give the sign, q=0 | Two end radii give the sign, q=2 | Two end radii give the sign, q=10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| de | color_fewest | 0.977 | 0.962 | 7 | 1 | +0.010 (7) | +0.009 (6) | +0.009 (4) | -0.717 (17) | -0.686 (17) | -0.372 (11) | 12/12 | 12/12 | 12/12 |
| pso | color_fewest | 0.817 | 1.067 | 12 | 8 | -0.116 (12) | -0.082 (10) | -0.052 (10) | -0.717 (17) | -0.686 (17) | -0.372 (11) | 12/12 | 12/12 | 12/12 |
| aco | color_fewest | 0.948 | 1.045 | 13 | 10 | -0.032 (12) | +0.036 (9) | +0.003 (9) | -0.717 (17) | -0.686 (17) | -0.372 (11) | 15/16 | 16/16 | 16/16 |
| ga | ball_fewest | 0.730 | 1.187 | 16 | 9 | -0.236 (16) | -0.072 (16) | -0.016 (12) | -0.604 (12) | -0.532 (14) | -0.293 (12) | 17/17 | 17/17 | 16/17 |
| sa | ball_fewest | 0.871 | 0.943 | 14 | 2 | -0.018 (15) | -0.054 (15) | +0.000 (9) | -0.604 (12) | -0.532 (14) | -0.293 (12) | 16/17 | 17/17 | 16/17 |
| de | color_median | 0.916 | 0.717 | 6 | 0 | +0.134 (6) | +0.119 (6) | +0.097 (6) | -0.841 (17) | -0.795 (17) | -0.460 (12) | 17/17 | 17/17 | 17/17 |
| pso | color_median | 0.768 | 0.770 | 11 | 0 | +0.007 (11) | +0.027 (9) | +0.036 (7) | -0.841 (17) | -0.795 (17) | -0.460 (12) | 17/17 | 17/17 | 17/17 |
| aco | color_median | 0.888 | 0.762 | 6 | 3 | +0.092 (6) | +0.146 (4) | +0.091 (7) | -0.841 (17) | -0.795 (17) | -0.460 (12) | 17/17 | 17/17 | 17/17 |
| ga | ball_median | 0.679 | 0.691 | 5 | 0 | -0.036 (5) | -0.284 (7) | -0.312 (10) | -0.803 (17) | -0.320 (12) | +0.003 (12) | 17/17 | 17/17 | 17/17 |
| sa | ball_median | 0.801 | 0.570 | 0 | 0 | +0.182 (0) | -0.266 (7) | -0.296 (7) | -0.803 (17) | -0.320 (12) | +0.003 (12) | 17/17 | 17/17 | 17/17 |
| ball_fewest | ball_median | 0.913 | 0.601 | 0 | 0 | +0.200 (0) | -0.212 (5) | -0.296 (7) | -0.803 (17) | -0.320 (12) | +0.003 (12) | 17/17 | 17/17 | 16/17 |
| color_fewest | color_median | 0.936 | 0.739 | 6 | 0 | +0.124 (6) | +0.110 (6) | +0.088 (5) | -0.841 (17) | -0.795 (17) | -0.460 (12) | 17/17 | 17/17 | 17/17 |

## Error of the searches, by whether they use more boxes than the best of the pool at the largest radius

| Set | Radii | Search | More boxes: networks | worse in | mean diff. | Not more: networks | worse in | mean diff. |
|---|---|---|---|---|---|---|---|---|
| C | article | de | 1 | 1 | +0.020 | 16 | 4 | -0.012 |
| C | article | pso | 8 | 8 | +0.157 | 9 | 3 | +0.020 |
| C | article | aco | 10 | 9 | +0.072 | 7 | 0 | -0.065 |
| C | article | ga | 9 | 9 | +0.281 | 8 | 7 | +0.093 |
| C | article | sa | 2 | 2 | +0.025 | 15 | 14 | +0.071 |
| C | k<=n | de | 1 | 1 | +0.020 | 16 | 3 | -0.015 |
| C | k<=n | pso | 7 | 7 | +0.165 | 10 | 3 | +0.006 |
| C | k<=n | aco | 9 | 9 | +0.085 | 8 | 1 | -0.065 |
| C | k<=n | ga | 7 | 7 | +0.338 | 10 | 7 | +0.047 |
| C | k<=n | sa | 2 | 2 | +0.025 | 15 | 12 | +0.067 |
| C | k<n | de | 0 | 0 | -- | 17 | 7 | -0.008 |
| C | k<n | pso | 0 | 0 | -- | 17 | 10 | +0.079 |
| C | k<n | aco | 5 | 5 | +0.016 | 12 | 2 | -0.068 |
| C | k<n | ga | 0 | 0 | -- | 17 | 7 | +0.070 |
| C | k<n | sa | 0 | 0 | -- | 17 | 3 | -0.061 |
| E | k<n | de | 0 | 0 | -- | 15 | 8 | -0.002 |
| E | k<n | pso | 12 | 11 | +0.113 | 3 | 2 | +0.030 |
| E | k<n | aco | 10 | 9 | +0.104 | 5 | 1 | -0.105 |
| E | k<n | ga | 4 | 4 | +0.105 | 11 | 7 | +0.021 |
| E | k<n | sa | 2 | 2 | +0.019 | 13 | 9 | +0.007 |
| E | k<=n | de | 0 | 0 | -- | 15 | 7 | -0.006 |
| E | k<=n | pso | 13 | 12 | +0.120 | 2 | 2 | +0.003 |
| E | k<=n | aco | 11 | 10 | +0.109 | 4 | 1 | -0.110 |
| E | k<=n | ga | 5 | 5 | +0.173 | 10 | 9 | +0.035 |
| E | k<=n | sa | 2 | 2 | +0.019 | 13 | 11 | +0.036 |

## Networks whose radii change between k<=n and k<n

| Set | Change | Networks |
|---|---|---|
| A and B | 18 | 30 |
| C | 17 | 17 |
| E | 7 | 15 |

## Exact D(0) and error of the fewest balls relative to it

| Set | Radii | Flowers u=2 | Flowers u>2 | Minimal |
|---|---|---|---|---|
| C | article | 39 % to 60 % | 16 % to 33 % | 5 % to 10 % |
| C | k<=n | 48 % to 74 % | 16 % to 33 % | 5 % to 10 % |
| C | k<n | 68 % to 77 % | 17 % to 54 % | 12 % to 23 % |
| E | k<n | 21 % to 52 % | 10 % to 19 % | 5 % to 13 % |
| E | k<=n | 20 % to 44 % | 10 % to 19 % | 4 % to 8 % |

## Genetic algorithm (A) against annealing (B), largest error

| Set | Radii | Networks | Boxes A/B | A fewer boxes in | Error A | Error B | Mean A-B | Hodges-Lehmann (95%) | A lower / equal / larger | p |
|---|---|---|---|---|---|---|---|---|---|---|
| C | article | 17 | 1.010 | 12 | 0.914 | 0.787 | +0.127 | +0.080 (+0.029, +0.228) | 2 / 0 / 15 | 0.0003 |
| C | k<=n | 17 | 1.001 | 12 | 0.996 | 0.891 | +0.105 | +0.064 (+0.010, +0.215) | 3 / 0 / 14 | 0.0348 |
| C | k<n | 17 | 0.864 | 16 | 1.154 | 1.022 | +0.132 | +0.026 (-0.093, +0.324) | 8 / 0 / 9 | 0.6441 |
| E | k<n | 15 | 0.858 | 15 | 0.570 | 0.535 | +0.035 | +0.023 (-0.024, +0.100) | 6 / 0 / 9 | 0.2524 |
| E | k<=n | 15 | 0.884 | 15 | 0.526 | 0.479 | +0.048 | +0.033 (+0.007, +0.099) | 4 / 0 / 11 | 0.0151 |
