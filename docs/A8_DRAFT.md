# DRAFT: Amendment A8, label-free applicability-domain flag (not registered; not committed, tagged or pushed)

Drafted 2026-11-21. Nothing below is registered and no A8 code exists. No flag has been computed on any set, and no
coverage has been computed on a flagged or unflagged split. Items marked **[DECISION]** are the user's to settle before
registration; they are collected in "Decisions needed" at the end.

Basis: feasibility check, run `runs/20261121_160550_v13_feasibility`, table
`results/v0.13/feasibility/20261121_160551/report.md` = **CASE B** (one input needs inference with saved models; no refit).

## A8.0 Motivation

The v0.12 covariate-shift check (`results/v0.12/shift/20261121_141427`) compared real plots with simulated wet copies.
Training and test plots match in I_S2 (KS D 0.016 full-mask, 0.044 one-pixel; `shift_ks.csv`); for sigma-hat and the
predictions, the median single-model KS D is 0.05 to 0.11. Most wet copies lie above the real 1-99% range of I_S2 in 5 of
the 6 S2 group x copy-set cells (41% to 98% across the 6 cells; `shift_outside_real_range.csv`). For sigma-hat the share above
the real range is smaller and uneven (2% to 92%; above half in 3 of 12 cells). Predictions on wet copies stay in the real
range (at most 0.8% outside, any cell). So wet inputs cannot be seen in the output but may be seen in the inputs. A8 tests
a label-free applicability-domain flag. **The idea is post hoc** (motivated by v0.12 step 3), and the analysis phase, closed
in the A7 outcome note, was reopened for this one amendment only, with the professor's agreement
(**[DECISION D1: date of the agreement]**).

## A8.1 Pre-step (CASE B): inference only

