# Hypotheses and decisions

Each decision: what was chosen, why, and the trade-off. Date every entry (YYYY-MM-DD).

## Mandate and end user

## Hypotheses

| Hypothesis | Source | How tested | Outcome |
| --- | --- | --- | --- |
| | | | |

## Decisions

| Date | Decision | Why | Trade-off |
| --- | --- | --- | --- |
| 2026-12-16 | P1 data file: `Data2025.xlsx` (Monthly sheet), with `PredictorData2025.xlsx` kept as a cross-check | The brief names the GWZ 2022 paper, and this is that paper's data link; it also has the 12 predictors ready-made with Goyal's definitions. The brief's column names (`Index`, `Rfree`) and the email's `CRSP_SPvw` come from the GW 2008 file; the overlapping columns are identical in 1965–2023, so the choice changes no number | Column names differ from the brief (`price` not `Index`, `ret` not `CRSP_SPvw`): state the mapping in the write-up |
| 2026-12-16 | P1 dependent variable: `ret − Rfree` (= `CRSP_SPvw − Rfree`) | `Index`/`price` is a price level: its return excludes dividends, so it is not the total return the brief describes. Over 1965–2023 the price-only return understates the premium by ~2.9%/yr. `Rfree` (monthly return) not `tbl` (annual yield, and itself a predictor) | `ret` is CRSP's value-weighted S&P 500 return, not the CRSP all-stock VW index: state it in the write-up |
| 2026-12-16 | P1 dp, dy, ep in logs (log of the file's d/p, d/y, e/p); the other 9 predictors as given | The brief's names (dp, dy, ep, bm) are the GW (2008) names, where dp, dy, ep are logs and bm a level; matches Campbell–Shiller in the course; logs remove the right skew of the level ratios (d/p skew 0.70 → 0.07) | Departs from the file's level ratios; corr(level, log) ≈ 0.98 for d/p, d/y and 0.94 for e/p, so little information changes |
| 2026-12-16 | P1(a) "full sample" = 1965–2023 (708 months) | The brief's setup applies "throughout this problem"; the stats then describe exactly the data the models use | Excludes 1926–1964 (all 12 predictors exist from 1926-12) and 2024–2025. The drop-missing rule removes 0 rows here: apply it anyway and report it |
| 2026-12-16 | P1(b) OLS with all 12 predictors, minimum-norm least-squares solution (sklearn `LinearRegression`, which solves by `lstsq`) | `tms` = `lty` − `tbl` exactly, so X has rank 11 and OLS has infinitely many solutions with the same fit; the minimum-norm one is the standard choice. Keeping all 12 means the four models use the same information set, so differences in coefficients and forecasts come only from the penalty. Dropping `tms` for OLS alone would mix two changes (penalty and predictor set) | The individual OLS coefficients on tms, lty and tbl are not identified (only their combination is); say so and interpret only identified quantities (fit, forecasts, the other 9 coefficients). Fitted values and forecasts are unaffected by the choice |
| 2026-12-16 | P1(b)–(c) timing: regress r_t on x_{t−1} (one-month-ahead), all within 1965-01 to 2023-12. In-sample targets 1965-02 to 2004-12 (479 obs.); out-of-sample targets 2005-01 to 2023-12 (228) | Predictors must be known before the return they forecast; staying inside the 708-month sample keeps (a) and (b)–(c) consistent | Loses January 1965 as a target (x for 1964-12 exists in the file but is outside the sample) |
| 2026-12-16 | P1(b) λ by 10-fold CV, folds shuffled with seed 2648; predictors standardized inside each fold (Pipeline); λ at the minimum CV MSE; intercept not penalized | The brief asks for a seed, which only matters for shuffled folds. Course (L3, A.17): fit the scaler on the training folds only | Shuffled folds train on the future (course L3 A.24): report the λ from time-ordered expanding folds (sklearn `TimeSeriesSplit`, as in course A.28) as a robustness check |
| 2026-12-16 | P1(b)–(c) CV computed along the whole λ path per fold (Ridge by SVD, LASSO/EN by `lasso_path`/`enet_path`), not with `GridSearchCV` | Same procedure and same folds, ~30× faster: needed for 228 expanding-window steps × 3 models in 1(c) (GridSearchCV: >1 h per run). Verified in the notebook: identical λ to GridSearchCV for all three models (CV MSE gap ≤ 4e-5, solver tolerance) | Custom code instead of a library call; the check cell guards against errors |
| 2026-12-16 | P1(b) Elastic-Net mixing parameter fixed at l1_ratio = 0.5; only λ cross-validated | The brief asks CV for "the penalty parameter λ" only; 0.5 is the equal mix of the ridge and LASSO penalties (course A.21) | Tuning l1_ratio too might fit slightly better in CV, at the cost of a second tuned parameter |
| 2026-12-16 | P1(b) coefficients reported per one standard deviation of each predictor (standardized units), in percent per month | Raw coefficients are in incomparable units (svar ≈ 0.002 vs dp ≈ −3.7); the penalties act on standardized coefficients, so that is the scale on which shrinkage is visible | Not directly in "per unit of predictor" terms |
| 2026-12-16 | P1(c) λ re-chosen at every step with the same seed (2648) and grids as 1(b); historical mean = mean of the same training targets | Same procedure as 1(b) applied in real time; using the same training sample for the mean makes "all slopes zero" forecast exactly the benchmark | Fixed seed means the same fold pattern logic each month; λ still jumps because the CV curve is flat |
| 2026-12-16 | P1(c) significance: Clark–West (main) and MDM (reference), Newey–West with h − 1 = 0 lags | Course L5 A.6: R²_OS > 0 against a nested mean is a Clark–West question; A.17–A.18 for MDM | DM/MDM is biased against the larger model when nested: reported only as a reference |
| 2026-12-16 | P1(c) economic significance: CER gain of a mean-variance investor, γ = 3, weight capped to [0, 1.5], 60-month rolling variance (Campbell and Thompson 2008; Rapach, Strauss and Zhou 2010), plus a decomposition against a constant-weight investor at the same average weight | Course has no economic-significance method; this is the standard one in the literature. The decomposition was added because the raw CER gains were positive despite negative R²_OS: it shows the gain is exposure level and a weak benchmark, not timing | Outside material: needs references (and a verified quote for the Campbell–Thompson 0.5% R² point) in the write-up. γ, cap and window are conventional choices |

## Lessons from the Case Study 2 correction

[To add: the teacher's correction methods and feedback from Case Study 2.]
