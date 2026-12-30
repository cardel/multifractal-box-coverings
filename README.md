# Box coverings and generalized dimensions: code and data

Code and data for the article *Fewer boxes do not guarantee more accurate generalized dimensions of fractal scale-free networks* (Carlos A. Delgado S., in preparation).

Archived version: https://doi.org/10.5281/zenodo.25798323

The experiments compare the generalized dimensions D(q) estimated from box coverings with their exact values, on (u,v)-flowers and minimal models. The programs generate all the networks, so there is no input data to download.

## Contents

| Folder | In the article | Data |
|---|---|---|
| `experiments/boxes` | strategies on set A | `boxes.csv` |
| `experiments/mechanism` | fewest boxes against the median on set B; box sizes and number of coverings | `errors.csv` |
| `experiments/robustness` | one radius less, choice by box sizes, centers chosen by degree and distance (appendix) | `errors.csv`, `curves.csv`, `thesis.csv` |
| `experiments/smallest` | change of the covering at one radius; ideal covering | `errors.csv`, `gaps.csv` |
| `experiments/heuristics` | five metaheuristics on set C | `errors.csv`, `boxes.csv` |
| `experiments/population` | population size of the genetic algorithm on set C | `errors.csv`, `boxes.csv` |
| `experiments/optimum` | integer program on set D | `solver.csv`, `errors.csv`, `boxes.csv`, `data/` |
| `experiments/growth` | metaheuristics and pool rule on set E, with four to six generations | `sums.csv` |
| `experiments/radii` | three choices of radii on sets A to D; measures of the error, ideal covering and place where the boxes are saved | `sums.csv`, `pools.csv` |
| `experiments/authors` | comparison with Liu et al. (2015) | `liu2015.csv` |
| `figures` | the four figures, as TikZ and pgfplots sources | |

Each folder with an `analyze.py` has its tables in `results-tables.md`. In `smallest`, `run.py --tables` writes them.

A network is named by its parameters, with the number of steps last: `flower-2-7-3` is the (2,7)-flower of three generations and `minimal-4-3` the minimal model with m = 4 and three steps.

In the CSV files, `err_max` is the largest absolute error of D(q) over integer q from 0 to 10. The columns `e0`, `e2` and `e10` hold the signed error at those values of q. In `authors`, `E` is the error defined by Liu et al. `liu2015.csv` has 1000 coverings per radius (`python liu2015.py 1000`). `liu2015-T200.csv` is a run with the default of 200, renamed.

A full run of `mechanism` also writes `variance.csv`, and one of `robustness` writes `fit.csv`. They hold goodness-of-fit measures that the article does not use, and they are not included.

## Designs

Nine folders have a `DESIGN.md`, written before the run it describes, with the tests and the reading of each outcome. A note at the top gives the commits of the design and of the first results, and says what was removed from the copy. The commits belong to a private repository, so the dates cannot be checked from here. The designs number the experiments in the order in which they were run. Numbers 11 and 12 are not part of this article. The design of experiment 9, the comparison with Liu et al., is in `robustness`.

Kiro, named in two designs, is an AI agent of AWS that reviewed them before the runs.

## Requirements

Python 3.12 or later, a C compiler and the packages in `requirements.txt`. One of them is [lamFria](https://github.com/cardel/lamFria), version 3.0.0 on PyPI, which has the flower generator and the two metaheuristics that choose centers by degree and distance.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
make tables figures
```

`make` compiles the C libraries with `-march=native`, so they are built on the machine that runs them.

## Repeating the results

| Command | What it does |
|---|---|
| `make tables` | writes the tables again from the CSV files |
| `make figures` | writes the four figures again |
| `make optimum-check` | rebuilds the distances of set D (about 350 MB), evaluates the stored centers and compares the errors with the published ones |
| `make quick` | runs a short version of six experiments, in files whose names start with `quick` |

Run `make lib` first. A full run is then started inside each folder with `python run.py [workers]`, or `boxes.py`, `thesis.py` and `liu2015.py`. It replaces the CSV files. Set `OMP_NUM_THREADS=1` and `OPENBLAS_NUM_THREADS=1` first, because the programs already use one process per job. The seeds are fixed in the code.

The integer program takes three steps, in `experiments/optimum`: `centers.py data`, `solver.py data` and `evaluate.py data`. The solver works with time limits, so another machine can return other coverings. HiGHS does not check the time inside some of its steps, and one radius took 2.7 hours. The folder `data/` keeps the centers that the article uses. `experiments/radii/extra.py` reads the networks that `centers.py` writes, so its tables come ready in `extra-tables.md`.

## License

The code is under the Apache License 2.0 (`LICENSE`). The CSV files, the tables and `experiments/optimum/data` are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