The reference method builds test intervals from the 5 inner models of each outer fold (`te_k`,
[analysis_v08_a3.py:202-204](../hv2bench/scripts/analysis_v08_a3.py#L202-L204)). The v0.12 test-plot sigma-hat came from the 15
**outer** models ([descriptive_v12.py:116-128](../hv2bench/scripts/descriptive_v12.py#L116-L128)), so it **does not match** that
source. All other inputs exist or are computed from the inputs:

| Input set | I_S2 | Reference sigma-hat (Cu, Zn) |
|---|---|---|
| Calibration as-observed, per outer fold / repeat | from inputs | saved: `results/v0.8/a3/units/B__r{r}f{f}__inner{k}.npz`, `{t}__sd_cal` |
| Held-out-soil Lobell copies, 4 folds, 16 levels | from inputs | saved: `results/v0.8/a3/lob_units/B__r{r}f{f}__inner{k}.npz`, `{t}__sd_te@lob@{level}` |
| K-M copies k1-k4 | from inputs | saved: `results/v0.8/a3/units/B__r{r}f{f}__inner{k}.npz`, `{t}__sd_te@km@{k}` |
| Training as-observed OOF plots | from inputs | saved: same inner units, `{t}__sd_te` |
| 1,888 test plots | from inputs | **to be produced:** 75 saved inner models (`results/v0.8/a3/models/B__r{r}f{f}__inner{k}.joblib`) |

The pre-step is its own logged run. Each model first re-predicts its saved as-observed calibration plots (largest
difference <= 1e-12, else STOP, as A7.1 P0), then predicts the 1,888 test plots. Estimated cost: about 0.5 h on one worker
(*estimate* from the A7 timing, 0.0091 s per prediction and 5.7 s per model load; docs/HANDOFF.md §6 item 11).

## A8.2 Flag (fixed, no free parameters)

For element e and S2 group g, a plot is flagged if

    I_S2 > q99(I_S2)   OR   sigma-hat_e > q99(sigma-hat_e),

where both q99 are computed on the calibration as-observed plots of group g in that outer fold / repeat (upper tail only).
Direction: wetter = higher I_S2 (Spearman rho with measured moisture 0.98 to 1.00 within each of the 4 Lobell soils, 0.70
pooled; A3.2 V3, `results/v0.8/a3/analysis/lobfit/20261113_094438/v3_indices.csv`). For the 1,888 test plots, q99 comes from
all 1,876 training plots of group g, with sigma-hat from the same model source as the test plots.

**[DECISION D2: one sigma-hat per plot.]** A calibration plot has one sigma-hat (from the inner model that held it out); a
test input has five (one per inner model). Proposed: the test-side value is the **mean of the 5 inner sigma-hats**. Averaging
narrows the upper tail, so this may flag fewer test-side inputs than a single model would (*unsourced*, expected from
averaging); the training OOF flag rate (A8.5) shows the size of this effect.

**[DECISION D3: the 1,888 test plots.]** The inner models give 15 sigma-hat values per test plot (one per outer fold / repeat),
but rule (a) needs one flag per plot. Proposed: for each outer fold / repeat, compare the mean of its 5 inner sigma-hats with
q99 of the same-source OOF values of the 1,876 training plots in that repeat; a test plot counts as flagged if flagged in **at
least 8 of the 15**. The minimum, median and maximum flag rate over the 15 are reported.

## A8.3 Intervals

The reference method (Mondrian normalised CV+ by S2 group, model B), unchanged. A7b is reported alongside, descriptive.

## A8.4 Rule, per cell (element x S2 group; 4 cells)

A cell passes if:

- **(a) False alarms.** On the 1,888 test plots, the flag rate's 95% Clopper-Pearson upper bound is <= 0.05. (This allows at
  most 58 of 1,507 full-mask and 10 of 381 one-pixel plots; `feasibility.json`.)
- **(b) Held-out-soil copies.** Coverage of UNFLAGGED copies (pooled over all levels of the held-out soil) has a 95%
  plot-bootstrap CI that contains 0.90 or lies above it, in >= 3 of 4 folds. A fold with fewer than 30 unflagged copies counts
  as a pass and is reported as "fully flagged".
- **(c) K-M copies**, under each of the 4 fold calibration sets: same as (b), >= 3 of 4.

A8 succeeds only if all 4 cells pass; otherwise the pass map is reported, the result is called "partial", and no success is
claimed.

**[DECISION D4: rule (c) is one test, not four.]** The reference calibration does not depend on the held-out soil
([analysis_v10_a7.py:240](../hv2bench/scripts/analysis_v10_a7.py#L240)), and neither do the flag thresholds. Its saved K-M coverage
is identical across the 4 folds in all 4 cells (max - min = 0; `results/v0.13/feasibility/20261121_160551/feasibility.json`). So
">= 3 of 4" can only be 4 of 4 or 0 of 4. Proposed wording: "(c) K-M copies: coverage of unflagged copies, pooled over k1-k4,
has a 95% plot-bootstrap CI that contains 0.90 or lies above it." The verdict is the same; the text no longer implies four
independent checks.

**[DECISION D5: the unit of "30 unflagged copies".]** A copy row is plot x repeat x level, so 30 rows can be as few as 3 plots.
Proposed: at least **30 distinct plots** with an unflagged copy. Bootstrap unit: the plot; its statistic is the mean coverage of
its unflagged copies, and a plot with none is left out of that resample.

**[DECISION D6: a flag that fires often passes (b) and (c) easily.]** Few unflagged copies give a wide CI, which more easily
contains 0.90, and below 30 the fold passes outright. Only (a) limits this. Keep as written (the "always reported" items show
it), or add a minimum share of unflagged copies? No value is proposed here, because any value chosen now would be a new
threshold.

**[DECISION D7: rule (a) is tight in the one-pixel group.]** With the two conditions independent, a flag working exactly as
designed fires on about 1.99% of plots, 7.6 of 381 expected, and would exceed the limit of 10 with probability **0.14**
(binomial; 0.03 at a 1.5% rate, 0.002 at 1%). Sampling error in q99 is not included. Full-mask: 30 expected, limit 58,
probability about 0. So a one-pixel failure of (a) could arise by chance. Keep as written, or change it before registration?

## A8.5 Always reported (not ruled)

Flag rate per level and copy set; unflagged coverage and n per level ("grey zone" = levels where copies are mostly unflagged
and the coverage CI lies below 0.90); interval score vs the reference; over-covered marks (lower CI > 0.95); flag rate on
training OOF plots; the no-flag comparator (A7 reference numbers).

## A8.6 Sensitivity (descriptive)

Thresholds q97.5 and q99.5; I_S2-only and sigma-hat-only flags.

## A8.7 Bootstrap

A3 settings: 2,000 resamples, `default_rng(130000)`, plots drawn within S2 group
([analysis_v08_a3b.py:1255](../hv2bench/scripts/analysis_v08_a3b.py#L1255), :1276-1277). 95% percentile interval (2.5, 97.5): one
primary method, no Bonferroni.

## A8.8 Limits to state

- The copies are simulated, so (b) and (c) test detection of simulated moisture. (a) is the only fully real-data check.
- The flag can also fire on unusual dry soils, which (a) measures.
- I_S2 mixes soil type with moisture across plots (pooled rho 0.70 against 0.98 to 1.00 within soils), so a high I_S2 does not
  show that a real plot is wet.
- **Information seen before registration.** The v0.12 tables already show the share of copies above a real 1-99% range, using
  a different range (train + test pooled, not per calibration set). The likely flag rate on copies was therefore partly known
  when this rule was written. Coverage of unflagged copies has not been seen.
- The test plots enter rule (a) through their inputs only. Their labels are not public and are not used.

## Decisions needed

| ID | Question | Proposed |
|---|---|---|
| D1 | Date of the professor's agreement | user to supply |
| D2 | One sigma-hat per test-side input | mean of the 5 inner models |
| D3 | One flag per test plot | flagged in at least 8 of 15 outer fold / repeats |
| D4 | Rule (c) counts one result four times | reword as a single K-M check |
| D5 | Unit of the 30-copy minimum | 30 distinct plots |
| D6 | Frequent flags pass (b) and (c) easily | user's choice; no value proposed |
| D7 | Rule (a) tight for one-pixel (14% chance of failing at the design rate) | user's choice |
