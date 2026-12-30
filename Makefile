PY ?= python
CFLAGS := -O3 -march=native -shared -fPIC
X := experiments
export OMP_NUM_THREADS := 1
export OPENBLAS_NUM_THREADS := 1

LIBS := $(X)/boxes/cover.so $(X)/heuristics/color.so

.PHONY: all lib tables figures quick optimum-check clean
all: tables figures
lib: $(LIBS)

%.so: %.c
	$(CC) $(CFLAGS) -o $@ $< -lm

tables: lib
	for d in boxes mechanism robustness; do (cd $(X)/$$d && $(PY) analyze.py > results-tables.md) || exit 1; done
	cd $(X)/smallest && $(PY) run.py --tables
	for d in heuristics population optimum; do (cd $(X)/$$d && $(PY) analyze.py > /dev/null) || exit 1; done
	cd $(X)/growth && $(PY) analyze.py > /dev/null && $(PY) analyze.py radii > /dev/null
	cd $(X)/radii && $(PY) second.py

figures: lib
	cd $(X)/smallest && $(PY) figure.py
	cd $(X)/growth && $(PY) figure.py

quick: lib
	cd $(X)/boxes && $(PY) boxes.py 2 --quick
	for d in mechanism robustness smallest heuristics population; do (cd $(X)/$$d && $(PY) run.py 2 --quick) || exit 1; done

optimum-check: lib
	mkdir -p check && cp $(X)/optimum/data/*.npz check/
	cd $(X)/optimum && $(PY) centers.py ../../check 2 --nets && $(PY) evaluate.py ../../check --quick
	cmp check/errors.csv $(X)/optimum/errors.csv && cmp check/boxes.csv $(X)/optimum/boxes.csv && echo "same errors and boxes"

clean:
	rm -rf check $(LIBS) $(X)/*/quick* $(X)/*/__pycache__
