# Working notes

## The brief

Full text: `sources/MATH60231_Final_Exam_Fall2026_EN.pdf`. Rules are in `status.md`. Per-question requirements:

**P1 Forecasting equity returns (25).** (a) Descriptive stats for the excess return and 12 predictors, full sample; time-series plot of the excess return; discuss [3]. (b) In-sample OLS, Ridge, LASSO, Elastic-Net; 10-fold CV λ (seed); report the λs and a side-by-side coefficient table; discuss shrinkage [7]. (c) Expanding-window one-month-ahead forecasts 2005–2023 (CV λ at each step) plus the historical-mean benchmark; out-of-sample R²; best model; economic and statistical significance [8]. (d) Top 5 months by |OLS − LASSO| forecast; economic environment of each; lesson on regularization [4]. (e) Two limitations specific to this setup [3].

**P2 Risk, volatility, bootstrap (30).** A (a) 1% HS VaR and ES on the last 1,000 days, units, meaning for a risk manager [3]. (b) Bootstrap 95% CIs (5,000 reps, seed) for both; which is more precise and why [4]. (c) Two 500-day sub-periods; compare; do the CIs from (b) help judge the difference [3]. B (a) AR(1)-GARCH(1,1) Gaussian, full sample: estimates, robust SEs, p-values; annualized conditional volatility plot; top 3 episodes vs stress events [4]. (b) Student-t version; LR test (stat, df, p-value); QQ-plot of standardized residuals [4]. (c) AR(1)-GJR-GARCH(1,1,1)-t with `arch`; leverage parameter; AIC/BIC across the three; preferred model [4]. C (a) Expanding-window one-day 1% and 5% VaR, last 500 days, GARCH-t; violation rates; Kupiec tests [4]. (b) Christoffersen test for 1% VaR; level vs clustering [4].

**P3 True / False / Cannot determine (15, 3 each).** (a) PC1 explains 45% → one-factor model adequate? (b) VAR on log prices and dividends, Granger causality dividends → prices: independent information? (c) Predictive regression on d/p, OLS t = 2.4 → significant predictability? (d) GARCH α + β = 0.994 → persistent, unconditional variance finite? (e) DM test fails to reject → LASSO and OLS equivalent?

**P4 Concepts (20).** (a) Forecasting quarterly earnings growth, firm panel, 30 years: AR vs VAR, overfitting, evaluation against a benchmark [5]. (b) "Unit root tests are useless because prices are nonstationary": cointegration role, implications [4]. (c) Latent vs observed factor models; pros/cons; when PCA vs Fama–French [4]. (d) QMLE for GARCH: meaning, why preferred, standard errors [4]. (e) Engle–Granger on log p/d and 10-year returns: two problems and fixes [3].

**P5 AR, VECM, ML (10).** (a) y_t = 0 + 1.5y_{t−1} − 0.6y_{t−2} + e_t: (i) define the series [1.5]; (ii) describe the two graphs (series, ACF), consistent with the equation? [2.5]. (b) LASSO for a binary outcome: selection [0.5], evaluation [0.5], reliability [0.5], interpret the CV MSE vs log(λ) graph [1.5]. (c) VECM for the stock index and the interest rate: intuition and role of the error-correction term [3]. Figures are images in the PDF, pages 6–7: view them directly.

## Course notes index

`sources/FINECON_all_lectures.md` (~57,000 lines, ~800 KB: read by section, never whole). Line numbers of the main headings:

| Part | Line | Sections (line) | Used in |
| --- | --- | --- | --- |
| 0 Course overview | 27 | appendix 632 | |
| 1 Nonparametrics & simulation | 1862 | appendix 3375 | P2 A (HS VaR, bootstrap) |
| 2 Modeling risk | 5388 | quantile models 5461; backtesting 7652; appendix 7731 | P2 A, P2 C (Kupiec, Christoffersen) |
| 3 Machine learning | 10696 | ML 10728; forecasting 11436; overfitting 11871; shrinkage 12877; choosing λ 13983; appendix 14556 | P1, P5 (b), P4 (a) |
| 4 ARs and VARs | 16419 | AR 16625; VAR 18399; Campbell–Shiller 20302; appendix 20949 | P3 (b), P4 (a), P5 (a) |
| 5 Forecast evaluation | 22724 | construction 22804; performance 24103; testing 25053; appendix 26222 | P1 (c), P3 (e), P4 (a) |
| 6 Unit roots & cointegration | 27584 | non-stationarity 27616; integration 28785; unit-root tests 29445; long real rates 30438; VECMs 30530; cointegration 30790; tests 31239; appendix 31892 | P3 (c), P4 (b), P4 (e), P5 (c) |
| 7 Factors & PCs | 33727 | factor models 33757; PCs 34305; Diebold–Li 37034; appendix 37939 | P3 (a), P4 (c) |
| 8 Pricing financial assets | 38899 | CAPM/APT 39254; tests 39561; latent factors 41046; data mining 41947; appendix 42343 | P3 (a), P4 (c) |
| 9 Maximum likelihood | 43179 | examples 43301; MLE 44060; properties 44887; testing 45285; diagnostics 47279; appendix 47693 | P2 B (LR test), P4 (d) |
| 10 GARCH | 48832 | ARCH/GARCH 49424; variations 50194; estimating 50734; forecasting 51220; multivariate 52742; appendix 52944 | P2 B, P2 C, P3 (d), P4 (d) |
| 11 Causality | 54669 | causality 54787; endogeneity 54853; … appendix 56967 | P3 (b) (Granger ≠ causality) |

