#!/bin/sh
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
xelatex -interaction=nonstopmode -halt-on-error Lab4_PreReport_Shamsaei.tex
xelatex -interaction=nonstopmode -halt-on-error Lab4_PreReport_Shamsaei.tex
