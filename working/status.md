# Status

Last updated: 2026-12-16. **Read this file before any work.**

## Key facts

| | |
| --- | --- |
| Exam | MATH 60231 Final Exam, Fall 2026, Prof. Rubén Fernández-Fuertes. Brief: `sources/MATH60231_Final_Exam_Fall2026_EN.pdf` (7 pages) |
| Due | **Thursday, December 17, 2026, 11:59 pm**, on ZoneCours |
| Deliverables | (1) the write-up (PDF), (2) the code. Missing either one = incomplete submission. The user handles the code submission (upload / GitHub link). |
| Points | P1 Forecasting equity returns 25 · P2 Risk, volatility, bootstrap 30 · P3 True/False/Cannot determine 15 · P4 Concepts 20 · P5 AR, VECM, ML 10 |
| Seeds | **P1: 2648** (last 4 digits of student ID 11382648) · **P2: 428** (birth month × 100 + day) |
| Code | One notebook: `code/final_exam.ipynb` (P1 and P2 only; P3–P5 need no code) |
| Write-up | `report/final_exam_writeup.docx`, Problems 1–5 in order, each part labelled (1(a), 1(b), …), tables and figures **in the text** next to their discussion |

## Rules and constraints

### From the exam instructions

| Area | Rule |
| --- | --- |
| Individual work | Work alone. HEC plagiarism rules apply to both the text and the code. |
| Code | Python only. Must run smoothly and be clearly annotated; it supports the write-up. |
| Resources | Any assigned course resource, online material and GenAI are allowed. Outside material must be referenced. |
| Write-up purpose | Analyze, discuss and interpret. A table without discussion is not an answer. Model: "I present something and discuss it", for someone reading the report. |
| Style | Clear and concise. **Anything written, even if not directly relevant, is graded**, so irrelevant or wrong content costs points. |
| Length | No page or word limit and no length guideline (teacher's email). Write what each part needs. |
| Qualitative problems (P3–P5) | No coding. Concise, precise, analytical. Restating definitions without showing understanding loses marks. |
| P3 format | Answer exactly one of true / false / cannot determine, never a mixed answer. "True" only if always true. For "cannot determine", state exactly what information would resolve it. |
| P1 setup | Goyal–Welch monthly data (Goyal's website, "A Comprehensive 2022 Look…"). 12 predictors: dp, dy, ep, bm, ntis, tbl, lty, ltr, tms, dfy, dfr, svar; drop rows with any missing value. In-sample Jan 1965–Dec 2004; out-of-sample Jan 2005–Dec 2023, expanding window. 10-fold CV for λ. |
| P2 setup | Yahoo Finance ^GSPC, full history of daily adjusted closes, daily log returns, drop the first observation. GJR-GARCH with the `arch` library. Bootstrap 5,000 replications. |

### Teacher's email (Problem 1 dependent variable)

The brief defines the dependent variable as the CRSP value-weighted return minus the T-bill rate and points to the `Index` and `Rfree` columns. In the current Goyal–Welch monthly file, `Index` is the S&P 500 price index, and the CRSP value-weighted return is in a separate column, `CRSP_SPvw`. **Resolving this ambiguity is part of the exercise:** choose, justify, and stay consistent for the rest of the exam. The reasoning is graded, not the choice. Also: no page or word limit.

### Our working rules

1. **No work without "GO".** For big prompts, propose first and ask about missing context. GO holds for one question at a time unless the user says otherwise.
2. **Sources, in order:** (1) course notes `sources/FINECON_all_lectures.md` (used without quotation); (2) online material, quoted and referenced. GenAI (Claude) gets one line in the bibliography; no usage log.
3. **Role: mixed (co-analyst / tutor / reviewer), re-checked at the start of each question.** Explain the reasoning, not only results: the exam is meant to develop the course concepts.
4. **P3–P5 (qualitative): Claude drafts first, the user reviews** (changed 2026-12-16; was: user answers first). Done after the code for P1 and P2.
5. **Model use:** Claude (Opus) does the work by default. Send a task to a cheaper subagent (Haiku for mechanical work, Sonnet for routine code) only when the task is self-contained and large enough that a cold start saves tokens. When in doubt, do it in this session.
6. **Writing:** Canadian English, the tone and style rules in `outline.md`.
7. **Never commit or push to GitHub.** The user does all git commits. **Structured commits:** at each checkpoint (data, each sub-part of P1, each part of P2, at least one per question) Claude stops and gives a ready-to-paste commit message, so the history shows the development.

## Workflow per question (confirmed 2026-12-07)

For each problem, in order P1 → P2 → P3 → P4 → P5:

1. **Prep (with the user):** re-read the question and its sub-parts, list the course-notes sections that apply (index in `notes.md`), and confirm the role and who drafts what. For qualitative problems, the user writes a first answer here.
2. **Define:** objectives, hypotheses, open choices (e.g. the P1 dependent variable), recorded in `decisions.md` with the reasoning.
3. **Data (P1, P2):** download, save raw to `data/`, document source and download date in `notes.md`.
4. **Code (P1, P2):** build one sub-part at a time in the notebook; each output gets a short **Result** cell.
5. **Interpret:** discuss each output (what it shows, why, link to course concepts, caveats); user validates.
6. **Write:** draft that problem's section in the write-up; user edits.
7. **Close:** update this file (progress, next step). The user commits.

Final pass: consistency check across problems, bibliography, code run from scratch, PDF export, README to root.

## Progress

- [x] Folder structure set up from the Case Study 2 template.
- [x] Exam brief and course notes added to `sources/`; restrictions recorded here.
- [x] Workflow confirmed.
- [ ] P1 Forecasting equity returns (25)
  - [x] Data: `Data2025.xlsx` chosen, decisions logged (dependent variable, logs, full sample)
  - [x] 1(a) code: Table 1.1, Figure 1.1, collinearity check, Result cells
  - [x] 1(b) code: Tables 1.2–1.3, Figure 1.2 (paths + CV curves), robustness (time-ordered folds, 30 seeds), Result cells
  - [x] 1(c) code: Table 1.4 (R²_OS, Clark–West, MDM, CER gain), CER decomposition, Figure 1.3 (cumulative SSE difference, LASSO/EN predictors kept), Result cells
  - [x] 1(d) code: Table 1.5 (top-5 |OLS − LASSO| months with drivers and z-scores), environment indicators from the data, concentration stats, Result cell
  - [x] 1(e): two limitations as a Result cell (shuffled-fold CV for λ; crisis-dominated evaluation outside the training range), no code
  - [ ] write-up section
- [ ] P2 Risk, volatility and the bootstrap (30)
  - [x] Data: `code/download_gspc.py` (run by the user), `data/raw/gspc_daily.csv`, 1927-12-30 to 2026-12-15; checks in notes.md; choices logged
  - [x] Part A code: Figure 2.1, Tables 2.1–2.2, Figure 2.2 (iid + block bootstrap), Result cells
  - [x] Part B code: Tables 2.3–2.5, Figures 2.3–2.4 (conditional volatility, QQ plots), LR tests, AIC/BIC, Result cells
  - [x] Part C code: Figure 2.5, Tables 2.6–2.7 (Kupiec, Christoffersen, simulated and permutation p-values), Result cells
  - [ ] write-up section
- [ ] P3 True / False / Cannot determine (15)
- [ ] P4 Concepts (20)
- [ ] P5 AR, VECM and machine learning (10)
- [ ] Final pass and submission

## Next step

User reviews P2 Part C and commits. P1 and P2 code are done (notebook runs clean, about 4–5 min). Next, on GO: P3–P5 drafts by Claude (user reviews), then the write-up (P1, P2 sections from the Result cells), bibliography, final pass.

## Open questions

- Teacher's correction methods from Case Study 2: not found in the template; the user may add them later (placeholder in `decisions.md`).

## Session log

**2026-12-07: setup.**
- Repo restructured from the CS2 template into `report/`, `code/`, `sources/`, `data/`, `working/` (plain lowercase folders, snake_case files).
- Write-up `report/final_exam_writeup.docx` stripped to a template: title page ("Final Exam", `[Submission date]`, GitHub link to this repo), one heading + body paragraph, one numbered equation (1) as a formatting example, one paragraph showing bold exhibit citations, Conclusion, one bibliography entry (Lustig et al., 2011, as APA example), Appendix with two images (CS2 Table 1.1 and Figure 1.1, kept only as format examples; tables/figures go in the text for the exam, so the appendix examples will be replaced). Still to add: one-line Claude reference in the bibliography.
- Notebook `code/final_exam.ipynb`: setup cell + table-formatting functions (`save_table`, `format_table`, `save_output`) only, tested. Paths are relative to `code/`: `DATA_DIR = ../data`, outputs to `../report/tables/` and `../report/figures/`. Figure style code from CS2 was not kept.
- Working files: `outline.md` keeps the paragraph recipe and 14 writing-style rules from CS2; `README.md` is a skeleton (moves to root at the end); `decisions.md`, `notes.md` (brief per sub-part + course-notes index) are set up.
- CS2 brief (`cs2_assignment.pdf`) deleted by the user; old CS2 files deleted from the root.
- Nothing committed by Claude; all changes left unstaged for the user.

**2026-12-16: P1 data and 1(a).**
- Deadline is 2026-12-17: order is P1 code → P2 code → P3–P5 drafts by Claude → write-up.
- Data downloaded manually by the user (network downloads are blocked for Claude: curl and Invoke-WebRequest are denied). Both files in `data/raw/`. `openpyxl` installed; `requirements.txt` completed.
- Found: `tms` = `lty` − `tbl` exactly, so the 12 predictors have rank 11.
- 1(a) built and run: Table 1.1, Figure 1.1 (NBER recessions shaded, source nber.org).
- 1(b): OLS minimum-norm (decided by Claude at the user's request, reasoning logged). Key result: with seed 2648, CV shrinks LASSO/EN to zero and Ridge to the grid edge, i.e. the historical mean; CV curve flat (±3%), λ seed-sensitive. Fast path-based CV replaces GridSearchCV (verified identical). Notebook runs in ~40 s.
- 1(c): all R²_OS negative (OLS −17.4%, Ridge −7.1%, LASSO/EN −8.5%); CW and MDM not significant; CER gains positive but explained by exposure level and a weak benchmark (timing part ≈ 0 or negative). Losses concentrated in 2008–09 and spring 2020 (predictors far outside training range: svar 15 SD, ep −4.6 SD); R²_OS ≈ +2.5–2.9% outside those. LASSO/EN keep 0–10 predictors, unstable; 0 after 2020. Notebook now ~2.5 min.
- 1(d): top 5 = Apr 2009, Oct 2008, Jan 2012, Apr 2020, Aug 2012; LASSO closer in 3. These 5 months = 72% of OLS's excess SSE over LASSO. Table helper now takes `col_weights`.
- 1(e): limitations = shuffled-fold CV for λ (seed-dependent, interpolation not extrapolation) and a crisis-dominated evaluation outside the training range (T-bill below its 1965–2004 minimum in 129 of 228 months). Choice logged in `decisions.md`.
- P2 data downloaded by the user with `code/download_gspc.py` (yfinance; Claude did not run it). P2 choices confirmed by the user (8 points, logged).
- P2 Part A: 1% HS VaR 2.73%, ES 3.73% (last 1,000 days, 2022-12-20 to 2026-12-15). iid CIs VaR [2.02, 3.52], ES [2.79, 4.67]: VaR more precise in absolute terms, similar relative to size; block bootstrap SEs 39% larger. Halves: VaR 1.88 → 3.52, ES 2.29 → 4.57; bootstrap CIs of the difference exclude 0 (block: VaR only just). 9 of 10 tail days in the second half (April 2025, Nov 2026).
- To verify for the write-up: any named event behind April 2025 (tariff announcements) or November 2026 tail days needs a quoted source; NYSE Saturday trading until 1952 (notes.md) needs a source if used.
- P2 Part B: Gaussian α + β = 0.995 (half-life 143 days), robust SEs ~2× non-robust for ω, α, β. Top 3 volatility peaks: 20 Oct 1987 (119%), 7 Nov 1929 (110%), 17 Mar 2020 (106%); 2008 is 6th (88%). t: ν = 5.73, LR = 1,807.1 (df 1, p ≈ 1e-394). QQ: t fits the tail counts, left-skew remains (skew −0.58). GJR-t: γ = 0.113 (t = 12.9), falls add 4.9× the variance of rises; lowest AIC and BIC; preferred. Fits take ~0.3 s, so Part C's 500 refits are cheap.
- To verify for the write-up: sources for the volatility episodes (1929 crash, Black Monday 1987, COVID crash March 2020, Great Depression 1931 and the March 1933 bank holiday, 2008 crisis); leverage-effect explanation (Black 1976) if kept.
- P2 Part C: 1% VaR 9 hits (1.8%), Kupiec p 0.106; 5% VaR 38 hits (7.6%), p 0.013 → VaR too low. Christoffersen 1%: one consecutive pair (3–4 Apr 2025), LR_ind 2.13 (p 0.145; permutation 0.136), LR_cc 4.74 (p 0.094). Answer: level, not clustering; cause = thin left tail of the symmetric t (in-sample 5.95% below its 5% quantile) + GARCH lag + no leverage. Cache dropped (loop ~75 s), user OK.
- To verify for the write-up: event facts used in 1(d) (Lehman bankruptcy Sept 2008, March 2009 market low, COVID policy response March 2020, euro-area crisis / Draghi July 2012) need a quoted source each. Campbell–Thompson (2008) quote on small R² being economically meaningful; full references for Clark–West (2007), Rapach–Strauss–Zhou (2010).

**Tooling notes (for Claude).** The session scratchpad is blocked for file tools: do temporary work in `.tmp/` at the repo root (git-ignored) and delete it after. No `zip` or `pdftoppm` on this machine: zip with Python `zipfile`; `pdftotext` and `pandoc` work. Notebook: no nbconvert; run it with `.tmp/run_nb.py code/final_exam.ipynb` (jupyter_client, executes in place, prints outputs). Docx edits: unpack, run the docx skill's `merge_runs.py`, edit `word/document.xml` with Python, rezip, validate with the skill's `validate.py`.