## Data

[Per problem: source, download date, file, columns used, known gaps.]

### P1: Goyal–Welch monthly predictors

| | |
| --- | --- |
| Source | Amit Goyal's website, https://sites.google.com/view/agoyal145, entry for Goyal, Welch and Zafirov (2024), "A Comprehensive 2022 Look at the Empirical Performance of Equity Premium Prediction", *RFS* 37(11), 3490–3557 |
| Downloaded | 2026-12-16, manually by the user (Google Sheets → File → Download → .xlsx) |
| **File used** | `data/raw/Data2025.xlsx`, link "All data up to 2025, excel format" (GW 2008 + GWZ 2024 data in one file, full-sample version only). Sheets: ReadMe, Monthly, Quarterly, Annual. Monthly: 1,860 rows, 187101–202512, 57 columns |
| Cross-check file | `data/raw/PredictorData2025.xlsx`, link "Updated data (up to 2025)" under Goyal and Welch (2008). Monthly sheet has `Index`, `Rfree`, `CRSP_SPvw` (the names in the brief and the teacher's email) |
| Columns used | `yyyymm`, `ret`, `Rfree`, `d/p`, `d/y`, `e/p`, `b/m`, `ntis`, `tbl`, `lty`, `ltr`, `tms`, `dfy`, `dfr`, `svar` |
| Definitions (ReadMe) | `ret` = CRSP's S&P 500 return incl. dividends; `Rfree` = risk-free return (monthly); `d/p` = d12/price; `d/y` = d12/lag price; `e/p` = e12/price; `tms` = lty − tbl; `dfy` = BAA − AAA; `dfr` = corpr − ltr. Ratios are levels, not logs. `tbl`, `lty` are annual yields |
| Checks (1965–2023) | 708 months, no missing value in any of the 14 columns. `ret` = `CRSP_SPvw` and `price` = `Index` exactly (max abs diff 0.0) |
| Reading | `pd.read_excel(..., sheet_name="Monthly")` needs `openpyxl`; it emits a harmless "Cannot parse header or footer" warning |

### P2: S&P 500 daily (^GSPC)

| | |
| --- | --- |
| Source | Yahoo Finance, ticker ^GSPC, daily, via `yfinance` 1.7.0 (`Ticker.history`, `auto_adjust=False`) |
| Downloaded | 2026-12-16, by the user running `python code/download_gspc.py` (Claude's network downloads are blocked) |
| **File used** | `data/raw/gspc_daily.csv`: 24,857 days, 1927-12-30 to 2026-12-15 (end fixed in the script: `END` exclusive = 2026-12-16). Columns Open, High, Low, Close, Adj Close, Volume |
| Returns | 24,856 daily log returns, 1928-01-03 to 2026-12-15. Last 1,000 days start 2022-12-20; last 500 start 2024-12-17 |
| Checks | No duplicates, no missing values, no non-positive prices. `Adj Close` = `Close` on 100% of days (an index pays no dividends: price returns). Open = High = Low = Close before 1962 (Yahoo has only the close then): no effect on close-to-close returns |
| Known quirks | No Saturday rows, although the NYSE traded on Saturdays until 1952: those Monday returns span two sessions. Zero returns up to 5% of days in the 1940s (prices near 10 with two decimals); near 0% since 1980. Gaps: 1933 bank holiday (12 days; +15.4% on 1933-03-15), September 11, 2001 (7 days), Hurricane Sandy 2012. Largest moves: −22.9% (1987-10-19), +15.4% (1933-03-15), −13.9% (1929-10-28), −12.8% (2020-03-16) |

## Notes

## References
