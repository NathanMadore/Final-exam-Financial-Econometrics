# Case Study 2: A Currency Factor Model

MATH 60231, Financial Econometrics, HEC Montréal, Fall 2026 (individual work)

This project builds a factor model for currency returns, in four steps:

1. Gather exchange rates for five currency pairs with the same home currency, plus candidate factor data.
2. Run a principal component analysis (PCA) on the currency returns, with a hand-written PCA function (only the eigen-decomposition is built-in).
3. Use the PCA results to choose factors and estimate a factor model by regression.
4. Discuss a real-world application of the model.

The analysis is in the notebook; the discussion is in the report.

## Folder layout

```text
Case-study-2/
├── README.md
├── requirements.txt          Python packages (pinned versions)
├── case_study_2.ipynb        the analysis: every table and figure in the report
├── download_data.py          downloads the public data (FRED, Ken French, Bank of Canada) into data/
├── data/                     exchange rates (WRDS) and factor data
├── output/                   tables and figures saved by the notebook (PNG)
├── docs/
│   └── Currency Factor Model - fall2026.pdf   the assignment (not tracked)
└── report/
    └── Case study - Write-up.docx             the report
```

## Getting the data

The data files in `data/` are included, so the notebook runs as is. They are saved raw, and every transformation is done in the notebook. The exchange rates were downloaded manually from the WRDS website. The other files come from `download_data.py`.

The `data/` folder is the only link between the download script and the notebook (the notebook does not import the script):

```text
download_data.py ──writes──► data/fred_monthly.csv ─┐
                             data/fred_daily.csv    │
                             data/ff_factors.csv    ├──read by──► case_study_2.ipynb
                             data/boc_bcpi.csv      │             (DATA_DIR = Path("data"))
WRDS website (manual) ─────► data/fx_daily.csv ─────┘
```

| File | Source | Content |
| --- | --- | --- |
| `fx_daily.csv` | WRDS, Federal Reserve Bank Reports → Foreign Exchange Rates (H.10), daily, 1998-12-01 to 2025-02-07 (last date available on WRDS) | `dexcaus` (CAD per USD), `dexjpus` (JPY per USD), `dexszus` (CHF per USD), `dexuseu` (USD per EUR, from 1999-01-04), `dexusuk` (USD per GBP). These are the Fed's public H.10 rates, so they can be shared. |
| `fred_monthly.csv` | FRED (OECD MEI, BLS, Eurostat) | Overnight rates (`IRSTCI01xxM156N`) and 3-month rates (`IR3TIB01xxM156N`) for CA, US, EZ, JP, GB, CH; CPI for the same 6 (`xxxCPIALLMINMEI`, `CPIAUCNS`, `CP0000EZ19M086NEST`) |
| `fred_daily.csv` | FRED | WTI crude oil (`DCOILWTICO`), VIX (`VIXCLS`) |
| `ff_factors.csv` | Ken French Data Library | Fama–French 3 factors and the risk-free rate, monthly, % per month |
| `boc_bcpi.csv` | Bank of Canada (Valet API) | Commodity price index (BCPI) in USD, monthly average of daily prices: total (`M.BCPI`), excluding energy (`M.BCNE`), energy (`M.ENER`). Added in Step 3(b). |

To re-download the data (not needed to run the notebook):

- **Exchange rates (WRDS website):** Federal Reserve Bank Reports → Foreign Exchange Rates → Data, daily, 1998-12-01 to the latest date. Series EXCAUS, EXJPUS, EXSZUS, EXUSEU, EXUSUK. Output as CSV, saved as `data/fx_daily.csv`.
- **Public data:** `python download_data.py`

Known gaps:

- **Rates:** the 3-month rate for JP starts in 2002-04 and for CH in 1999-07, which is why the overnight rates are also downloaded (complete for all 6 from 1999). EZ rates end in 2026-01.
- **CPI:** the OECD CPI series stop early: JP in 2021-06, CA and GB in 2025-03, CH in 2025-04. The estimation period (1999–2019) is complete; the test period is not.
- **US gaps:** US CPI is missing for Oct 2025 (not published during the US government shutdown). The US 3-month rate is missing for Apr 2020.

The assignment PDF is course material and is not in this repository. It is not needed to run the code.

## How to run

Requires Python 3.11 or later.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS / Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Open `case_study_2.ipynb` in VS Code (Jupyter extension) or Jupyter, select the `.venv` kernel and run **Restart & Run All**. `requirements.txt` installs `ipykernel` only; to use the browser interface instead of VS Code, also run `pip install notebook`.

Packages (pinned in `requirements.txt`): numpy, pandas, matplotlib, scipy, statsmodels, ipykernel. `download_data.py` needs only pandas and the standard library.

