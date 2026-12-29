# South Korea e-Nara indicator 1514 work accident statistics measurement audit, 1998-2025

Reproducible measurement audit of the South Korean e-Nara (index.go.kr)
indicator 1514 work accident statistics (산업재해 현황), 1998 to 2025. The
study audits the published annual table stts_cd 151401 (10 indicators x 28
years, 280 cells), the 2025 annual report, the 2026 second and third quarter
cumulative reports, the 62-item attachment list, the related e-Nara indicator
8102 occupational fatality rate, and 14 historical annual and occurrence
reports used to check revisions.

## What the study does

- Audits the 28-year series: the overall injury rate (재해율) was 0.68% in
  1998, peaked at 0.90% in 2003, reached a low of 0.48% in 2017 and stood at
  0.65% in 2025 (-4.41% over the full period, +35.42% from 2017 to 2025). The
  accident fatality rate (사고성 사망만인율) fell from 2.19 to 0.38 per 10,000
  (-82.65%). Deaths went from 2,212 to 2,248 (+1.63%) while occupational
  disease cases rose from 1,838 to 33,825 (+1,740.32%).
- Decomposes the 2024-2025 rate change (0.67% to 0.65%): victims rose 3.05%
  and the insured denominator 6.23%, giving a denominator effect of -5.86% and
  a net change of -2.99%. With the 2024 denominator the 2025 rate would have
  been 0.6869%.
- Checks component closure: the 10 industry rows and the six establishment-size
  rows each sum to 22,597,776 insured workers in 2025, 156,660 (0.69%) below
  the published total of 22,754,436, whereas 2024 closed exactly; victim and
  death components close in both years.
- Recomputes the 140 year-on-year cells: 138 carry printed values, five 1998
  cells need 1997 levels outside the table, and 133 can be recomputed from
  adjacent levels. Of these, 132 agree within 0.2 percentage points and one is
  discordant: the 2003 death change printed 10.9% against 3.69% from table
  levels (2,605 to 2,701) and 12.21% on the pre-revision basis (2,605 to
  2,923). Three candidate explanations remain open.
- Maps six official definitional breaks (1998-2001 versus 2002 onward,
  1998-2010 versus 2011 onward, the 2014-07-01 victim basis change, the 2015
  death definition change excluding four categories, the 2018-01-01 exclusion
  of ordinary commuting accidents, and quarterly reports being cumulative).
  The 2014 and 2015 breaks show no positive step in published levels, whereas
  the 2018 injury rate rose 12.50%, opposite to the commuting-accident
  exclusion.
- Compares official products: indicator 8102 reports an all-cause occupational
  fatality rate of 0.99 per 10,000 in 2025 against 0.38 for the 1514 accident
  fatality rate (2.6-fold); the indicator webpage narrative lagged one quarter
  behind the latest third-quarter attachment.
- Reports four sensitivity checks (R1 excluding 2020-2021 from the trend, R2
  three endpoint windows, R3 component-sum denominator sensitivity, R4 external
  product comparisons) and six reading rules. It is a descriptive measurement
  audit of published aggregate tables: it does not estimate incidence, test
  causal effects, or validate the series against a gold standard.

## Repository contents

- `data/panels/`: 10 harmonised derived panels (CSV), covering the
  28-year annual panel, the 2025 industry and size panels, the 2026 quarterly
  panel, the 62-item attachment list, the break register, the indicator 8102
  external panel, the historical annual summary and break steps, and the
  full-series supplementary table.
- `data/stage1/`: feasibility and literature-search records, source manifest,
  method quotations, parse checks and the stage 1 innovation assessment.
- `data/stage2/`: analysis plan, data dictionary, results JSON, independent
  verification JSON, number reconciliation, source manifest, historical
  verification JSON and manifests, and stage 2 gate logs.
- `data/source_snapshots/`: the 34 frozen official source files - three
  indicator HTML pages, the 2025 annual and 2026 Q2 and Q3 attachments, nine
  historical annual reports, three 2007-2009 archives, the 2002 and 2003
  occurrence reports and the derived text extractions.
- `docs/`: STROBE checklists v1 to v5, the supplementary table, the number
  traceability files, innovation assessment, target-journal recommendation,
  the two Gate B adversarial review records and the stage 3 records. Records
  that contain author-identifying text are excluded.
- `figures/`: three 600 dpi figures in PNG and TIFF, source CSVs, captions,
  the figure source manifest and the figure verification result.
- `gates/`: number reconciliation and doc gate records, Gate A page-inspection
  inventory, proof gate record, Gate B metadata and fact checks,
  self-citation metadata, build metadata and the quality gate report.
- `scripts/`: stage 1, stage 2 and stage 3 analysis, verification, figure
  generation and gate scripts (69 Python files). Scripts containing
  author-identifying text are excluded.

## No manuscript copy

This repository contains no manuscript, abstract, cover letter, title page or
preprint text. The manuscript is submitted through the journal peer-review
system and is not deposited here. The submission is anonymised during review
and the repository address appears on the separate title page.

## Data sources

- e-Nara indicator system (index.go.kr). Indicator 1514 work accident status
  (산업재해 현황), indicator page, annual statistical table stts_cd 151401
  covering 1998-2025, and the attachment list, accessed 29 December 2026.
  `https://www.index.go.kr/unify/idx-info.do?idxCd=1514`,
  `https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=151401&idx_cd=1514&freq=Y&period=1998:2025`.
- e-Nara indicator system. Indicator 8102 occupational fatality rate
  (산재사망률), indicator page, accessed 29 December 2026.
  `https://www.index.go.kr/unify/idx-info.do?idxCd=8102`.
- Annual and quarterly work accident reports (2025 annual, 2026 Q2 and Q3)
  and historical annual reports (2010, 2013, 2014, 2015, 2017, 2018, 2019,
  2021 and 2024) downloaded from the indicator 1514 attachment list; 2007-2009
  archives; 2002 and 2003 industrial accident occurrence reports from the
  Korea Workers' Compensation and Welfare Service public archive.

All source files are public aggregate official statistics. Hashes and byte
sizes are recorded in `data/stage1/stage1_kr_source_manifest.json`,
`data/stage2/stage2_kr_source_manifest.json` and
`data/stage2/hist_annual_fetch_manifest.json`. No individual-level data are
included.

## Reproduce

Run the scripts in `scripts/stage1`, `scripts/stage2` and `scripts/stage3` in
order. Stage 1 checks use the frozen sources under
`data/source_snapshots/`. Stage 2 uses `stage2/build_stage2_kr.py` to rebuild
the panels and `results_stage2.json`, `stage2/verify_stage2_kr.py` for the
independent re-read and `stage2/verify_hist_annual_kr.py` for the historical
report checks. Stage 3 scripts rebuild the figures, the number
reconciliation, the doc gates and the manuscript proofs. Python 3 with numpy,
matplotlib, Pillow and python-docx is required for the full pipeline. The
scripts read the frozen source snapshots under `data/source_snapshots/` when
placed in the expected `_cache` folders.

## Notes

- The indicator 1514 series is an administrative count based on workers'
  compensation approvals, not a true incidence measure; reporting, recognition
  and compensation rules shape the numerator and insurance coverage shapes the
  denominator.
- Indicator 8102 uses all occupational deaths in the numerator, whereas the
  1514 accident fatality rate uses accident deaths only; the two are not
  interchangeable.
- Published counts and rates are reported as published; the audit documents
  disagreements and does not attribute them to a single mechanism.
