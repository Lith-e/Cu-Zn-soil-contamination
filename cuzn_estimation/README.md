# Estimating soil copper (Cu) and zinc (Zn) from PRISMA and Sentinel-2 spectra (HYPERVIEW2)

This folder is the **complete, minimal code** that estimates soil Cu and Zn (mg/kg) from satellite spectra of the
real HYPERVIEW2 dataset with the project's main model ("model B"). It is about 400 lines of Python in 9 files. It
was extracted from the research repository and **gives identical predictions**: see [Proof](#proof-it-is-the-papers-model).

---

## 1. Result

Model B, grouped cross-validation on the 1,876 labelled plots (5 folds × 3 repeats, as in the paper):

| Element | nMSE (lower is better; 1 = guessing the average) | Paper |
|---|---|---|
| Cu | __CU__ | 0.534 ± 0.032 |
| Zn | __ZN__ | 0.372 ± 0.029 |

In plain words: the model's squared error is about half (Cu) and about a third (Zn) of the error you get by always
guessing the average. Zn is estimated better than Cu. The labels are given in steps of 0.1 mg/kg, and the Cu values
lie in a narrow range (1.6 to 4.3 mg/kg), which limits how well Cu can be predicted.

---

## 2. What each file does, and why it is needed

```
cuzn_estimation/
├── README.md               this statement
├── requirements.txt        the 6 Python packages, exact versions
├── step1_check_data.py     STEP 1: checks the dataset, turns each plot's images into 2 spectra (cached)
├── step2_evaluate.py       STEP 2: measures accuracy by grouped cross-validation   <- the main experiment
├── step3_predict_test.py   STEP 3: trains on all labelled plots, estimates Cu and Zn for the 1,888 test plots
├── cuzn/                   the code the steps use
│   ├── data.py             reads the image files; one PRISMA + one Sentinel-2 spectrum per plot; band lists
│   ├── folds.py            leak-free folds: near-duplicate plots always stay in the same fold
│   ├── model_b.py          THE MODEL: features, feature selection, tuning, ExtraTrees forest
│   ├── metrics.py          nMSE, RMSE, MAE, R², RPIQ
│   └── record.py           saves settings, software versions and the log of every run
└── tools/
    └── compare_with_paper.py   optional proof against the research repository's saved predictions
```

| File | What it does | Why it is needed |
|---|---|---|
| `cuzn/data.py` | Opens each plot's PRISMA image (230 colour bands) and Sentinel-2 image (12 bands) and averages the pixels into one spectrum per plot. PRISMA: all pixels. Sentinel-2: soil pixels only. Defines the 50 PRISMA bands to remove (30 too dark, 44 in water-absorption regions; they overlap). | Models need one row of numbers per plot. Bad bands add noise. |
| `cuzn/folds.py` | Puts plots with identical lab values or identical PRISMA spectra into one group, then splits the groups into 5 folds (fixed seed). | Without it, a near-copy of a test plot could sit in the training data and the accuracy would look too good ("leakage"). |
| `cuzn/model_b.py` | For each element: 20 PCA components of PRISMA + 12 of Sentinel-2 + 8 single PRISMA bands; ranks the features (RFE); picks how many to keep and the tree settings by an inner cross-validation; fits a 5,000-tree ExtraTrees forest. | This is the estimator. It is the HYPERVIEW2 competition winner's method, rebuilt so that every choice is made on training data only. |
| `cuzn/metrics.py` | Computes the accuracy numbers. nMSE is the official HYPERVIEW2 measure. | To report and compare results. |
| `cuzn/record.py` | Writes `config.json` (settings), `env.json` (versions), `log.txt` (console) into each output folder. | So any number can be traced to how it was made. |
| `step1_check_data.py` | Checks that all files are there, builds the cache, prints dataset facts (1,876 / 1,888 plots, 1,788 groups). | A quick sanity check before the long run. |
| `step2_evaluate.py` | Trains on 4 folds, predicts the 5th, for all 5 folds × 3 repeats; saves every prediction, per-fold scores and `summary.md`. Resumable. | Gives the accuracy that is reported. The test labels of HYPERVIEW2 are not public, so this is the only fair way to measure accuracy. |
| `step3_predict_test.py` | Trains once on all 1,876 plots and writes `test_predictions.csv` for the 1,888 test plots. | This is the actual estimation for unseen fields. |
| `tools/compare_with_paper.py` | Compares step 2's predictions with the ones saved by the research code. | Shows that this folder is the paper's model, not a re-implementation that only looks similar. |

---

## 3. How it works (one picture)

```
HYPERVIEW2 images ──► data.py: 1 PRISMA spectrum (230) + 1 Sentinel-2 spectrum (12) per plot
                                   │
            folds.py: 1,788 groups → 5 folds × 3 repeats (seed 0)
                                   │   for each fold: train on 4/5, test on 1/5
                                   ▼
   model_b.py (per element, training plots only):
      remove 50 bad PRISMA bands → PCA 20 + S2 PCA 12 + 8 bands → RFE ranking
      → choose k ∈ {24,28,32,36} and tree settings by inner 3-fold CV → ExtraTrees, 5,000 trees
                                   │
                                   ▼
   predictions for the held-out plots (mg/kg) ──► metrics.py ──► summary.md
```

---

## 4. How to run it (Windows, PowerShell)

### 4.1 Once: install

Install Python 3.12 (python.org or `uv`). Then, in this folder:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On the research computer the existing environment also works: replace `.venv\Scripts\python.exe` below by
`..\.venv\Scripts\python.exe`.

### 4.2 The data

Download HYPERVIEW2 (free account on EOTDL, https://www.eotdl.com/, dataset "HYPERVIEW2"; or ask the project
owner). The folder must contain `train\`, `test\` and `train_gt.csv`. Below it is `..\data\HYPERVIEW2`; change the
path if yours is elsewhere. **Do not put the data inside this folder's git repository** (licence).

### 4.3 Run

| Step | Command | Time on the research PC (24 threads) |
|---|---|---|
| 1. Check data | `.venv\Scripts\python.exe step1_check_data.py --data-dir ..\data\HYPERVIEW2` | __T1__ |
| 2a. Demo: one fold | `.venv\Scripts\python.exe step2_evaluate.py --data-dir ..\data\HYPERVIEW2 --max-folds 1` | __T2A__ |
| 2b. Quick 5 folds (approximate) | `.venv\Scripts\python.exe step2_evaluate.py --data-dir ..\data\HYPERVIEW2 --repeats 1 --quick` | __T2B__ |
| 2c. **Full evaluation (paper)** | `.venv\Scripts\python.exe step2_evaluate.py --data-dir ..\data\HYPERVIEW2` | __T2C__ |
| 3. Estimate the test plots | `.venv\Scripts\python.exe step3_predict_test.py --data-dir ..\data\HYPERVIEW2` | __T3__ |

Each run creates `outputs\<step>_<date_time>\`. Open `summary.md` (step 2) or `test_predictions.csv` (step 3).
If a run is stopped (Ctrl+C, power cut), start the same command again with `--out outputs\<that folder>`: finished
folds are kept and skipped.

---

## 5. Showing it to your professor (10–15 minutes)

1. Open this README, section 2: explain the three steps and the five code files.
2. Run step 1 live (seconds): dataset facts and the 1,788 leak-free groups.
3. Open `cuzn/model_b.py`: the 7 steps of the model are listed in its first lines and marked in the code.
4. Run step 2 on one fold (`--max-folds 1`) live, or show a finished full run: `outputs\...\summary.md`.
5. Show the proof (section 6): this code reproduces the paper's saved predictions exactly.
6. Show `test_predictions.csv` from step 3: the estimated Cu and Zn for every test field.

---

## 6. Proof it is the paper's model

On the research computer:

```powershell
..\.venv\Scripts\python.exe tools\compare_with_paper.py --run outputs\<your step-2 folder> --saved "..\results\v0.8\a3\units"
```

__PROOF__

---

## 7. What to upload to GitHub

Upload **exactly the files in the tree in section 2** (README.md, requirements.txt, .gitignore, the three step
files, `cuzn/` with its 6 files, `tools/`). `.gitignore` already blocks `cache/`, `outputs/`, `.venv/` and any data.

```powershell
cd cuzn_estimation
git init
git add README.md requirements.txt .gitignore step1_check_data.py step2_evaluate.py step3_predict_test.py cuzn tools
git commit -m "Cu/Zn estimation with model B on HYPERVIEW2"
# create an EMPTY private repository on github.com (e.g. CuZn-Estimation), then:
git remote add origin https://github.com/<your-user>/CuZn-Estimation.git
git branch -M main
git push -u origin main
```

**Never upload:** the HYPERVIEW2 files, `cache/`, `outputs/` (non-commercial licence, no redistribution).

---

## 8. Where each part comes from in the research repository

| This folder | Research repository (identical computation) |
|---|---|
| `cuzn/data.py` | `hv2bench/hv2bench/data.py`: band lists lines 23–25, `_plot_features` line 28, `load_bundle` line 101 |
| `cuzn/folds.py` | `hv2bench/hv2bench/cv.py`: `make_groups` line 37, `repeated_folds` line 61 |
| `cuzn/model_b.py` | `hv2bench/hv2bench/models_classical.py`: `pick_bands` line 285, `HypeSpectralInFold.fit_transformers` line 379, `design` line 413, `fit_infold` line 426 |
| `cuzn/metrics.py` | `hv2bench/hv2bench/metrics.py` line 9 |
| model B definition, data, folds | `hv2bench/scripts/run_v08_a3.py` line 111 (`HypeSpectralInFold(drop_bands=PRISMA_DROP_AUDIT)`), lines 279–281 |
| paper numbers | `PREREGISTRATION.md` line 1277 (Cu 0.534 ± 0.032, Zn 0.372 ± 0.029) |

The research repository also contains the parts of the study that are **not** in this folder: the uncertainty
intervals (conformal prediction), the simulated wet-soil tests, the 15-model benchmark and the paper figures.

---

## 9. Data and credit

- **HYPERVIEW2**: KP Labs, MI² (Warsaw University of Technology), Poznan University of Technology;
  https://platform.ai4eo.eu/ and https://ai4eo.eu/portfolio/easi-workshop-hyperview2/. Licence: non-commercial use.
  The labels are Mehlich-3 extractable values.
- **Method**: the HYPERVIEW2 winning solution "Hype-Spectral", https://github.com/a-banze/hyperview2_hype-spectral,
  rebuilt with in-fold choices and the band removal of model B.
