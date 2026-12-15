PY ?= python

setup:
	$(PY) -m pip install -r requirements.txt

test:
	$(PY) run.py test

all:
	$(PY) run.py all

submit-check:
	$(PY) run.py all && $(PY) evaluate.py && $(PY) run.py submit-check

.PHONY: setup test all submit-check