- Run it from the repository root, because the data paths are relative (`data/`).
- Every table and figure is written to `output/` as a PNG, named after its number (for example `Table_2.1_...png`).

## Where each question is answered

| Brief | Notebook section | Tables / figures |
| --- | --- | --- |
| Q1 (a)–(d): data, returns, descriptive statistics | 1 | Tables 1.1–1.2, Figures 1.1–1.3 |
| Q2 (a)–(g): PCA | 2 | Tables 2.1–2.4, Figures 2.1–2.3 |
| Q3 (a)–(e): factor model | 3 | Tables 3.1–3.3 |
| Q4 (a)–(c): application (conceptual, no code) | – | Uses existing tables (2.2, 3.2, 3.3, Figure 2.3) |
| Numbers quoted in the text but not in a table | last cell, "Numbers cited in the text" | Stress-month returns, correlation-based PCA check, rolling PC1 range, lag rule, equity scenario |

Each table and figure in the notebook is followed by a **Result** cell that states the finding and names the report section that uses it.

Dropped (December 1, 2026): Table 1.3 (currency correlations; duplicated by the upper triangle of Table 2.1) and Table 1.4 (currency–factor correlations; Table 2.3 and the regressions do that job). Every remaining table and figure is cited in the report, at its main point only.

The report is a continuous text (introduction, body, conclusion). All tables and figures are in its appendix.

## The brief's discussion questions (Section 6)

Kept here so every item is covered in the report.

1. **Data.** (a) Download currency data for five currency pairs with the same "home" country; make sure the currency data and the factor data are available; determine and justify the sampling period and frequency (a sample large enough for monthly/quarterly macro data). (b) Download factor data from various sources and keep track of the sources (they must be given in the paper). (c) Convert levels to returns. (d) Present and discuss descriptive statistics and time-series graphs of all the data; update them if more data is added later.
2. **PCA** (own function; only the eigenvalue/eigenvector step may be built-in). (a) Conduct the PCA on the currency returns; document how, and any variable transformations. (b) Report the variance-covariance matrix; interpret it: what does it represent, what does it tell you about the returns? (c) Report the eigenvectors and eigenvalues; interpret. (d) Report the PC values; interpret. (e) Report the variances and proportion of variance explained by the PCs; interpret. (f) Report and discuss a scree table and graph. (g) Based on the PCA, what might be the most likely factors? This should lead directly to Q3.
3. **Factor model.** (a) Discuss which factors were included, why, and how they relate to the PCA. (b) If more data is needed, get it and update the graphs/tables. (c) Run regressions testing the factors; show variations on which variables are in the model. (d) Discuss the results: how the model changes when factors are added or removed, and the meaning and interpretation of the loadings. (e) How good is the model? Is there data you wish you had but could not find? How would it help?
4. **Application (conceptual).** Outline and describe at least one real-world application. (a) Who is the model for (end user)? (b) What can you expect to do with it? (c) Realistically, how "good" is it? What are its limitations? How do you assess its "quality"? How generalizable or applicable is it?

Paper: at most 5 pages excluding graphs, tables and references; single-spaced, 12-point Times New Roman, 1-inch margins. The reader has a basic understanding of statistics and finance, so spend space on the more complicated concepts. Graded mostly on synthesis, not code. Submit the PDF on ZoneCours and the GitHub link at the top of the paper (add `r-uben` if private) by Thursday, December 3, 2026, 11:59 pm.

## Data

- **Sample:** February 1999 (first month with a EUR return) to January 2025 (last full month on WRDS): 312 monthly returns for each of the five CAD pairs (USD, EUR, JPY, GBP, CHF).
- **Estimation period:** February 1999 – December 2019, 251 months. All choices (number of PCs, factors, preferred model) are made on this period only.
- **Test period:** January 2020 – January 2025, 61 months, held out and used only to evaluate the models (out-of-sample R², Table 3.3). Why: the brief asks "how good is the model?" (3e, 4c). In-sample fit always rises when factors are added and rewards choices fitted to that same sample. A period never used for any choice gives an honest check that the loadings hold in a new regime (COVID, the 2022 inflation and rate shock). Cost: about 20% of the data. Once the model is chosen, it is re-fitted on the full sample to check the loadings are stable (Table 3.3, Panel B).
- **Frequency:** monthly, to match the macro factors (CPI, policy rates); quarterly would leave about 100 observations, too few for up to 8 regressors.

## Assumptions

### Objective

The model is an **FX risk model for a Canadian investment company**. It is used to measure, attribute and hedge the currency risk of the company's foreign holdings (US, euro area, Japan, UK, Switzerland), not to pick or trade the underlying assets. It *explains* currency returns with factors observed in the same month, as the brief describes a factor model ("explain the returns ... in terms of one or more underlying factors"). It does not forecast exchange rates, since forecasting FX is notoriously hard: random walks are hard to beat (Meese & Rogoff, 1983).

