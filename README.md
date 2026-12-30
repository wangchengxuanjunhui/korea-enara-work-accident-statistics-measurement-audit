# South Korea e-Nara indicator 1514 work accident statistics measurement audit, 1998-2025

Reproducible measurement audit of the South Korean e-Nara (index.go.kr)
indicator 1514 work accident statistics (산업재해 현황), 1998 to 2025, together
with related official products and two external official benchmarks. The study
audits the published annual table stts_cd 151401 (10 indicators x 28 years, 280
cells), the 2025 annual report, the 2026 second and third quarter cumulative
reports, the indicator 8102 occupational fatality rate, 14 historical annual
and occurrence reports, the ILOSTAT fatal occupational injury indicators and
the ILOSTAT labour force survey employment series.

## Public archive status

This repository was updated on 2026-12-31 for the Journal of Applied Statistics
submission version v1.3 (single-anonymised main manuscript, title "Six
measurement operators for auditing official statistics: application to South
Korea's work accident series, 1998-2025") and its stage-6 submission-readiness
records. The manuscript was submitted to the Journal of Applied Statistics on
2026-12-31 (Submission ID 266688366); see
`docs/submission_status_JAS_2026-12-31.md`. It contains no manuscript copy and
no author-identifying text. Working records that name the author in the local
archive are deposited here as redacted copies, with author identifiers
replaced by neutral placeholders. The earlier v0.5 archive remains available
in git history. Total files: 481 (excluding repo_manifest.json).

## What the study does

- Audits the 28-year series: the overall injury rate was 0.68% in 1998, peaked
  at 0.90% in 2003, reached a low of 0.48% in 2017 and stood at 0.65% in 2025
  (-4.41% over the full period). The accident fatality rate fell from 2.19 to
  0.38 per 10,000 (-82.65%). Deaths went from 2,212 to 2,248 (+1.63%) while
  occupational disease cases rose from 1,838 to 33,825 (+1,740.32%).
- Formalises six measurement operators: rounding consistency (R), rate
  decomposition (D), component closure (C), break direction (B), metric
  divergence (M) and release lag (L), each with an identity, a rounding
  interval rule and stated applicability conditions.
- Checks the 280-cell annual table: 278 cells are numeric and two are blanks
  for 2002. Of 140 year-on-year cells, 138 are printed and 133 are recomputable
  from adjacent levels, of which 132 agree within 0.2 percentage points. The
  2003 death change printed 10.9% against 3.69% from levels (2,605 to 2,701), a
  separation of 7.126 percentage points, 75.9 times the admissible rounding
  bound of 0.0939. Under operator R, 52 of 53 count cells are consistent and
  all 80 two-decimal rate intervals overlap.
- Decomposes the 2024-2025 rate change (0.67% to 0.65%): victims rose 3.05%
  and the insured denominator 6.23%, assigning +3.0531% to the numerator,
  -5.8620% to the denominator and -2.9879% to the net change. With the 2024
  denominator the 2025 rate would have been 0.6869%.
- Quantifies the 2025 closure gap: the 10 industry rows and the six size rows
  each sum to 22,597,776 insured workers, 156,660 (0.69%) below the published
  total of 22,754,436, whereas 2024 closed exactly. With g = 0.6885% and
  1/(1-g) = 1.0069325 the component-sum rate is 0.6511% and its change -2.32%.
- Maps six official definitional breaks. The 2014 and 2015 breaks show no
  positive step, whereas the 2018 injury rate rose 12.50% after the ordinary
  commuting accident exclusion (sign concordance -1).
- Compares indicator 8102 (all occupational deaths per 10,000 insured, 0.99 in
  2025) with the 1514 accident fatality rate (0.38): the exact ratio is
  2.577982 = 1 + 1,376/872 and the printed 2.605 lies in the rounding interval
  [2.5584, 2.6533]. The 1514 narrative page (updated 8 December 2026) lagged
  the third-quarter attachment released 9 December 2026.
- External official benchmarks: ILOSTAT fatal occupational injury indicators
  agree with ten times the 1514 accident fatality rate in 19 of 27 years
  (2007-2025, within 0.05 per 100,000), with eight exceptions in 1999-2006
  differing by 0.62 to 2.43 per 100,000. The LFS employment series gives an
  insured coverage ratio of 36.67% in 1999 and 78.79% in 2025 (+42.11
  percentage points), and an alternative injury rate change of +2.39% against
  the official -2.99% in 2024-2025.
- Uncertainty and robustness: rounding intervals, a break-even denominator of
  22,074,560, ordinary least squares, Newey-West HAC lag three, a moving-block
  residual bootstrap (block length four, 10,000 replications, seed 20261231)
  and a leave-one-year-out jackknife, plus sensitivity checks R1 to R9. Across
  27 starting windows the injury rate change ranges from -27.78% to +35.42%
  with 15 declines, two zero changes and 10 increases. It is a descriptive
  measurement audit of published aggregate tables: it does not estimate
  incidence, test causal effects or validate the series against a gold
  standard.

## Repository layout

- `data/panels/`: 10 harmonised derived panels (CSV), covering the 28-year
  annual panel, the 2025 industry and size panels, the 2026 quarterly panel,
  the 62-item attachment list, the break register, the indicator 8102 external
  panel, the historical annual summary and break steps, and the full-series
  supplementary table.
- `data/stage1/` and `data/stage2/`: feasibility and literature-search records,
  source manifests, analysis plan, data dictionary, results JSON, independent
  verification JSON, number reconciliation and gate logs.
- `data/source_snapshots/`: 34 frozen official source files, including three
  indicator HTML pages, the 2025 annual and 2026 Q2 and Q3 attachments, nine
  historical annual reports, three 2007-2009 archives, the 2002 and 2003
  occurrence reports and derived text extractions.
- `data/benchmark/ilostat_r07/`: six frozen ILOSTAT extracts for the Republic
  of Korea (fatal injury rates and counts, employment by sex and age) and
  their fetch manifest, retrieved 31 December 2026.
- `figures/`: three 600 dpi figures in PNG and TIFF, source CSVs, captions,
  the figure source manifest and the figure verification result.
- `docs/`: 67 records: STROBE checklists for the OEM series (v1 to v5)
  and the JAS series (v1 to v1.3), supplementary tables S1 to S6 (OEM and JAS
  v1 to v1.3), number reconciliation reports (OEM and JAS v1 to v1.3), Gate A
  page-inspection records, Gate B adversarial review records and Gate C check
  record, upgrade notes U1 to U17, revision records, the JAS target-journal
  recommendation and innovation assessment, stage-6 submission-readiness
  records (title page and cover letter verification, submission package
  assembly verification, pre-submission readiness check), the submission
  status record of 2026-12-31, the argument-chain self-check and the AI-use
  record.
- `gates/`: 72 gate outputs: number reconciliation and doc gate records,
  Gate A page-inspection inventory and proof metadata, Gate B metadata, JAS
  check and reconcile results, Gate C summary, selection snapshot, stage-6
  verification results and metadata, and the quality gate report.
- `scripts/`: 249 extraction, verification, figure, reconciliation,
  operator, uncertainty and gate scripts for stages 1-3, including the JAS
  round in `scripts/stage3/retreat_r07/`. Core verifiers that carried author
  tokens in negative assertions are deposited as privacy-clean copies whose
  tokens are constructed at runtime.
- `repo_manifest.json`: byte sizes and SHA-256 hashes of every file in the
  repository (excluding the manifest itself).

## Verification summary

- Stage 2 independent verification: 533 checks, 0 failures; historical reports
  160 checks, 0 failures.
- Deterministic audit script (six operators, uncertainty intervals and
  robustness checks): 203 assertions, 0 failures.
- JAS v1.3 manuscript consistency check: 337 assertions, 0 failures.
- Numeric reconciliation JAS v1.3: 507 assertions, 0 failures.
- STROBE JAS v1.3: 33 items reported, 1 not applicable (item 6b), applicable
  coverage 33/33 = 100%, all items 33/34 = 97.1%.
- Gate A JAS v1.3 proof: 31 pages inspected page by page, 116 checks, 0
  failures; title to Conclusions occupies 20 pages.
- Gate B JAS v1.2 re-review: three independent vendors (DeepSeek, Zhipu GLM,
  ByteDance Seed), all reported no remaining P0 issues; the earlier Gate B v1.1
  round used five independent vendors.
- Gate C JAS v1.3: 12 files checked, 0 failures; quality gate report PASS
  100/100.
- Stage-6 submission readiness: 8 upload items verified, 183 package checks
  passed, redacted readiness record deposited.
- Privacy scan: 0 author-identifying tokens across all repository files.

## Reproduction notes

All values derive from the frozen official files listed in Supplementary Table
S2 and the six ILOSTAT extracts under `data/benchmark/ilostat_r07/`; no value is
imputed. Stage 1 scripts parse the frozen source snapshots, the stage 2 script
`scripts/stage2/build_stage2_kr.py` rebuilds the panels and
`results_stage2.json`, and `scripts/stage2/verify_stage2_kr.py` (533 checks) and
`scripts/stage2/verify_hist_annual_kr.py` (160 checks) re-read them
independently. The JAS round scripts in `scripts/stage3/retreat_r07/` rebuild
the six operators, the external benchmarks, the uncertainty intervals, the
robustness checks R1 to R9, the STROBE checklist, the supplementary tables and
the numeric reconciliation. Python 3 with numpy, matplotlib, Pillow and
python-docx is required for the full pipeline.

## Notes

- This repository contains no manuscript copy and no author-identifying text.
- Redacted copies carry a header line stating that author identifiers were
  replaced by placeholders; the frozen source data and result files are
  unchanged.
- Local-only files not deposited here: manuscript files, title page, cover
  letter, proof DOCX and PDF files, submission package DOCX files, the internal
  submission-system filing form, Gate B prompt and raw reply files, lock-ledger
  scans, the internal rejection record and helper scripts that hold redaction
  literals.
- The indicator 1514 series is an administrative count based on workers'
  compensation approvals, not a true incidence measure; reporting, recognition
  and compensation rules shape the numerator and insurance coverage shapes the
  denominator.
- Indicator 8102 uses all occupational deaths in the numerator, whereas the
  1514 accident fatality rate uses accident deaths only; the two are not
  interchangeable.
- Published counts and rates are reported as published; the audit documents
  disagreements and does not attribute them to a single mechanism.
