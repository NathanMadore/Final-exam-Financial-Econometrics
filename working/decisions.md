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

## Lessons from the Case Study 2 correction

[To add: the teacher's correction methods and feedback from Case Study 2.]