### Data choices (Step 1)

| Choice | Decision | Why |
| --- | --- | --- |
| Home currency | **CAD** | The investor is Canadian, so every return is measured in CAD. |
| Currencies | **USD, EUR, JPY, GBP, CHF** | Main trading partner (USD), Europe (EUR, GBP) and safe havens (JPY, CHF). All five have long, public macro data. |
| Source | WRDS, Federal Reserve FX rates (H.10), daily | Required by the case. H.10 quotes every rate against USD, so the CAD cross rates are built from the USD quotes. |
| Frequency | **Monthly, month-end rates** | Macro factors are monthly at best. Month-end rates are used rather than monthly averages: averaging smooths the series and adds artificial autocorrelation to the returns. |
| Sample | **Feb 1999 – Jan 2025 (312 monthly returns)** | Starts with the euro, so no synthetic pre-euro rate is needed. The first euro quote is 1999-01-04, so there is no Dec 1998 month-end and the first EUR return is Feb 1999. All currencies start in Feb 1999 so the panel is balanced. The WRDS data ends on 2025-02-07 (the latest date available), so Jan 2025 is the last full month. The incomplete Feb 2025 is dropped. |
| Estimation / test split | **Estimate Feb 1999 – Dec 2019 (251 months); test Jan 2020 – Jan 2025 (61 months)** | A model meant for an institution should be validated on data it has not seen. Every choice (factors, number of PCs) is made on the estimation period only. The test period includes COVID and the 2022 rate hikes, so it doubles as a stress test. The test is light: in-sample vs out-of-sample R² per currency and the stability of the PCA (answers Q3(e) and Q4(c)). The final model is then re-estimated on the full sample (Feb 1999 – Jan 2025), since that is the version the company would use; the report notes whether the loadings change. |
| Interest rates | **Overnight rates** (3-month rates downloaded but not used) | The overnight rate tracks the policy rate and is complete for all 6 countries from 1999. The 3-month rate is market-set and includes expected policy moves, so it is closer in theory to what moves FX, but it starts in 2002-04 for JP and 1999-07 for CH, which would shorten the sample or drop JPY. |
| Quote direction | **CAD per 1 unit of foreign currency** | A positive return means the foreign currency rose against CAD, i.e. a gain for the Canadian investor holding it. |
| Return type | **Log returns**, r = Δ ln(CAD per foreign) | Cross rates are exact in logs: ln(CAD/X) = ln(CAD/USD) − ln(X/USD). Log returns also add up over time, have the same size in both directions (CAD/X vs X/CAD), and are more symmetric, which suits PCA and OLS. Their drawback is that they are not the investor's exact P&L and do not add up across currencies. At monthly FX volatility (~2.5–3%) the gap is small: log ≈ simple − r²/2, about 0.03% a month. Simple returns are used only if portfolio P&L is computed. |
| Spot vs excess returns | **Spot returns** | For a risk model, the spot rate is what moves the value of the foreign holdings. The interest differential is the known cost of a hedge, not a risk, and it is small and slow-moving compared with spot volatility (about 3% a month). Using spot returns also lets the differential be a factor, whose loading tests uncovered interest parity. |

### Candidate factors (Step 1)

Organized as in the brief: what moves the home country, the foreign country, and the link between them, plus global risk. All factors are monthly and observed in the same month as the returns (the model explains, it does not forecast).

| Role | Factor | Source | Transformation | Why |
| --- | --- | --- | --- | --- |
| Global risk | Equity market excess return (MKT) | Ken French (Mkt-RF) | Already a return; % → decimal | In risk-off months investors buy safe havens (JPY, CHF, USD) and sell CAD, a risk-sensitive currency. |
| Global risk | VIX | FRED (`VIXCLS`) | Log change of the month-end level | Direct measure of fear; overlaps with MKT, so the regressions test whether it adds anything. |
| Home (Canada) | Oil (WTI) | FRED (`DCOILWTICO`) | Log change of the month-end price | CAD is a commodity currency: oil is Canada's main export and the main CAD-specific driver. |
| Home (Canada) | Non-energy commodities (COM), added in Step 3(b) | Bank of Canada (BCPI excluding energy, `M.BCNE`) | Log change of the monthly index | Canada also exports metals, agricultural and forestry products. The ex-energy index avoids repeating oil. |
| Link | Interest differential, foreign − CA (main: same-month change) | FRED, OECD overnight rates | Change in (i_foreign − i_CA), kept per year (0.01 = 1 percentage point), as rates are quoted | Relative monetary policy: a central bank surprise versus the Bank of Canada moves the currency in the same month. The lagged level (the carry) is a secondary check of uncovered interest parity. |
| Link | Inflation differential, foreign − CA | FRED, CPI (OECD, BLS, Eurostat) | Monthly log change in CPI, foreign − CA | Purchasing power parity: higher inflation tends to weaken a currency. Expected to be weak monthly, but worth reporting. |
| Common FX (Q3) | Dollar factor (average return of the 5 currencies vs CAD) | Built from the FX returns | Equal-weighted average | Standard FX factor (Lustig, Roussanov & Verdelhan, 2011); likely matches PC1, which links the PCA to the regression. |

