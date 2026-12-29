#!/usr/bin/env bash
# v0.13: A8 preparation (hv2bench/scripts/a8_prep_v13.py). Post-hoc, descriptive. No refit, no flag, no rule.
# One logged run per stage (runs/<timestamp>_v13_<stage>/); outputs in results/v0.13/<stage>/<timestamp>/.
#   bash scripts/v13_a8prep.sh condcov_detail|drift_smoke|drift|feasibility
cd "$(dirname "$0")/.."
export PYTHONIOENCODING=utf-8
PY=.venv/Scripts/python.exe
declare -A WHAT=(
  [condcov_detail]="Step 2, A8 preparation: lists conditional-coverage bins with CI below 0.90 and bins with n < 20 from run 20261121_140944_v12_condcov; nothing recomputed"
  [drift_smoke]="Step 3, A8 preparation: permuted-label code check of the drift-direction stage; no real result"
  [drift]="Step 3, A8 preparation, descriptive: label-albedo sign, signed drift of wet copies, drift vs albedo loss; expectation stated in the block of 21 Nov 2026; no flag, no coverage"
  [feasibility]="Step 4, A8 preparation, read-only: file lists, keys and shapes of the A8 inputs, I_S2 direction, CASE A/B/C; no flag, no coverage on a split"
)
case "$1" in
  condcov_detail|drift|feasibility)
    mkdir -p "results/v0.13/$1"
    $PY scripts/run_hv2bench.py --name "v13_$1" --purpose "${WHAT[$1]}" --results "results/v0.13/$1" \
      -- hv2bench/scripts/a8_prep_v13.py --stage "$1" --out {out};;
  drift_smoke)
    mkdir -p results/v0.13/drift_smoke
    $PY scripts/run_hv2bench.py --name v13_drift_smoke --purpose "${WHAT[$1]}" --results results/v0.13/drift_smoke \
      -- hv2bench/scripts/a8_prep_v13.py --stage drift --smoke --out {out};;
  *) echo "usage: $0 condcov_detail|drift_smoke|drift|feasibility"; exit 2;;
esac
