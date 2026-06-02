# Reproduces the falsifiable claim for log-driven test generation.

PY ?= python
PYTEST ?= pytest
N ?= 10

.PHONY: help install generate verify-claim clean

help:
	@echo "Targets:"
	@echo "  install         install secure-log2test, pytest, requests, responses"
	@echo "  generate        run secure-log2test on each of the three captures"
	@echo "  verify-claim    run each generated test N=$(N) times, print PASS/FAIL rows"
	@echo "  clean           delete generated test files"

install:
	$(PY) -m pip install --upgrade secure-log2test pytest requests responses

generate: install
	secure-log2test captures/case1_pure_read.kibana.json --output tests/test_case1_pure_read.py
	secure-log2test captures/case2_kibana_export.json --output tests/test_case2_unconditional_write.py
	secure-log2test captures/case3_external_side_effect.kibana.json --output tests/test_case3_external_side_effect.py
	$(PY) scripts/inject_case3_mock.py

verify-claim: generate reset-state
	@echo "                 Run:  1   2   3   4   5   6   7   8   9   10"
	@bash scripts/run_case.sh tests/test_case1_pure_read.py            "Case 1 (pure read)   " $(N)
	@bash scripts/run_case.sh tests/test_case2_unconditional_write.py  "Case 2 (write, raw)  " $(N)
	@bash scripts/run_case.sh tests/test_case3_external_side_effect.py "Case 3 (write, mock) " $(N)
	@$(MAKE) reset-state

clean:
	rm -f tests/test_case*.py tests/.case2_state

reset-state:
	rm -f tests/.case2_state