Not used: SMB and HML (Fama–French size and value) have no economic link to currencies. A developed-markets equity factor would suit a global book better than the US market but needs another download; it is noted as a possible extension.

Gaps, for Q3(e): purely foreign shocks (e.g. Brexit for GBP) stay in the residual, and a carry factor would need a much wider set of currencies.

### PCA choices (Step 2)

| Choice | Decision | Why |
| --- | --- | --- |
| Matrix | **Covariance** (returns demeaned, not standardized) | All five returns are in the same unit (% per month, in CAD) with similar volatility (2.5–3.6%), and the covariance measures risk as the company bears it. |
| Sample | **Estimation period (Feb 1999 – Dec 2019)** | The test period stays unseen. |
| Method | Hand-written: demean, Σ = X′X/(T−1), `np.linalg.eigh` (the only built-in), sort by eigenvalue, sign set so each eigenvector's loadings sum to a positive number | Required by the brief. A positive PC1 then means the foreign currencies rose against CAD. |
| Validation | Algebra checks only: Σλ = trace(Σ), VΛV′ = Σ, PCs uncorrelated with var(PCₖ) = λₖ | These prove the function is correct; a comparison with a built-in PCA would add nothing. |
| Robustness | Correlation-based PCA (standardized returns) | Keeps the same number of components (last cell of the notebook). |
| Number of PCs | Five rules, reported side by side (see below) | The rules can disagree; the disagreement is part of the discussion. |
| Stability | **Rolling 60-month windows inside the estimation period** (windows ending Jan 2004 – Dec 2019) | Checks whether the PCs keep their shape over time without touching the test sample. |

Rules for the number of PCs:

| Rule | Keep PC k if | Source |
| --- | --- | --- |
| Scree test | It comes before the elbow of the scree plot | Cattell (1966) |
| Kaiser (average eigenvalue) | λₖ > average λ (covariance version of "λ > 1"); Jolliffe's looser variant: λₖ > 0.7 × average | Kaiser (1960); Jolliffe (2002, §6.1) |
| Cumulative variance | It is needed to reach 70–90% of the total variance | Jolliffe (2002, §6.1.1) |
| Broken stick | Its share of variance > (1/p) Σᵢ₌ₖᵖ 1/i, the share expected from a randomly broken stick | Jackson (1993) |
| Parallel analysis | λₖ > 95th percentile of λₖ from data where each currency's returns are shuffled independently (keeps each volatility, removes co-movement) | Horn (1965) |

Not used: information criteria for the number of factors, which are built for large panels (many assets), not five currencies. Benchmark for interpreting the PCs: Lustig, Roussanov & Verdelhan (2011) find a dollar and a carry factor in a PCA of currency portfolios.

PCA points for the discussion:

- **PC1 is partly mechanical.** Each return is ln(CAD/USD) + ln(USD/X), so all five share the CAD leg: any Canada-specific shock (oil, Bank of Canada) moves them together. This is the "bilateralness" of the brief and the CAD version of the dollar factor (Lustig et al., 2011; Verdelhan, 2018). A reader could expect PC1 without running the PCA.
- **PC2 is not a clean carry factor.** It isolates JPY and moves with risk-off, but CHF (also low-rate) sides with Europe; a proper carry factor needs many currencies sorted by interest rate.
- **What the PCA is for here:** confirming a structure rather than discovering one. It counts the independent sources of FX risk (about one and a half), shows where one factor is not enough (USD, GBP), and motivates the regression. Limits: 5 series (at most 5 PCs, rough stopping rules), statistical rather than economic PCs, PC2 unstable, covariance gives JPY the most weight.

### What the commodity factor (COM) shows, for the discussion

- **Expected sign:** when non-energy commodity prices rise, CAD strengthens, so the foreign currencies fall against it (correlation of COM with PC1: −0.21, Table 2.3).
- **Little added value:** COM is not significant at the 5% level for any currency in M2 (Table 3.1, Panel B). Non-energy commodity prices move with world growth and risk appetite, which oil and the market already capture; monthly averaging also blurs its timing against month-end FX (AC(1) of 0.335, Table 1.2).
- **Reading:** CAD's commodity exposure is mostly an oil and global-cycle exposure. Getting more data (3b), testing it and finding it redundant is itself a result: the model is not missing an obvious Canadian driver.

### Factor model choices (Step 3)

