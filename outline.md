# Write-up outline (draft 1, 2026-12-01; to be reviewed by the user)

Five sections in the brief's order, about 18 paragraphs, about 2,600 words. Per paragraph: claim → number in text → (Table/Figure) → mechanism → named concept / literature → caveat. `[ ]` = number to read from the saved tables when drafting. T# = trade-off row in the README. All 15 outputs are cited once or twice, at their main point.

Style: see "Writing style" at the end.

## Introduction (≈ ⅓ page)

**P1. Mandate and main finding** (Q4a framing). The model was designed for the risk management of a Canadian investment company's foreign holdings (USD, EUR, JPY, GBP, CHF), the mandate adopted for this analysis. It was deliberately specified to explain same-month returns rather than forecast them, since forecasting exchange rates is notoriously unreliable (Meese & Rogoff, 1983). Preview: one dominant "CAD factor"; economic factors explain a minority of it; the preferred model combines a dollar-type factor with economic factors.

## 1. Data (≈ ¾ page)

**P2. Currencies, sample, frequency, split** (1a, 1c). Five CAD cross rates built from Fed H.10 USD quotes (WRDS), month-end log returns; Feb 1999 – Jan 2025, 312 months; estimation 251 months, test 61 months (2020–2025) used only for evaluation; + = the foreign currency gains against CAD. Trade-offs T2, T3, T11, T12.

**P3. What the returns look like** (1d) → (Figure 1.1, Figure 1.2, Table 1.1). Volatile, fat-tailed, co-moving in crises: SD range `[ ]`, excess kurtosis `[ ]`, Jarque-Bera `[ ]`. Dated episodes: Oct 2008 basket +10.4%, JPY +21.3%; Jan 2015 CHF +16.7% (SNB floor removal; oil collapse; Bank of Canada cut); Jun 2016 GBP −9.95% (Brexit). Mechanism: CAD falls with risk appetite and oil. Caveat: test-period statistics differ `[ ]` (Panel B), a first sign of regime change.

**P4. Candidate factors and sources** (1b, 1d, 3b) → (Table 1.2, Figure 1.3). Home / foreign / link structure from the brief: global risk (MKT, VIX), Canada (OIL, COM = BCPI excluding energy, added in step 3b), link (DID, INF, ID). Sources: Ken French, FRED/OECD, Bank of Canada. Trade-offs T5, T10, T13. Caveats: rates and BCPI are monthly averages (timing mismatch; COM AC(1) = 0.33); Japan's CPI ends in 2021.

## 2. Principal component analysis (≈ 1¼ pages)

**P5. Method and covariance matrix** (2a, 2b) → (Table 2.1). Demeaned returns, covariance matrix (T1), eigen-decomposition (only built-in step), sorting, sign convention, algebra checks. Equation (1): Σ vₖ = λₖ vₖ. Table 2.1: JPY and CHF most volatile `[ ]`; all correlations positive `[range]`. Mechanism: the shared CAD leg moves every pair at once.

**P6. PC1, the CAD factor** (2c, 2e) → (Table 2.2, Table 2.4). 64.4% of variance; all loadings positive (0.35 to 0.56; JPY and CHF largest as the most volatile); 49–76% of each currency's variance. Concept: level / "dollar" factor (Lustig et al., 2011; Verdelhan, 2018; Greenaway-McGrevy et al., 2018). Meaning: five currencies are mostly one bet, little diversification. Caveat: partly mechanical (shared base currency).

**P7. PC2–PC5 and the PC values** (2c, 2d) → (Figure 2.1). PC2 (17.8%): JPY −0.70 and USD −0.25 against EUR, GBP, CHF (+0.35 to +0.44); safe haven / risk-off, not carry (no high-yield currency in the set). PC3–PC5 (≈ 18%): small contrasts treated as noise. Figure 2.1: PC1 spikes in Oct 2008 and Jan 2015.

**P8. How many components** (2e, 2f) → (Figure 2.2, Table 2.2, Figure 2.3). Scree, Kaiser, broken stick and parallel analysis keep 1; Jolliffe and the 80% rule keep 2 (T4). Conclusion: one factor; PC2 interpretable but unstable. Figure 2.3: PC1 share 49–82% across rolling windows; PC2 loadings change after 2016. Caveat: rolling analysis on the estimation period only.

**P9. From components to factors** (2g, 3a) → (Table 2.3). PC1–DOL correlation 0.997; PC1 with MKT, VIX, OIL `[ ]`; PC2 with VIX `[ ]`. PCA only suggests factors: the Fama–French factors are built as long-short portfolios, not taken as PCs (Fama & French, 1993); likewise DOL is built as a leave-one-out average (T7). Motivates DOL for PC1, MKT/VIX/OIL for its economic content, VIX for PC2.

## 3. Factor model (≈ 1½ pages)

**P10. Specification** (3a, 3c). Equation (2): r_i,t = αᵢ + βᵢ′ f_t + ε_i,t. Models M1 DOL; M2 global; M3 M2 + link; M4 M3 + DOL; UIP variant with ID. OLS with Newey-West standard errors, 4 lags (T9). Choices on the estimation period only; out-of-sample R² (Campbell & Thompson, 2008). Trade-off T6.

