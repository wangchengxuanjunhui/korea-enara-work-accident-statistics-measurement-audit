# -*- coding: utf-8 -*-
"""Build Manuscript_en_v1_2_JAS.md from Manuscript_en_v1_1_JAS.md (R-07, Gate B v1.1 -> v1.2 revision).

JAS v1.2 revision implements the Gate B v1.1 adjudicated P1 items A to D and the
accepted P2 items by wording, label and arithmetic-clarity edits only. All numbers,
the U5 self-citation blocks, the U4 abstract conclusion sentence, tables, figures,
references, assumptions and claim strength are preserved. U4 prewritten Conclusions
and Implications are changed only in the two transfer-claim clauses required by
P1 B, recorded explicitly below. The body word count is held at or below v1.1 so
the 20-manuscript-page Gate A layout is unchanged.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
HERE = Path(__file__).resolve().parent
SRC = STAGE3 / "Manuscript_en_v1_1_JAS.md"
OUT = STAGE3 / "Manuscript_en_v1_2_JAS.md"
META = HERE / "build_en_v1_2_JAS_meta.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


src_text = SRC.read_text(encoding="utf-8")
blocks = src_text.split("\n\n")
chk("B-00", "v1.1 source frozen (319 lines, 54,407 bytes, sha aea4b9f6)",
    len(src_text.splitlines()) == 319 and SRC.stat().st_size == 54407
    and sha(SRC).startswith("aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"))

work = list(blocks)


def set_block(idx, text, tag):
    old = work[idx]
    chk(f"E-{tag}-block", f"block {idx} replaced (was {len(old.split())} words)", True,
        old[:50])
    work[idx] = text


def rep(idx, old_s, new_s, tag):
    cur = work[idx]
    n = cur.count(old_s)
    chk(f"E-{tag}", f"block {idx} edit '{old_s[:42]}' occurs once", n == 1, n)
    if n == 1:
        work[idx] = cur.replace(old_s, new_s)


# ---------------------------------------------------------------- full paragraph overrides
set_block(2, "Rates in work accident statistics combine administrative counts and insurance denominators. We formalise a measurement-audit framework with six operators: rounding consistency (R), rate decomposition (D), component closure (C), break direction (B), metric divergence (M) and release lag (L). Applied to South Korea's 1998-2025 work accident series, annual and quarterly reports, indicator 8102 and 14 historical documents, 132 of 133 recomputable changes agree within rounding, while the 2003 death change printed as 10.9% is not reproducible. In 2024-2025 the injury rate fell from 0.67% to 0.65% while victims rose 3.05% and the insured denominator rose 6.23%, assigning +3.05% to the numerator, -5.86% to the denominator and -2.99% to the net change. The 2025 industry and size tables close 0.69% below the published total. External benchmarks show a widening coverage margin and a sign reversal under an employment denominator. The 2025 decline is accounted for by denominator growth while victims increased, the 2025 component sums close 156,660 insured workers below the published total, and a six-operator audit framework with rounding intervals and external benchmarks separates arithmetic consistency from reading choices in the published series.", "abstract")

set_block(5, "Official work accident statistics pair administrative counts shaped by reporting and compensation rules with denominators shaped by insurance coverage. This article formalises a measurement-audit framework with six operators: rounding consistency (R), rate decomposition (D), component closure (C), break direction (B), metric divergence (M) and release lag (L). We apply them to South Korea's indicator 1514 series for 1998-2025, its annual and quarterly reports, indicator 8102 and 14 historical documents. The audit shows that 132 of 133 recomputable cells agree within rounding, that the 2025 injury rate fell while victims rose and the insured denominator grew 6.23%, and that the 2025 component tables sum 156,660 insured workers (0.69%) below the total. External official series benchmark the series; the contribution is a six-operator measurement-audit protocol with explicit identities, rounding intervals and applicability conditions.", "intro1")

set_block(8, "Indicator 1514 sits alongside the annual report with total, industry and size tables, quarterly reports and indicator 8102, which defines an occupational fatality rate on all occupational deaths. Within OpenAlex, Crossref, PubMed and Europe PMC (29 December 2026), we identified no study that audited the 1998-2025 series across them; existing audits often report discrepancies without a common operator set.", "intro4")

rep(7, "and a Thai study used workers' compensation records", "and a Thai study used compensation records", "trim-thai")

set_block(10, "The article asks four questions. First, how internally consistent is the 1514 table, and which cells cannot be reproduced from adjacent levels? Second, what are the numerator and denominator contributions to the 2024-2025 rate change, and do the industry and size components close against published totals? Third, what is the direction of change around documented definitional breaks? Fourth, how do the annual, quarterly and 8102 products agree in definition, level and timing, and how do external series benchmark published levels? We do not estimate incidence, test causal effects or generalise beyond the audited products.", "intro6")

set_block(13, "We audited publicly available aggregate official statistics across sources, with the published table cell as the unit and no individual records. The literature search (29 December 2026) covered OpenAlex, Crossref, PubMed and Europe PMC. We report following STROBE, adapted to aggregate tables. The analysis plan was fixed before the operator calculations: primary outcomes were the ten indicator rows of the 1514 annual table, the documented definitional breaks, the closure of component denominators and the two companion products; rounding half-widths, the 0.2 percentage point tolerance, starting-year windows and checks R1 to R9 were pre-specified. The six operators, external benchmarks and checks R5 to R9 extend an earlier version.", "design")

set_block(15, "We retrieved and froze products on 29 December 2026: the e-Nara indicator 1514 page and annual table (stts_cd=151401) for 1998-2025 (Ministry of Employment and Labor [MOEL], 2026a); the 2025 annual report of 25 June 2026 (MOEL, 2026b); the 2026 second (MOEL, 2026c) and third (MOEL, 2026d) quarter cumulative reports; the indicator 8102 page (MOEL, 2026e); and 14 historical documents (annual reports for 2010, 2013, 2014, 2015, 2017, 2018, 2019, 2021 and 2024, three 2007-2009 files, and the 2002 and 2003 occurrence reports; Korea Workers' Compensation and Welfare Service, 2003, 2004). Supplementary Table S2 lists frozen sources, counts and hashes. Two external series were retrieved on 31 December 2026: the ILOSTAT fatal occupational injury indicators for Korea (INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A; ILOSTAT, 2026) and total employment at ages 15 and above (LFS; indicator EMP_TEMP_SEX_AGE_NB_A, in thousands).", "data")

set_block(17, "The 1514 table has 10 rows: five levels (overall injury rate = victims divided by insured workers times 100; rate for establishments with fewer than 300 workers; accident fatality rate per 10,000 insured workers; deaths; occupational disease cases) and five year-on-year changes. Victims include deaths, and deaths include accident and disease deaths. Ordinary commuting accidents are excluded from injury counts since 1 January 2018. Deaths exclude off-site traffic accidents (except in transport and food or lodging businesses), sports events, violence, deaths more than one year after the accident and ordinary commuting deaths. The accident fatality rate uses accident deaths; indicator 8102 uses all occupational deaths.", "defs")

set_block(20, "We treat each published table as a measurement system with levels x_t, printed changes c_t, components and companion products; six operators summarise its audit properties (Table 1). Let delta_t be the publication half-width of a printed level (0.005 for two-decimal rates, 0.5 for integer counts) and h/2 = 0.05 percentage points for one-decimal changes.", "opening")

# operator R: admissible bound definition (P1 A) and its two values
rep(21, "inf(I_t) - (p_t+h/2)) is the separation in percentage points. R is exact for counts;",
    "inf(I_t) - (p_t+h/2)) is the separation in percentage points. The admissible rounding bound is B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|), c_hat_t the change recomputed from levels; a separation above B_t is incompatible with rounding (0.0939 for the 2003 death cell; at most 0.1178 among the 52 consistent count cells). R is exact for counts;",
    "P1A-admissible")

set_block(26, "The release-lag operator L compares the vintage of a narrative page with the latest dated attachment. It records the narrative update date, attachment release date, periods covered and quarter gap. This version-control check does not treat vintage differences as errors.", "lag")

set_block(30, "We added two external series. The first is the ILOSTAT fatal occupational injury series for the Republic of Korea, indicators INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A, retrieved on 31 December 2026 (ILOSTAT, 2026), which reports administrative-record fatal injuries per 100,000 workers and case counts for 1999 to 2025 with insured persons as the reference group. We compared the published rate with ten times the accident fatality rate printed in indicator 1514. A two-decimal rate per 10,000 has half-width 0.005 per 10,000, or 0.05 per 100,000; a year is consistent when the absolute difference is at most 0.05 per 100,000. We also compared ILOSTAT fatal cases and reference-group workers with national totals and recomputed the rate. The second series is total employment at ages 15 and above (LFS indicator EMP_TEMP_SEX_AGE_NB_A, in thousands; ILOSTAT, 2026). Coverage is insured workers divided by LFS employment; the alternative rate divides the same numerator by LFS employment, and insured-denominator growth is decomposed into employment and coverage growth. LFS employment includes all employed persons, so this rate is a coverage benchmark, not an incidence estimate.", "benchmarks")

# 2.6 uncertainty: P1 D descriptive trend bounds / non-inferential labels
set_block(32, "Uncertainty came from rounding, specification and temporal dependence. Each printed rate is an interval of half-width 0.005 percentage points and counts are integers; ratios combine printed-rate endpoint intervals and exact counts. We computed the break-even denominator at the observed 2025 victim count and the break-even victim count at the observed denominator. For log-linear trends we report the ordinary least squares slope, its 95% t interval (26 degrees of freedom), a Newey-West autocorrelation-consistent interval with Bartlett kernels at lags one to four (lag three primary), a 95% percentile moving-block residual bootstrap with block length four, 10,000 replications and seed 20261231, and a leave-one-year-out jackknife range. These intervals are descriptive trend bounds for temporal variation and serial dependence in a deterministic series; they are non-inferential, not sampling intervals for a population.", "uncertainty")

rep(34, "with rounding intervals and checks them against counts. Each reversal of sign was retained.",
    "with rounding intervals and checks them against counts; sign reversals were retained.", "robust-R9")

set_block(36, "Historical reports examined the 2002 blanks and the 2003 discordant death change against the 1514 levels, and recorded the 25 May 2011 revision and the years around the 2014, 2015 and 2018 rule changes.", "history")

# 3.1 P1 A three clarifications: printed recomputable cells, tolerance grid, 0.0939
set_block(40, "Of 280 cells, 278 were numeric and two were printed blanks: the 2002 accident fatality rate and deaths. Of 140 year-on-year cells, 138 were printed; five 1998 values required 1997 levels outside the table, leaving 133 printed recomputable cells, and 132 agreed within 0.2 percentage points (R5 flags the same cell from 0.05 to 0.50). The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133. Under operator R, 52 of 53 count cells were consistent (admissible bound up to 0.1178) and all 80 rate cells overlapped, with median admissible bound 1.471 and maximum 2.647 around 0.39 per 10,000. The 2003 death change printed 10.9% whereas levels 2,605 (2002) to 2,701 (2003) give 3.69%, a difference of 7.21 percentage points; the level interval [3.646%, 3.724%] and printed interval [10.85%, 10.95%] are separated by 7.126 percentage points, 75.9 times the admissible bound of 0.0939; the interval-overlap rule flags the same cell (R5).", "structure")

rep(42, "gives 11.06%, close to 10.9%.", "gives 11.06%, approximately the printed 10.9%.", "approx-11.06")

rep(49, "At the observed 2025 victim count", "At the 2025 victim count", "break-even")

rep(53, "The gap appeared only in the insured denominator, the same in both classifications. Under operator C, 1/(1-g) = 1.0069325;",
    "The gap appeared only in the insured denominator, in both classifications. Under operator C, g = 156,660/22,754,436 = 0.6885% and 1/(1-g) = 1.0069325;",
    "P1A-gap-g")
rep(53, "while mining and fishing fall more than 90% under this upper bound. For size strata",
    "while mining and fishing fall over 90%. For size strata", "trim-bound")

rep(54, "The 156,660 gap is an amount in the total denominator assigned to neither classification and cannot be equated with the number of platform workers.",
    "The 156,660 gap is assigned to neither classification and cannot be equated with the number of platform workers.", "gap-note")

rep(58, "The 2014 change did not produce a positive step:", "The 2014 change produced no positive step:", "break-2014")
rep(58, "The 2014 report described a combined basis of approved compensation and local labour office investigation forms, whereas the 2015 report described approved compensation alone.",
    "The 2014 report described a combined compensation and local labour office investigation basis; the 2015 report described approved compensation alone.", "break-2014-basis")

rep(59, "The report states that commuting accidents were excluded and no other coverage change, and reports increases across injury types, sizes and regional offices without explanation.",
    "The report states the commuting exclusion with no other coverage change, and reports increases across injury types, sizes and regional offices without explanation.", "break-2018")

# 3.6 P2: reference-worker order (P2-1), ILOSTAT citation and unrounded values (P2-7, Ling P2-1)
rep(62, "The insured denominator covered 36.67% of LFS employment in 1999, 69.08% in 2017, 74.65% in 2024 and 78.79% in 2025 (+42.11 percentage points). Insured workers grew 6.23% in 2024-2025 while LFS employment grew 0.65%, so coverage rose 4.14 percentage points; a log decomposition attributes 0.65 of the 6.04 log percentage points to employment and 5.40 to coverage. At 2024 coverage, insured workers would have been 21,559,241 rather than 22,754,436, an excess of 1,195,195.",
    "The insured denominator covered 36.67% of LFS employment (ILOSTAT, 2026) in 1999, 69.08% in 2017, 74.65% in 2024 and 78.79% in 2025 (+42.11 percentage points; unrounded values). Insured workers grew 6.23% in 2024-2025 while LFS employment grew 0.65%, so coverage rose 4.14 percentage points; a log decomposition attributes 0.65 of the 6.04 log percentage points to employment and 5.40 to coverage. At 2024 coverage, insured workers would have been 21,559,241, an excess of 1,195,195.",
    "coverage")

rep(61, "reference-group workers 22,754,436 and 21,420,560",
    "reference-group workers 21,420,560 and 22,754,436", "workers-order")

rep(64, "Estimates and R5 to R9 outcomes are in Supplementary Table S6.",
    "Supplementary Table S6 gives estimates and R5 to R9 outcomes.", "s6-sentence")

rep(46, "Across all 27 start years ending 2025 (R6)", "Across 27 start years ending 2025 (R6)", "trim-windows")
rep(61, "ILOSTAT publishes the Korean fatal rate and case counts", "ILOSTAT publishes Korean fatal rates and case counts", "trim-ilostat")

rep(70, "its component tables, historical reports and two related products",
    "component tables, historical reports and two related products", "trim-findings")
rep(70, "and the insured population rose 6.23%", "and insured workers rose 6.23%", "trim-findings2")

rep(76, "counted on a net basis across several establishments;", "counted on a net basis across establishments;", "trim-platform")

rep(78, "treat the cell as a hard break, avoid short-term changes and do not interpolate.",
    "treat the cell as a break pending official explanation, avoid short-term changes and do not interpolate.", "break-2003")

# 4.4 P1 B and reading rule 4 (0.0939); the U4 Implications paragraph is changed only in the P1 B clause
rep(80, "The same operators transfer to other administrative series because each operator states",
    "The operators can be applied to other administrative series under the stated conditions because each operator states", "P1B-impl")

rep(81, "Fourth, distinguish count from rounding differences: 132 of 133 cells agree within a maximum admissible bound of 0.1178 percentage points and the single mismatch is separated by 7.126 percentage points, 75.9 times its bound of 0.094.",
    "Fourth, distinguish count from rounding differences: 132 of 133 cells agree and the single mismatch is separated by 7.126 percentage points, 75.9 times its admissible bound of 0.0939, while count-cell bounds are at most 0.1178 percentage points.",
    "P1A-reading4")

work[84] = work[84] + " The 2003 death change remains unresolved."
chk("E-lim-break", "limitations sentence appended for 2003 unresolved break",
    work[84].endswith("The 2003 death change remains unresolved."))

# Conclusions P1 B clause only
rep(86, "that transfer to other official statistical series.",
    "that can be applied to other official statistical series under the stated conditions.", "P1B-concl")

# Declarations: AI disclosure service and purpose (P2-10)
rep(95, "**Use of artificial intelligence** Generative artificial intelligence (DeepSeek Harness) was used for language editing, code assistance and drafting support.",
    "**Use of artificial intelligence** Generative artificial intelligence (DeepSeek Harness, accessed through its model API and local scripting environment) was used for language editing, code assistance and drafting support.",
    "ai-disclosure")

# Tables: Table 1 R row and B row, Table 3 note, Table 4 title and note
rep(120, "against an admissible bound of 0.094", "against an admissible bound of 0.0939", "table1-R")
rep(120, "kappa = sign(s_t0) epsilon", "kappa = sign(s_t0) epsilon (not Cohen's kappa)", "table1-B")
rep(126, "The 156,660 gap may reflect platform workers or other unallocated insured groups, which the footnote does not quantify. The platform-worker note appears in the 2025 report and the 2026 quarterly reports but not in the earlier annual reports in the frozen set.",
    "The 156,660 gap may reflect unallocated insured groups; it is not the number of platform workers, which the footnote does not quantify. The platform-worker note appears only in the 2025 and 2026 quarterly reports.",
    "table3-note")
rep(127, "### Table 4. Trend uncertainty for the five annual series, 1998-2025",
    "### Table 4. Descriptive trend bounds for the five annual series, 1998-2025", "table4-title")
rep(129, "The intervals describe temporal variation and serial dependence in a deterministic published series and are not sampling intervals for a population.",
    "These descriptive trend bounds describe temporal variation and serial dependence in a deterministic published series and are non-inferential; they are not sampling intervals for a population. The HAC/OLS width ratio is 1.39 to 1.60 from unrounded endpoints.",
    "table4-note")

out_text = "\n\n".join(work)
if not out_text.endswith("\n"):
    out_text += "\n"
lines = out_text.splitlines()

# ---------------------------------------------------------------- verification
chk("S-01", "line count unchanged at 319", len(lines) == 319, len(lines))
chk("S-02", "paragraph block count unchanged at 137", len(work) == 137, len(work))

# numeric token list retained (0.094 superseded by 0.0939)
num_tokens = [
    "132 of 133", "7.126", "0.0939", "0.1178", "3.69%", "10.9%", "1.471", "2.647",
    "[3.646%, 3.724%]", "[10.85%, 10.95%]", "1.030531", "1.062271", "0.970121",
    "+3.0531%", "-5.8620%", "-2.9879%", "+3.0075", "-6.0409", "-3.0334", "-0.9914", "1.9914",
    "0.6869%", "22,597,776", "22,754,436", "156,660", "0.69%", "0.6885%", "1.0069325", "0.6511%", "-2.32%",
    "-10.17%", "-5.66%", "+12.50%", "+10.80%", "+13.86%", "-2.69%", "+9.45%",
    "0.9879", "0.3832", "2.577982", "1,376/872", "2.605", "2.5584", "2.6533",
    "2026-12-08", "16 September 2026", "2026-12-09",
    "27 comparison years", "Nineteen of the 27", "0.62 to 2.43", "3.86 and 3.83", "3.861 and 3.832",
    "0.0048", "36.67%", "69.08%", "74.65%", "78.79%", "42.11 percentage points", "4.14 percentage points",
    "6.04", "5.40", "21,559,241", "1,195,195", "0.4975%", "0.5094%", "2.39%", "4.76%",
    "2.882", "3.019", "79.82%", "56.61%", "23.21 percentage points",
    "[-4.44%, -1.50%]", "[-5.06%, 0.00%]", "22,074,560", "151,661", "3.08%", "0.65",
    "[-1.83%, -0.59%]", "[-2.12, -0.30]", "[-2.62, -1.08]", "[-6.57, -5.18]", "[-1.50, -0.10]", "[4.50, 9.54]",
    "[-6.57%, -5.18%]", "1.39 to 1.60", "-1.35% to -1.11%", "-27.78%", "+35.42%",
    "15 windows were negative", "two zero", "10 positive", "-1.41%", "-4.33%", "+1.19%", "+3.17%", "+3.82%",
    "-6.75%", "-3.51%", "0.993115", "1.16%", "3.66%", "6.26%", "-12.02%", "-0.30%", "-15.11%", "-1.14%",
    "[-11.76%, -8.55%]", "[-7.48%, -3.81%]", "[10.31%, 14.74%]", "5.38 percentage points", "5.54",
    "63.20 percentage points", "75.9 times",
]
missing_tokens = [x for x in num_tokens if x not in out_text]
chk("N-01", "check_en numeric token list retained with 0.0939", not missing_tokens, missing_tokens)

v12_required = [
    "The admissible rounding bound is B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|)",
    "0.0939 for the 2003 death cell; at most 0.1178 among the 52 consistent count cells",
    "75.9 times the admissible bound of 0.0939",
    "g = 156,660/22,754,436 = 0.6885%",
    "133 printed recomputable cells",
    "R5 flags the same cell from 0.05 to 0.50",
    "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133",
    "reference-group workers 21,420,560 and 22,754,436",
    "approximately the printed 10.9%",
    "(ILOSTAT, 2026) in 1999",
    "unrounded values",
    "The operators can be applied to other administrative series under the stated conditions because each operator states",
    "that can be applied to other official statistical series under the stated conditions",
    "descriptive trend bounds for temporal variation and serial dependence in a deterministic series; they are non-inferential",
    "### Table 4. Descriptive trend bounds for the five annual series, 1998-2025",
    "These descriptive trend bounds describe temporal variation and serial dependence in a deterministic published series and are non-inferential",
    "The HAC/OLS width ratio is 1.39 to 1.60 from unrounded endpoints",
    "not Cohen's kappa",
    "treat the cell as a break pending official explanation",
    "The 2003 death change remains unresolved",
    "not the number of platform workers",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "model API and local scripting environment",
    "formalises a measurement-audit framework with six operators",
    "six-operator measurement-audit protocol with explicit identities, rounding intervals and applicability conditions",
]
missing_req = [x for x in v12_required if x not in out_text]
chk("G-01", "all 24 Gate B v1.2 required strings present", not missing_req, missing_req)

v12_absent = [
    "admissible bound of 0.094", "maximum 0.05", "close to 10.9%", "hard break",
    "The same operators transfer", "that transfer to other official statistical series",
    "22,754,436 and 21,420,560", "a transferable operator set",
    "measurement audit with six operators", "statistical measurement-audit method",
    "Trend uncertainty for the five annual series",
    "may reflect platform workers or other unallocated insured groups",
    "The intervals describe temporal variation and serial dependence in a deterministic published series",
]
found_absent = [x for x in v12_absent if x in out_text]
chk("G-02", "superseded v1.1 strings absent", not found_absent, found_absent)
chk("G-03", "no 'novel' wording and no overclaim tokens",
    "novel" not in out_text.lower()
    and all(x not in out_text.lower() for x in ["driven by", "reflects", "significant", "due to", "caused by", "led to", "resulted in"]))
chk("G-04", "no em dash, Chinese semicolon or placeholder",
    all(x not in out_text for x in ["—", "；", "——", "TODO", "待补"]))
chk("G-05", "causal wording count 5 and all boundary phrases retained",
    out_text.count("causal") == 5 and all(x in out_text for x in [
        "test causal effects", "do not identify causal effects", "not a causal effect of the rule",
        "no individual records, imputation or causal estimation", "does not infer motives or causal effects"]))

# locked blocks: U5 all verbatim; U4 abstract conclusion verbatim; U4 conclusions and implications
# changed only in the P1 B transfer clauses
u4 = json.loads((STAGE3 / "upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
u5 = json.loads((STAGE3 / "upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
u5_ins = u5["C_placement_and_draft_blocks"]["inserted_sentences"]
u5_missing = [k for k, s in u5_ins.items() if s not in out_text]
chk("L-01", "all 5 U5 locked blocks verbatim", not u5_missing, u5_missing)
chk("L-02", "U4 abstract conclusion sentence verbatim and final",
    u4["prewritten_paragraphs"]["abstract_conclusion"]["text"] in out_text and
    " ".join(out_text.split("## Abstract")[1].split("Keywords:")[0].split()).endswith(
        " ".join(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"].split())))
exp_concl = u4["prewritten_paragraphs"]["conclusions"]["text"].replace(
    "that transfer to other official statistical series.",
    "that can be applied to other official statistical series under the stated conditions.")
exp_impl = u4["prewritten_paragraphs"]["implications"]["text"].replace(
    "The same operators transfer to other administrative series because each operator states",
    "The operators can be applied to other administrative series under the stated conditions because each operator states")
chk("L-03", "U4 conclusions differ only in the P1 B clause", exp_concl in out_text)
chk("L-04", "U4 implications differ only in the P1 B clause", exp_impl in out_text)
chk("L-05", "U4 conclusions and implications changes limited to 2 clauses",
    u4["prewritten_paragraphs"]["conclusions"]["text"] not in out_text
    and u4["prewritten_paragraphs"]["implications"]["text"] not in out_text)

# word counts: hold the 20-page target (v1.1 title..Conclusions = 5,736 words)
m_i = re.search(r"^## 1\. Introduction", out_text, re.M)
m_d = re.search(r"^## Declarations", out_text, re.M)
m_c = re.search(r"^## 5\. Conclusions", out_text, re.M)
body_words = len(out_text[m_i.start():m_d.start()].split())
t2c_words = len(out_text[:m_d.start()].split())
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", out_text, re.S | re.M)
ab_words = len(" ".join(m_ab.group(1).split()).split())
v11_t2c = len(src_text[:re.search(r"^## Declarations", src_text, re.M).start()].split())
chk("W-01", "abstract <= 200 words", 175 <= ab_words <= 200, ab_words)
chk("W-02", "body words held below v1.1 (<= 5,522)", 5400 <= body_words <= 5522, body_words)
chk("W-03", "title..Conclusions words not above v1.1 (<= 5,736) for 20-page limit",
    t2c_words <= v11_t2c, (t2c_words, v11_t2c))
chk("W-04", "line count within 250-320", 250 <= len(lines) <= 320, len(lines))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
OUT.write_text(out_text, encoding="utf-8")
meta = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "unit": "R-07 step 3 v1.2 JAS English manuscript revision (Gate B v1.1 P1 A-D + accepted P2)",
    "source": {"file": SRC.name, "bytes": SRC.stat().st_size, "lines": len(src_text.splitlines()),
               "sha256": sha(SRC)},
    "output": {"file": OUT.name, "bytes": OUT.stat().st_size, "lines": len(lines),
               "chars_lf": len(out_text), "sha256": sha(OUT),
               "abstract_words": ab_words, "body_words": body_words,
               "title_to_conclusions_words": t2c_words, "v11_title_to_conclusions_words": v11_t2c},
    "edited_blocks": [i for i in range(len(blocks)) if work[i] != blocks[i]],
    "u4_changed_clauses": [
        {"paragraph": "conclusions", "old": "that transfer to other official statistical series.", "new": "that can be applied to other official statistical series under the stated conditions."},
        {"paragraph": "implications", "old": "The same operators transfer to other administrative series because each operator states", "new": "The operators can be applied to other administrative series under the stated conditions because each operator states"},
    ],
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta["output"], ensure_ascii=False))
print("status", meta["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
