# Estimating Soil Copper and Zinc from PRISMA and Sentinel-2 under Simulated Soil Moisture Variation

Code, pre-registration and result tables for a study on how far satellite estimates of soil copper (Cu) and
zinc (Zn), and their uncertainty intervals, can be trusted when the soil is wetter than in the training images.

> Manuscript in preparation for *IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing* (JSTARS).

## Main result

A model can attach a "90% sure" interval to each Cu or Zn estimate. On the delivered images those intervals hold.
On simulated wet copies of the same plots their coverage falls, to 0.79 in the worst case for Zn.

![Coverage of 90% intervals under laboratory-derived moisture](docs/paper_report/figures/fig3_v2.png)

## What was done

1. **Benchmark.** 15 model configurations, from linear models to Mamba and evidential networks, on the same grouped
   5-fold × 3-repeat splits. Every data-dependent step is fitted inside the training fold.
2. **Moisture test.** Each plot is "wetted" with the MARMIT water-film model, the Kubelka–Munk model, and the measured
   moisture response of 4 laboratory soils. A supporting test uses 28 further laboratory soils.
3. **Interval audit.** Conformal interval methods are checked for coverage, width and interval score.
4. **Pre-registration.** The main analyses and their rules were fixed in [PREREGISTRATION.md](PREREGISTRATION.md) and
   tagged in git (`prereg-v1` to `prereg-v1-a10`) before they were run. Post-hoc analyses are labelled as such.

## Key results

| Question | Result |
|---|---|
| Data | HYPERVIEW2: 1,876 labelled plots, PRISMA (230 bands) and Sentinel-2 (12 bands) |
| Best configuration | In-fold Hype-Spectral (ExtraTrees), ranked first on all 15 folds |
| Accuracy of the analysis model | R² 0.466 (Cu), 0.629 (Zn) |
| Deep learning | Every deep model scored worse than tuned ExtraTrees |
| Coverage, images as delivered | 0.907–0.914 (target 0.90) |
| Coverage, wet copies | Down to 0.79 (Zn, plots with more than two Sentinel-2 soil pixels) |
| 28 further soils | Drop "partly replicated": seen for Zn, not for Cu |
| Can wet inputs be detected? | A simple index flag misses the under-covered cases. A Mahalanobis detector finds a median 89% of copies at 5 vol% moisture, but 5% to 100% depending on the soil |
| Moisture-aware calibration | Restores coverage to 0.94–0.99 with intervals 1.42–1.70 times wider |
| Are the intervals still useful when wet? | On held-out-soil copies, no method had a better interval score than an interval built from the training labels alone |
| Choosing plots for the laboratory | Testing the 20% most uncertain plots removes 37% (Cu) and 44% (Zn) of the squared log error, against 20% at random |

Coverage and detection figures in the last rows refer to simulated wet copies, not to images of wet fields.
Sources: [verified numbers](docs/paper_report/01_verified_numbers.md), [28-soil test](docs/a9/),
[detector and label-only comparison](docs/a10/A10_report.md).

![Error removed by testing the most uncertain plots](docs/paper_report/figures/fig6.png)

## Repository layout

```
├── hv2bench/
│   ├── hv2bench/          Python package: data loading, CV, models, moisture simulation, conformal intervals, metrics
│   ├── scripts/           experiment runners, analyses, table and figure builders
│   ├── tests/             unit tests
│   ├── tools/             synthetic data generator for a smoke test
│   ├── README.md          benchmark protocol and run order
│   └── FIXES.md           change log of the code
├── scripts/               dataset downloaders, data audits, launchers (one per analysis version)
├── docs/
│   ├── IMPLEMENTATION_REPORT.md   technical description of the code
│   ├── DATA_LICENCES.md           terms of every dataset
│   ├── fold_indices.csv           the exact cross-validation folds
│   ├── a9/, a9prep/, a10/         results of the latest two amendments
│   └── paper_report/              final figures, tables and checked numbers
├── reports/               dataset guide and exploratory data reports
├── runs/RUNS.md           log of every experiment run
└── PREREGISTRATION.md     registered plan, amendments and outcomes
```

Version numbers in script names (`analysis_v08_a3.py` = version 0.8, amendment A3) match the entries in `RUNS.md` and
`PREREGISTRATION.md`. Do not rename these scripts: they import each other, and the records cite them by name.

## Setup

Python 3.12. The pinned environment was made on Windows with an NVIDIA GPU:

```bash
pip install -r requirements.txt
```

`requirements-wsl.txt` is the frozen Linux (WSL2) environment used only for the fast `mamba_ssm` runs. It holds
machine-specific paths and is built by `scripts/wsl_setup.sh`.

Get the data (not included), then follow the run order in [hv2bench/README.md](hv2bench/README.md):

```bash
python scripts/download_hyperview2.py
```

## Tests

Each test file is a script that exits with code 0 when it passes:

```bash
python hv2bench/tests/test_conformal.py
```

- **No data needed:** `test_clip`, `test_conformal`, `test_elements`, `test_epo`, `test_pca_determinism`,
  `test_proxies`, `test_site_shift`, `test_a3_analysis`, `test_a4_shapley`
- **Water optical tables needed** (`data/literature/water_optics/`): `test_simulate`, `test_km`
- **Datasets and saved model outputs needed:** `test_a5`, `test_a6`, `test_a7`, `test_a9`, `test_a10`
- **Linux with CUDA and `mamba_ssm`:** `test_scan_equivalence`

## Data and saved outputs

No dataset, fitted model or full run folder is in this repository. Paths such as `data/…`, `results/…` and
`runs/<timestamp>_…` in the documents point to files kept by the authors. See
[docs/DATA_LICENCES.md](docs/DATA_LICENCES.md) for sources and terms.

## Acknowledgements

Thanks to S. Jacquemoud for access to the Lobell & Asner spectra, and to J. Nalepa and the HYPERVIEW2 organisers for
the dataset.