**P11. Adding and removing factors** (3c, 3d) → (Table 3.1). M1 adj. R² 36–58%; M2 4–38%; link factors help GBP only; COM adds little; M4 41–58%; M1 → M4: USD +14, JPY +9 points. The economic factors explain only 26% of DOL: exchange-rate disconnect (Obstfeld & Rogoff, 2000).

**P12. Loadings** (3d) → (Table 3.2). A loading = % move of the currency for a 1% move in the factor. DOL 0.50 (USD) to 1.14 (CHF); USD MKT −0.165 (t = −4.63) and OIL −0.057 (petro-currency CAD falls with equities); JPY VIX +0.033 (safe haven); GBP DID 1.551, COM 0.123. Caveat: M4 loadings are relative to DOL (EUR's OIL loading turns positive); multiple testing across 5 currencies × 8 factors.

**P13. UIP and diagnostics** (3d). UIP rejected only for GBP (p = 0.043); low power; opposite sign for EUR, JPY, CHF: forward premium puzzle (Fama, 1984). VIF ≤ 2.32; no residual autocorrelation (LB p ≥ 0.076); fat-tailed residuals (JB p ≈ 0 except USD), handled by Newey-West.

**P14. How good; data wished for** (3e) → (Table 3.3). Out of sample: M4 25–56%, the only model positive for all five (T8). DOL breaks for USD (0.8%; correlation with the other four 0.66 → 0.32). Economic models fail for JPY and GBP (Japan's 2022 policy divergence, UK mini-budget). Full-sample re-fit stable; oil loadings weaken. Data wished for and why: market-implied policy expectations / rate surprises; flows and positioning; more currencies (AUD, NOK) for a carry factor; a global equity index; Japan's CPI after 2021.

## 4. Application (≈ 1 page)

**P15. End user and risk decomposition** (4a, 4b). Primary end user, chosen with the mandate: the risk management team. Portfolio FX variance = common + specific; with PC1 at 64% and DOL loading on every currency, the risk is mostly one CAD exposure.

**P15b. Secondary use: investment direction** (4a, 4b). The same model serves portfolio managers, with conditions. (i) Allocation and diversification: the loadings show which currency exposures hedge equity risk (JPY: negative MKT, positive VIX), so the choice of foreign markets or currency tilts can target crisis behaviour, not only expected return. (ii) Translating views: a view on oil or equities becomes a currency position through the loadings (scenario, not forecast). (iii) Relative value: deviations of a currency from its factor-implied value (the residual) can be monitored as candidates for reversion; Engel, Mark & West (2015) use such deviations from exchange-rate factors to forecast. Caveat: the model was not tested for predictive power; the exchange-rate disconnect and the negative out-of-sample fit of the economic models for JPY and GBP argue for using it to structure views, not to generate trading signals.

**P16. Hedging policy and scenarios** (4b). The hedging decision is mainly how much CAD exposure to hedge overall. Natural hedge: MKT loadings negative for all five (M3 −0.13 to −0.25), so foreign currency offsets equity losses; supports partial hedging (Campbell et al., 2010), strongest for JPY. Scenario illustration: USD MKT −0.165 × a −20% equity fall ≈ +3.3% against CAD; caveat: in a crisis the factors move jointly. Monitoring: the 2020–2025 USD decoupling.

**P17. Quality, limitations, generalizability** (4c). Quality assessed by in-sample fit, out-of-sample fit, stability, diagnostics. Good for describing risk; limited for forecasting and CAD-specific shocks. Limits: constant linear loadings while co-movement rises in crises; fat tails; DOL is not an external driver. (Data gaps stay in P14.) Generalizability: pension funds and insurers yes; corporate treasuries partly; non-CAD investors same structure, different loadings; commodity / EM currencies and daily horizons no.

## Conclusion (≈ ¼ page)

**P18.** CAD risk is one dominant factor that macro variables only partly explain; M4 is a good descriptive risk tool, to be re-estimated regularly.

## Writing style (agreed 2026-12-01)

1. Impersonal: never "I", "we", "our". Vary the subject: passive ("The returns were demeaned"), tables/figures ("Table 2.2 shows"), the analysis ("The PCA suggests").
2. Past tense for procedures, present tense for results.
3. Measured confidence: firm conclusions; hedge only where the statistics require ("suggests", "is consistent with"); no intensifiers ("clearly", "very").
4. No contractions, rhetorical questions or bullet lists in the body.
5. Define each technique in one clause at first use; keep it very short for simple concepts.
6. At most two numbered equations: PCA (Σ vₖ = λₖ vₖ) and the factor regression.
7. Explain why (mechanism), not only what.
8. Fixed terms defined once: "CAD factor", "loading", "estimation period", "test period", "the foreign currency gains against CAD".
9. Numbers: shares and returns in % with one decimal; loadings three decimals with stars; p-values three decimals.
10. Tables cited in bold in parentheses, **(Table 2.2)**; literature APA author-date (Verdelhan, 2018).
11. The mandate is simulated as real: never say there is no real client. Do not use "the investment company" as a recurring term for the author; refer to "the end user", "the risk management team", "portfolio managers".
12. Canadian spelling (behaviour, favour, centre, analyze).
14. Use ";" and ":" sparingly; prefer separate sentences.
13. Choices are deliberate: the wording shows that hypotheses, the mandate, the factors, the risk-management focus and every specification were chosen for stated reasons, not stumbled on ("was chosen because", "was specified to", "was deliberately restricted to", "to test the hypothesis that"). Results that were not expected are presented as tests of a stated hypothesis.