| Choice | Decision | Why |
| --- | --- | --- |
| Dollar factor | **Leave-one-out DOL**: for each currency, the average return of the *other four* | The plain average contains the currency itself (1/5 weight), so regressing a currency on it is partly regressing it on itself. |
| Standard errors | **Newey-West, 4 lags** | Returns have fat tails and volatility clustering, so the usual standard errors are wrong. 4 lags is the usual rule of thumb for T = 251 (Newey & West, 1987). |
| Collinearity | VIFs reported (Table 3.2); MKT and VIX read together as "global risk" | MKT and VIX overlap, but all VIFs are at most 2.33. |
| Test sample | Used once, for evaluation only: out-of-sample R² with the 1999–2019 loadings; then the chosen model is re-fit on the full sample | Keeps the test period clean. |

| Preferred model | **M4: MKT, VIX, OIL, COM, DID, INF + leave-one-out DOL** (COM and INF kept even though rarely significant) | Best fit in sample (adj. R² 41–58%) and the only model positive out of sample for every currency (25–56%). Read in two layers: DOL is the common CAD factor (≈ PC1), the economic loadings show which observable shocks move each currency beyond it. COM and INF are kept to avoid choosing the model after looking at the data; the report notes they add little. |
| Out-of-sample R² | 1 − SSE / sum of squared deviations from the estimation-period mean | Standard out-of-sample benchmark (Campbell & Thompson, 2008). |

### Factor model results, for the discussion

