# Final Exam: Forecasting, Risk and Volatility in Equity Markets

MATH 60231A, Financial Econometrics, HEC Montréal, Fall 2026 (individual work)

This repository contains the Python code behind the final exam write-up. The write-up itself (Problems 1 to 5) was submitted separately on ZoneCours and is not included here. Problem 1 forecasts monthly U.S. equity excess returns with OLS, Ridge, LASSO and Elastic-Net on the Goyal–Welch predictors (1965–2023). Problem 2 measures the risk of the S&P 500 with historical simulation and the bootstrap, models its volatility with GARCH models (1928–2026) and backtests a GARCH-t Value-at-Risk. Problems 3 to 5 are qualitative and answered in the write-up only, with no code.

## Where to start

| What | Where |
| --- | --- |
| The code for Problems 1 and 2: every table and figure in the write-up | `code/final_exam.ipynb` |
| The tables and figures as images, numbered as in the write-up | `report/tables/`, `report/figures/` |
| The choices made along the way, with reasons | `working/decisions.md` |

## Map of the brief

The write-up column gives the section of the separately submitted write-up that answers each part.

| Brief | Notebook section | Write-up | Tables and figures |
| --- | --- | --- | --- |
| 1(a) Descriptive statistics | 1(a) | 1(a) | Table 1.1, Figure 1.1 |
| 1(b) In-sample OLS, Ridge, LASSO, Elastic-Net | 1(b) | 1(b) | Tables 1.2–1.3, Figure 1.2 |
| 1(c) Out-of-sample forecasts | 1(c) | 1(c) | Table 1.4, Figure 1.3 |
| 1(d) Largest OLS–LASSO gaps | 1(d) | 1(d) | Table 1.5 |
| 1(e) Two limitations | 1(e) (text only) | 1(e) | – |
| 2A Historical-simulation VaR and ES, bootstrap | 2A(a)–(c) | 2A(a)–(c) | Tables 2.1–2.2, Figures 2.1–2.2 |
| 2B GARCH, Student-t, GJR-GARCH | 2B(a)–(c) | 2B(a)–(c) | Tables 2.3–2.5, Figures 2.3–2.4 |
| 2C VaR backtesting (Kupiec, Christoffersen) | 2C(a)–(b) | 2C(a)–(b) | Tables 2.6–2.7, Figure 2.5 |
| Problems 3 to 5 | – | 3, 4, 5 | – |

## Repository layout

```text
Final-exam-Financial-Econometrics/
├── README.md
├── requirements.txt               Python packages (pinned versions)
├── report/
│   ├── tables/                    saved by the notebook (PNG)
│   └── figures/                   saved by the notebook (PNG)
├── code/
│   ├── final_exam.ipynb           the analysis for Problems 1 and 2
│   └── download_gspc.py           downloads the S&P 500 data for Problem 2
├── data/raw/                      raw data, as downloaded
└── working/                       decisions log and working notes
```

## How to run

Requires Python 3.11 or later (built with Python 3.12).

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS / Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Open `code/final_exam.ipynb` in VS Code (Jupyter extension) or Jupyter, select the `.venv` kernel and run **Restart & Run All**. The paths are relative to the `code/` folder (`../data/`, `../report/`). A full run takes about four minutes (221 seconds on the machine used), mostly in the expanding-window loops of 1(c) and 2C. It overwrites the PNG files in `report/tables/` and `report/figures/`.

The random seeds are fixed by the brief: 2648 for Problem 1 and 428 for Problem 2. The data files are included, so no download is needed. If `data/raw/gspc_daily.csv` is missing, run `python code/download_gspc.py` from the repository root. Its end date is fixed, so it returns the same sample.

## Data

| File | Source | Content | Used in |
| --- | --- | --- | --- |
| `data/raw/Data2025.xlsx` | Amit Goyal's website, data for Goyal, Welch and Zafirov (2024), downloaded 2026-12-16 | Monthly returns and predictors (sheet *Monthly*) | Problem 1 |
| `data/raw/PredictorData2025.xlsx` | Amit Goyal's website, updated Goyal and Welch (2008) file, downloaded 2026-12-16 | Same series under the brief's column names | Cross-check only |
| `data/raw/gspc_daily.csv` | Yahoo Finance, ticker ^GSPC, through `yfinance` (`code/download_gspc.py`), downloaded 2026-12-16 | Daily prices, 1927-12-30 to 2026-12-15 | Problem 2 |

## Main choices

The reasons and trade-offs for each choice are in `working/decisions.md`.

| Choice | Why |
| --- | --- |
| Excess return = `ret` − `Rfree` | The brief's `Index` column is a price index, whose return leaves out dividends (about 2.9% a year) |
| dp, dy and ep in logs | As in Goyal and Welch (2008) and the Campbell–Shiller framework of the course |
| OLS by the minimum-norm solution | `tms` = `lty` − `tbl` exactly, so the 12 predictors have rank 11 |
| λ by shuffled 10-fold cross-validation, with time-ordered folds as a check | The brief asks for 10-fold CV with a seed. Shuffled folds train on the future, a limitation discussed in 1(e) |
| Clark–West test and CER gain for 1(c) | The historical mean is nested in each model. The CER gain measures economic significance |
| Percentile bootstrap intervals, with a block bootstrap as a check | The draws are skewed, and the i.i.d. bootstrap ignores volatility clustering |
| Robust (sandwich) standard errors for the GARCH models | Valid under quasi-maximum likelihood if the density is wrong |
| Simulated and permutation p-values for the backtests | Only 5 violations are expected at 1%, so the χ² approximations are rough |

## Key results

**Problem 1.** Cross-validation shrinks LASSO and Elastic-Net to the historical mean in sample. Out of sample (2005–2023), no model beats the historical mean: R²_OS is −17.4% for OLS, −7.1% for Ridge and −8.5% for LASSO and Elastic-Net. The losses come from 2008–09 and 2020, when the predictors left their training range.

**Problem 2.** Over the last 1,000 trading days, the 1% historical-simulation VaR is 2.73% and the ES 3.73%, and tail risk doubled between the two halves of that window. The AR(1)-GJR-GARCH(1,1,1) with Student-t innovations has the lowest AIC and BIC. The GARCH-t VaR is too low: 9 violations of the 1% VaR against 5 expected and 38 of the 5% VaR against 25. The problem is the level of the violations, not their clustering.

## References

See the bibliography of the write-up (submitted separately).
