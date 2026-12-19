.DEFAULT_GOAL := build

# Keep each experiment separate. Cleaning build output must never delete these.
.PHONY: scratch
scratch:
	@mkdir -p .scratch && mktemp -d .scratch/try-XXXXXXXX

PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
DOC ?= main.tex
CONFIG ?=
PUBLIC_URL ?=
VERSION ?= v1.0.0

.PHONY: build preview doctor check compare evaluate test release bundle standalone gallery
build:
	@mkdir -p build
	@for pass in 1 2; do \
	  lualatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build "$(DOC)" > build/compile.txt || { tail -35 build/compile.txt; exit 1; }; \
	done
	@echo "build/$(basename $(notdir $(DOC))).pdf"

preview: build
	pdftoppm -png -scale-to 1350 "build/$(basename $(notdir $(DOC))).pdf" "build/$(basename $(notdir $(DOC)))"

doctor bundle standalone gallery evaluate release compare:
	@$(PYTHON) tools/vitae.py $@ --version "$(VERSION)" --public-url "$(PUBLIC_URL)" --doc "$(DOC)"

check: build
	@$(PYTHON) tools/checks.py "build/$(basename $(notdir $(DOC))).pdf" $(if $(CONFIG),"$(CONFIG)")

test:
	@$(PYTHON) -m unittest discover -s tests -v

.PHONY: personal-compare personal-approve personal-release
personal-compare personal-approve personal-release:
	@$(PYTHON) tools/personal.py $@ "$(DOC)" $(if $(CONFIG),--config "$(CONFIG)") $(if $(APPROVE),--approve "$(APPROVE)")