- **The statistical factor beats the economic ones (Table 3.1).** DOL alone (M1) gives an adjusted R² of 36.3–58.1%; the global factors (M2) reach 37.9% for USD and 28.6% for JPY but stay below 11% for EUR, GBP and CHF. Even the strongest correlation of PC1 with an observable factor, −0.47 with MKT (Table 2.3), leaves most of the common factor unexplained (exchange-rate disconnect).
- **Economic factors matter beyond DOL for USD and JPY** (M1 → M4: +13.8 and +9.3 points), barely for EUR and CHF.
- **Loadings (M4, preferred, Table 3.2):** DOL loads 0.504 (USD) to 1.136 (CHF), all significant at 1%. Beyond DOL, MKT and OIL matter for USD (−0.165, t = −4.63; −0.057), VIX and OIL for JPY (0.033; −0.059), DID for GBP (1.551). The economic loadings are relative to the common factor (e.g. EUR's OIL loading turns positive, 0.030: EUR reacts less to oil than the average currency).
- **Steps (Table 3.1):** COM adds nothing; DID and INF only help GBP; DOL is significant for all five in M4.
- **UIP:** rejected only for GBP (−0.377, p = 0.043; low power). The ID loading has the opposite sign to UIP for EUR, JPY, CHF (forward premium puzzle).
- **Diagnostics (Table 3.2):** no residual autocorrelation at 5% (Ljung-Box p ≥ 0.076); fat-tailed residuals for four currencies (handled by Newey-West); VIFs at most 2.33, so collinearity is not a problem.
- **Out of sample, 2020–2025 (Table 3.3):** M4 reaches 25.2% (USD) to 55.5% (CHF) and is the only model positive for all five. DOL alone fails for USD (0.8%), as CAD and USD moved together against Europe and Japan. The economic models turn negative for JPY and GBP, dominated by events outside the model (Japan's 2022 policy divergence, the UK's 2022 budget crisis); JPY models with INF use only 18 months.
- **Full-sample re-fit (Table 3.3, Panel B):** loadings stable; the oil loadings weaken (USD from −0.06 to −0.03).

### Application (Q4), for the discussion

Conceptual: no new code. The evidence comes from existing tables and figures.

**(a) End user: the risk management team of the Canadian investment company.** It measures, decomposes and reports the currency risk of the foreign holdings and sets the hedging policy. Why risk management is the primary user: the model explains same-month returns and does not forecast, which fits measuring and decomposing risk.

**Secondary user: portfolio managers (investment direction), with conditions.** (i) Allocation and diversification: the loadings show which currency exposures hedge equity risk (JPY: negative MKT, positive VIX), so foreign-market choices and currency tilts can target crisis behaviour, not only expected return. (ii) Translating views: a view on oil or equities becomes a currency position through the loadings (a scenario, not a forecast). (iii) Relative value: a currency's deviation from its factor-implied value (the residual) can be monitored as a reversion candidate; Engel, Mark & West (2015) forecast with such deviations from exchange-rate factors. Caveat: predictive power was not tested here, and the exchange-rate disconnect and the negative out-of-sample fit of the economic models for JPY and GBP argue for using the model to structure views, not to generate trading signals.

**(b) What they can do with it (main uses: risk decomposition and hedging policy).**
- **Decompose FX risk.** Portfolio FX variance = common-factor risk + currency-specific risk. One factor dominates: PC1 explains 64.4% of the variance (Table 2.2) and DOL loads 0.504–1.136 on every currency (Table 3.2). Holding five currencies diversifies little: it is mostly one CAD bet.
- **Set the hedging policy.** With one dominant factor, the decision is mainly *how much* CAD exposure to hedge overall, not which currency. Foreign currencies gain against CAD when equities fall (correlation of the CAD factor with MKT −0.47, Table 2.3), so unhedged FX exposure is a **natural hedge** for foreign equities: an argument for partial rather than full hedging (Campbell, Serfaty-de Medeiros & Viceira, 2010). Strongest for JPY (VIX loading +0.033 in M4, Table 3.2: safe haven).
- **Scenario analysis (one illustration, in Section 3 of the report).** The risk team multiplies a loading by a hypothetical factor shock. With USD's MKT loading of −0.165 (Table 3.2), a 10% equity fall implies USD about +1.65% against CAD, other factors held constant. Caveat: in a real crisis the other factors (VIX, oil, DOL) move too, so a full scenario must shock them jointly.
- **Monitor (one sentence).** Re-estimate regularly; a currency drifting away from the common factor changes the risk mix (USD decoupled after 2020: DOL's out-of-sample R² for USD is 0.8%, Table 3.3).

**(c) How good it is.**
- **Quality is assessed by:** in-sample fit (adj. R² 41.4–57.9% for M4, Table 3.1), out-of-sample fit on a test period never used for choices (25.2–55.5%, Table 3.3), stability of loadings (full-sample re-fit) and PCs (rolling window, Figure 2.3), residual diagnostics (Table 3.2).
- **Good for:** describing and decomposing risk. **Limited for:** scenarios and anything forward-looking.
- **Limitations:** explains, does not forecast (to hedge ahead one needs forecasts or scenarios of the factors); DOL is not an external driver (it is built from the returns); most of the common CAD factor is unexplained by macro factors (exchange-rate disconnect; Obstfeld & Rogoff, 2000), so macro scenarios understate CAD-specific shocks; constant, linear loadings while co-movement rises in crises (PC1 share 49–82% across rolling windows); fat tails (variance-based risk understates extreme months); data limits (see "Limitations to discuss").
- **Generalizability:**

| Other user | Usable as is? | What would need to change |
|---|---|---|
| Pension funds, insurers with foreign assets | Yes, same need | Their own currency weights |
| Corporate treasuries (exporters / importers) | Partly | Cash-flow exposures instead of holdings |
| Traders / tactical allocators | No | Lagged, predictive factors (weak evidence they exist) |
| Non-CAD investors | Structure yes, loadings no | Re-estimate from their home currency |
| Commodity / emerging-market currencies, daily horizons | No | Different drivers (carry, capital controls), higher frequency data |

The structure (a dollar-type factor plus global risk) matches the literature for other home currencies (Lustig, Roussanov & Verdelhan, 2011; Verdelhan, 2018); the loadings themselves are specific to CAD.

### Limitations to discuss in the report

- **Timing mismatch:** FX, oil and VIX are month-end values, but the OECD interest rates and the BCPI are monthly averages, so a move late in the month shows up partly in the next month. Averaging also creates autocorrelation in the changes (COM: AC(1) = 0.33).
- **Cross rates:** the CAD cross rates are built from USD quotes. This is not a real limitation: triangular arbitrage keeps direct and cross rates within the bid-ask spread, and all H.10 rates are taken at the same time (noon, New York).
- **CPI:** not seasonally adjusted (the differential removes only the seasonality common to both countries), and published with a lag of 2 to 6 weeks, so the investor does not know the month's inflation at month-end.

## Key results

Validated with the user (December 1, 2026).

1. **Sample:** Feb 1999 – Jan 2025, 312 months; estimation Feb 1999 – Dec 2019 (251), test Jan 2020 – Jan 2025 (61), held out for evaluation only.
2. **PCA:** one dominant "CAD against everything" factor. PC1 explains 64% of the variance and correlates 0.997 with DOL. PC2 (18%) is JPY against Europe, a risk-off pattern, unstable after 2016. PC3–PC5 (about 18% together) are small contrasts treated as noise: PC3 USD and GBP against CHF; PC4 USD against GBP and JPY; PC5 EUR against CHF.
3. **Macro factors explain little of the common factor:** its strongest correlation with an observable factor is −0.47 with MKT (Table 2.3), and the global factors alone stay below 11% adjusted R² for EUR, GBP and CHF (exchange-rate disconnect).
4. **Preferred model M4 (DOL + economic factors):** adj. R² 41.4–57.9%, out-of-sample R² 25.2–55.5%; the only model positive out of sample for all five currencies.
5. **Loadings that matter:** MKT negative for USD (natural hedge against equity falls); OIL for USD and JPY; VIX for JPY (safe haven); DID for GBP; UIP rejected only for GBP.
6. **Instability:** USD decoupled in 2020–2025 (DOL's out-of-sample R² for USD is 0.8%, Table 3.3); PC1's share ranges from 49% to 82% across rolling windows (Figure 2.3).

### Dated episodes in the data (monthly log returns, % ; + = the foreign currency gains against CAD; printed by the last notebook cell)

| Month | Event | What our data show |
|---|---|---|
| Oct 2008 | Global financial crisis (Lehman collapse in September) | Largest CAD fall in the sample: average of the five +10.4%; JPY +21.3% (its maximum), USD +13.7% (its maximum), CHF +9.5% |
| Jan 2015 | Oil price collapse; Swiss National Bank removes the EUR/CHF floor (Jan 15); Bank of Canada surprise rate cut (Jan 21) | Average +9.0%; CHF +16.7% (its maximum), JPY +11.2%, USD +9.2% |
| Jun 2016 | Brexit referendum (June 23) | GBP −9.95% (its minimum), JPY +6.8% (safe haven) |

### Trade-offs of the main choices (one sentence each in the report)

| # | Choice | Sentence for the report |
|---|---|---|
| 1 | Covariance vs correlation PCA | We use the covariance matrix because all five series are returns in the same units, so higher-variance currencies should weigh more; the correlation-based PCA keeps the same number of components. |
| 2 | Monthly vs daily / quarterly | Monthly data match the macro factors (CPI, policy rates) and give 312 observations; quarterly data would leave about 100, too few for up to 8 regressors. |
| 3 | Estimation / test split | Holding out 2020–2025 costs about 20% of the data but gives an honest test, never used for any choice, of whether the model holds in a new regime. |
| 4 | 1 vs 2 PCs | Kaiser, the broken stick and parallel analysis keep one component, Jolliffe and the 80% rule keep two; we treat PC1 as the factor and PC2 as interpretable but unstable (Figure 2.3). |
| 5 | Overnight vs 3-month rates | Overnight rates track policy most directly and are complete for all six countries from 1999; 3-month rates add term premia and start only in 2002 for Japan. |
| 6 | Same-month vs lagged factors | Same-month factors make the model explanatory rather than predictive, which fits a risk mandate; lagged factors would be needed to forecast, at the cost of a much lower fit. |
| 7 | Leave-one-out DOL vs full average | Each currency's DOL excludes that currency, so it is not regressed partly on itself, which would inflate R² mechanically. |
| 8 | M4 vs M3 | M3 is fully economic and easier to interpret, but M4 adds DOL and is the only model positive out of sample for all five currencies; for risk measurement, fit matters more than interpretability. |
| 9 | Newey-West (4 lags) vs OLS standard errors | Residuals are fat-tailed and may be autocorrelated, so we use Newey-West standard errors with 4 lags (rule of thumb 0.75·T^(1/3) ≈ 4.7). |
| 10 | BCPI excluding energy vs total | We use the BCPI excluding energy so that COM and OIL measure distinct shocks; with the total index they would be near-duplicates with unstable loadings. Each loading is a partial effect (the others held fixed), so the overlap with MKT only costs precision, which the VIFs (≤ 2.33) show is acceptable. |
| 11 | Log vs simple returns | Log returns add up over time and are symmetric between the two sides of a pair (the inverse rate has return −r). |
| 12 | Cross rates vs direct quotes | H.10 quotes against USD; CAD cross rates built from them match direct quotes up to tiny bid-ask differences because of triangular arbitrage. |
| 13 | US vs global equity factor | MKT is the US market (Ken French), a large share of developed-market capitalization and the main driver of global risk appetite; Ken French's Developed Markets factor would suit a global portfolio better and is noted as an extension (expected to change little given the high correlation). |

### Literature confirming the PCA results

- **Verdelhan (2018, *Journal of Finance* 73(1), 375–418):** a dollar factor (the average change of the base currency against all others) and a carry factor account for 18% to 80% of monthly bilateral exchange-rate movements (19%–91% in developed countries). Our PC1 / DOL is the CAD version of this dollar factor. The paper also stresses that these are same-month regressions, so a high R² does not mean exchange rates are predictable, the same point as our model.
- **Lustig, Roussanov & Verdelhan (2011, *Review of Financial Studies* 24(11)):** in a PCA of currency portfolios, the first component is a level ("dollar") factor with equal loadings, the second a carry (slope) factor.
- **Greenaway-McGrevy, Mark, Sul & Wu (2018), "Identifying exchange rate common factors," *International Economic Review* 59(4), 2193–2218:** exchange-rate returns are driven by two common factors, a dollar factor and a euro factor (an earlier version also found Swiss franc and yen factors). This matches our PC1 (base-currency factor) and PC2 (JPY against European currencies).
- **Engel, Mark & West (2015), "Factor model forecasts of exchange rates," *Econometric Reviews* 34(1–2):** take the first 2–3 principal components of exchange rates as the common factors, the same approach as ours.

## References

The report's bibliography (APA), all cited in the final text. Details verified December 1, 2026.

**Data**

- Bank of Canada. (2026). *Bank of Canada commodity price index (BCPI), monthly: total, excluding energy, energy* [Data set; series M.BCPI, M.BCNE, M.ENER]. Valet API. https://www.bankofcanada.ca/rates/price-indexes/bcpi/
- Board of Governors of the Federal Reserve System. (2025). *Foreign exchange rates (H.10), daily* [Data set]. Retrieved from Wharton Research Data Services (WRDS).
- Federal Reserve Bank of St. Louis. (2026). *FRED, Federal Reserve Economic Data* [Data set; OECD Main Economic Indicators interest rates and CPI, BLS CPI-U, Eurostat HICP, WTI crude oil (DCOILWTICO), CBOE VIX (VIXCLS)]. https://fred.stlouisfed.org
- French, K. R. (2026). *Fama/French 3 factors, monthly* [Data set]. Kenneth R. French Data Library. https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

**Course material**

- Sanford, A. (2026). *MATH 60231 Case study II: A currency factor model* [Assignment]. HEC Montréal.

**Methods (PCA and regression)**

- Campbell, J. Y., & Thompson, S. B. (2008). Predicting excess stock returns out of sample: Can anything beat the historical average? *Review of Financial Studies*, 21(4), 1509–1531.
- Cattell, R. B. (1966). The scree test for the number of factors. *Multivariate Behavioral Research*, 1(2), 245–276.
- Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. *Psychometrika*, 30(2), 179–185.
- Jackson, D. A. (1993). Stopping rules in principal components analysis: A comparison of heuristical and statistical approaches. *Ecology*, 74(8), 2204–2214.
- Jolliffe, I. T. (2002). *Principal component analysis* (2nd ed.). Springer.
- Kaiser, H. F. (1960). The application of electronic computers to factor analysis. *Educational and Psychological Measurement*, 20(1), 141–151.
- Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica*, 55(3), 703–708.

**Exchange rates and factor models**

- Campbell, J. Y., Serfaty-de Medeiros, K., & Viceira, L. M. (2010). Global currency hedging. *Journal of Finance*, 65(1), 87–121.
- Engel, C., Mark, N. C., & West, K. D. (2015). Factor model forecasts of exchange rates. *Econometric Reviews*, 34(1–2), 32–55. https://doi.org/10.1080/07474938.2014.944467
- Fama, E. F. (1984). Forward and spot exchange rates. *Journal of Monetary Economics*, 14(3), 319–338. https://doi.org/10.1016/0304-3932(84)90046-1
- Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*, 33(1), 3–56.
- Greenaway-McGrevy, R., Mark, N. C., Sul, D., & Wu, J.-L. (2018). Identifying exchange rate common factors. *International Economic Review*, 59(4), 2193–2218.
- Lustig, H., Roussanov, N., & Verdelhan, A. (2011). Common risk factors in currency markets. *Review of Financial Studies*, 24(11), 3731–3777.
- Meese, R. A., & Rogoff, K. (1983). Empirical exchange rate models of the seventies: Do they fit out of sample? *Journal of International Economics*, 14(1–2), 3–24.
- Obstfeld, M., & Rogoff, K. (2000). The six major puzzles in international macroeconomics: Is there a common cause? *NBER Macroeconomics Annual*, 15, 339–390.
- Verdelhan, A. (2018). The share of systematic variation in bilateral exchange rates. *Journal of Finance*, 73(1), 375–418.

**Events**

- Bank of Japan. (2022, December 20). *Statement on monetary policy*. https://www.boj.or.jp/en/mopo/mpmdeci/state_2022/k221220a.htm
- Electoral Commission. (2016). *Results and turnout at the EU referendum*. https://www.electoralcommission.org.uk/research-reports-and-data/our-reports-and-data-past-elections-and-referendums/results-and-turnout-eu-referendum
- Financial Crisis Inquiry Commission. (2010). *Lehman Brothers chronology and documents*. FRASER, Federal Reserve Bank of St. Louis. https://fraser.stlouisfed.org/files/docs/historical/fct/fcic/fcic_docs_lehman_20100901.pdf
- HM Treasury. (2022, September 23). *The Growth Plan 2022*. GOV.UK. https://www.gov.uk/government/publications/the-growth-plan-2022-documents/the-growth-plan-2022-html
- Swiss National Bank. (2015, January 15). *Swiss National Bank discontinues minimum exchange rate and lowers interest rate to −0.75%* [Press release]. https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115
