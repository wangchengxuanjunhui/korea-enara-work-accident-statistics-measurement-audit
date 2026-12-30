# -*- coding: utf-8 -*-
"""Build Manuscript_en_v1_1_JAS.md from Manuscript_en_v1_JAS.md (R-07, U12).

JAS v1.1 revision: compresses the body so the Gate A proof fits the JAS
20-manuscript-page limit and removes the internal pipeline code from section
2.8. All numbers, locked U4/U5 blocks, tables, figures and references stay.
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
SRC = STAGE3 / "Manuscript_en_v1_JAS.md"
OUT = STAGE3 / "Manuscript_en_v1_1_JAS.md"
META = HERE / "build_en_v1_1_JAS_meta.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


src_text = SRC.read_text(encoding="utf-8")
blocks = src_text.split("\n\n")
chk("B-00", "v1 source frozen (319 lines, 65,033 bytes, sha 40fafacb)",
    len(src_text.splitlines()) == 319 and SRC.stat().st_size == 65033
    and sha(SRC).startswith("40fafacb1fc0e6ae0c57d9036795d772"))

NEW = {}

# ---------------------------------------------------------------- Introduction
NEW[2] = (
    "Rates in work accident statistics combine administrative counts and insurance denominators. We formalise a measurement audit with six operators: rounding consistency (R), rate decomposition (D), component closure (C), break direction (B), metric divergence (M) and release lag (L). Applied to South Korea's 1998-2025 work accident series, annual and quarterly reports, indicator 8102 and 14 historical documents, 132 of 133 recomputable changes agree within rounding, while the 2003 death change printed as 10.9% is not reproducible. In 2024-2025 the injury rate fell from 0.67% to 0.65% while victims rose 3.05% and the insured denominator rose 6.23%, assigning +3.05% to the numerator, -5.86% to the denominator and -2.99% to the net change. The 2025 industry and size tables sum 156,660 insured workers (0.69%) below the published total. External benchmarks show a widening coverage margin and a sign reversal under an employment denominator. The 2025 decline is accounted for by denominator growth while victims increased, the 2025 component sums close 156,660 insured workers below the published total, and a six-operator audit framework with rounding intervals and external benchmarks separates arithmetic consistency from reading choices in the published series."
)
NEW[5] = (
    "Official work accident statistics pair administrative counts shaped by reporting and compensation rules with denominators shaped by insurance coverage. This article formalises a measurement audit with six operators: rounding consistency (R), rate decomposition (D), component closure (C), break direction (B), metric divergence (M) and release lag (L). We apply them to South Korea's indicator 1514 series for 1998-2025, its annual and quarterly reports, indicator 8102 and 14 historical documents. The audit shows that 132 of 133 recomputable cells agree within rounding, that the 2025 injury rate fell while victims rose and the insured denominator grew 6.23%, and that the 2025 component tables sum 156,660 insured workers (0.69%) below the published total. External official series benchmark the series; the contribution is a transferable operator set with explicit identities, rounding intervals and applicability."
)
NEW[6] = (
    "In South Korea, indicator 1514 publishes an annual series from 1998 on injury rates, accident fatalities, deaths "
    "and occupational disease cases. Earlier studies described injury patterns (Rhee et al., 2013), forecast the "
    "accident rate (Choi et al., 2016), examined construction injuries (Jung et al., 2023) and evaluated the Serious "
    "Accidents Punishment Act (Park et al., 2026; Lee et al., 2026)."
)
NEW[7] = (
    "That use assumes a stable construct. Administrative counts depend on reporting, recognition and compensation "
    "rules and on who is insured. Swedish capture-recapture work found organisational factors shape reporting "
    "(Orellana et al., 2021) and under-reporting among precarious workers (Kreshpaj et al., 2022). Collie (2024) "
    "examined comparability of occupational fatality data, and a Thai study used workers' compensation records "
    "(Wangupadcha et al., 2026)."
)
NEW[8] = (
    'Indicator 1514 sits alongside the annual report with total, industry and size tables, quarterly reports and indicator 8102, which defines an occupational fatality rate on all occupational deaths. Within OpenAlex, Crossref, PubMed and Europe PMC (29 December 2026), we identified no study that audited the 1998-2025 series across them; existing audits mostly report discrepancies as lists without a transferable operator set.'
)
NEW[10] = (
    'The article asks four questions. First, how internally consistent is the 1514 annual table, and are there cells that cannot be reproduced from adjacent levels? Second, what are the numerator and denominator contributions to the 2024-2025 rate change, and do the industry and size components close against published totals? Third, what is the direction of change around documented definitional breaks? Fourth, how do the annual, quarterly and 8102 products agree in definition, level and timing, and how do external series benchmark published levels? We do not estimate incidence, test causal effects or generalise beyond the audited products.'
)

# ---------------------------------------------------------------- Methods
NEW[13] = (
    'We conducted a cross-source measurement audit of publicly available aggregate official statistics, with the published table cell as the unit of analysis and no individual records. The literature search (29 December 2026) covered OpenAlex, Crossref, PubMed and Europe PMC. We report following STROBE, adapted to aggregate tables. The analysis plan was fixed before the operator calculations: primary outcomes were the ten indicator rows of the 1514 annual table, the documented definitional breaks, the closure of component denominators and the two companion products; rounding half-widths, the 0.2 percentage point tolerance, starting-year windows and checks R1 to R9 were pre-specified. The six operators, external benchmarks and checks R5 to R9 extend an earlier version.'
)
NEW[15] = (
    "We retrieved and froze official products on 29 December 2026: the e-Nara indicator 1514 page and annual table "
    "(stts_cd=151401) for 1998-2025 (Ministry of Employment and Labor [MOEL], 2026a); the 2025 annual report of 25 "
    "June 2026 (MOEL, 2026b); the 2026 second (MOEL, 2026c) and third (MOEL, 2026d) quarter cumulative reports; the "
    "indicator 8102 page (MOEL, 2026e); and 14 historical documents (annual reports for 2010, 2013, 2014, 2015, "
    "2017, 2018, 2019, 2021 and 2024, three 2007-2009 files, and the 2002 and 2003 occurrence reports; Korea Workers' "
    "Compensation and Welfare Service, 2003, 2004). Supplementary Table S2 lists frozen sources, counts and hashes. "
    "Two external official series were retrieved on 31 December 2026: the ILOSTAT fatal occupational injury "
    "indicators for the Republic of Korea (INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A; ILOSTAT, 2026) and "
    "total employment at ages 15 and above (LFS; indicator EMP_TEMP_SEX_AGE_NB_A, in thousands)."
)
NEW[20] = (
    "We treat each published table as a measurement system with level series x_t, printed year-on-year changes c_t, "
    "classification components and companion products. Six operators summarise its audit properties; Table 1 gives "
    "each statistic, decision rule and benchmark result. Let delta_t be the publication half-width of a printed level "
    "(0.005 for two-decimal rates, 0.5 for integer counts) and h/2 = 0.05 percentage points for one-decimal changes."
)
NEW[21] = (
    'The rounding-consistency operator R compares each printed change p_t with the interval of exact changes compatible with the rounded levels, I_t = [100((x_t-delta_t)/(x_{t-1}+delta_{t-1})-1), 100((x_t+delta_t)/(x_{t-1}-delta_{t-1})-1)], and the printed interval J_t = [p_t-h/2, p_t+h/2]. A cell is consistent when I_t and J_t intersect; S_t = max(0, (p_t-h/2) - sup(I_t), inf(I_t) - (p_t+h/2)) is the separation in percentage points. R is exact for counts; two-decimal rate intervals are wide, so count identities and envelope width are reported separately. Each cross-source comparison is a deterministic reconciliation of named cells that should agree by definition, with no match weights of the kind used in probabilistic record linkage (Xu et al., 2022).'
)
NEW[22] = (
    "The decomposition operator D writes r_t = 100 V_t/N_t (victims V_t, insured workers N_t). With rho_V = "
    "V_t/V_{t-1}, rho_N = N_t/N_{t-1} and rho_r = r_t/r_{t-1}, rho_r = rho_V/rho_N gives multiplicative effects "
    "a_V = rho_V - 1 and a_N = 1/rho_N - 1 satisfying (1+a_V)(1+a_N) = rho_r. An additive version defines L_V = "
    "100 ln(rho_V), L_N = -100 ln(rho_N), L_r = 100 ln(rho_r) = L_V + L_N, with shares s_V = L_V/L_r and s_N = "
    "L_N/L_r. The counterfactual rate r_t_cf = 100 V_t/N_{t-1} = r_{t-1} rho_V differs from r_{t-1} by a_V. These "
    "are accounting identities and do not identify causal effects."
)
NEW[23] = (
    "The closure operator C compares each published total N_t with the sum of its components S_t^k: G_t^k = N_t - "
    "S_t^k and g_t^k = G_t^k/N_t. A component-based rate r_t_tilde = 100 V_t/S_t^k equals r_t/(1-g_t^k), and the "
    "ratio of component-based to total-based rate changes is (1-g_{t-1}^k)/(1-g_t^k). When the previous year closes "
    "and the current year does not, the component-based rate change is inflated by 1/(1-g_t^k), with relative "
    "factor deviation g_t^k/(1-g_t^k). The operator reports G_t^k, g_t^k, the implied rate and the sign of the gap, "
    "without assigning the unallocated amount."
)
NEW[24] = (
    "The break-direction operator B takes a documented definitional change at year t0 with expected sign epsilon "
    "(positive for expanded ascertainment, negative for an exclusion rule) and compares it with the observed sign "
    "of the step s_t0 = 100(y_t0/y_{t0-1}-1). The concordance kappa = sign(s_t0) epsilon is +1 when the step follows "
    "the documented direction and -1 when it opposes it. Because other changes can coincide, kappa = -1 identifies "
    "an anomaly, not a causal effect of the rule."
)
NEW[25] = (
    "The metric-divergence operator M compares two published rates sharing a denominator but differing in numerator "
    "definitions. If D_a = D_b + D_c, then R_a/R_b = D_a/D_b = 1 + D_c/D_b and the difference is 10000(D_a-D_b)/N_t. "
    "It reports the exact ratio from counts and the interval compatible with printed rounding."
)
NEW[26] = (
    "The release-lag operator L compares the vintage of a narrative page with the latest dated attachment. It "
    "records the narrative update date, the attachment release date, the periods covered and the number of quarters "
    "between them. This version-control check does not treat vintage differences as errors."
)
NEW[27] = (
    'Applicability requires published levels with stated rounding precision, rates with defined numerators and denominators, a classification published with totals, documented definitional breaks with an expected direction, two or more indicators sharing a denominator, and dated narrative and attachment releases. The operators use only public aggregate data, with no individual records, imputation or causal estimation. Limits: R is wide for two-decimal rates; D is an identity; C is mechanical; B does not isolate concurrent changes; M requires a shared denominator; L compares release dates only.'
)
NEW[30] = (
    'We added two external official series. The first is the ILOSTAT fatal occupational injury series for the Republic of Korea, indicators INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A, retrieved on 31 December 2026 (ILOSTAT, 2026), which labels the source as administrative records with insured persons as the reference group and reports fatal injuries per 100,000 workers and case counts for 1999 to 2025. We compared the published rate with ten times the accident fatality rate printed in indicator 1514. A two-decimal rate per 10,000 has half-width 0.005 per 10,000, or 0.05 per 100,000; a year is consistent when the absolute difference is at most 0.05 per 100,000. We also recomputed the ILOSTAT rate as fatal cases divided by reference-group workers and compared counts with national totals. The second series is total employment at ages 15 and above (LFS indicator EMP_TEMP_SEX_AGE_NB_A, in thousands; ILOSTAT, 2026). Coverage is insured workers divided by LFS employment; the alternative rate divides the same numerator by LFS employment, and insured-denominator growth is decomposed into employment and coverage growth. Because LFS employment includes all employed persons, this rate is a coverage benchmark rather than an incidence estimate.'
)
NEW[32] = (
    'We quantified uncertainty from rounding, specification and temporal dependence. Each printed rate is an interval of half-width 0.005 percentage points and counts are integers; ratios combine endpoint intervals from printed rates and exact integers from counts. We computed the break-even denominator at the observed 2025 victim count and the break-even victim count at the observed denominator. For log-linear trends we report the ordinary least squares slope, its 95% t interval (26 degrees of freedom), a Newey-West autocorrelation-consistent interval with Bartlett kernels at lags one to four (lag three primary), a 95% percentile moving-block residual bootstrap with block length four, 10,000 replications and seed 20261231, and a leave-one-year-out jackknife range. These intervals describe temporal variation and serial dependence in a deterministic series, not sampling intervals for a population.'
)
NEW[34] = (
    "Nine sensitivity analyses were specified. R1 excludes 2020-2021; R2 repeats endpoint changes for 1998-2025, "
    "2002-2025 and 2011-2025; R3 recomputes the 2025 rate with the component-sum denominator; R4 is the external "
    "comparison in Section 2.5. R5 varies the year-on-year tolerance from 0.04 to 0.50 percentage points with an "
    "interval-overlap rule. R6 computes endpoint changes for all 27 windows ending in 2025, including seven "
    "post-2018 starts. R7 recomputes log-linear trends for nine break-aligned windows and the full period excluding "
    "2020-2021. R8 allocates the 156,660-worker gap pro rata and in worst cases to one industry or size category, "
    "with bounds for the under-300 and 300-or-more strata. R9 bounds rate changes around the 2014, 2015 and 2018 "
    "revisions with rounding intervals and checks them against counts. Each reversal of sign was retained."
)
NEW[37] = (
    'Extraction used Python 3.14: regular expressions and parsers for the main build; an independent script rebuilt the 280 cells and derived quantities (533 checks, no failure); a second script verified the historical reports (160 checks, no failure). A deterministic audit script then computed the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure. All operations used frozen sources with no imputation. The bootstrap used seed 20261231; other calculations are deterministic.'
)

# ---------------------------------------------------------------- Results
NEW[40] = (
    "Of 280 cells, 278 were numeric and two were blank (2002, accident fatality rate and deaths). Of 140 year-on-year "
    "cells, 138 were printed; five 1998 values required 1997 levels outside the table, leaving 133 recomputable, and "
    "132 agreed within 0.2 percentage points (maximum 0.05). Under operator R, 52 of 53 count cells were consistent "
    "(maximum admissible bound 0.1178 percentage points) and all 80 rate cells had overlapping intervals, with median "
    "admissible bound 1.471 and maximum 2.647 around a rate of 0.39 per 10,000. The 2003 death change printed 10.9% "
    "whereas levels 2,605 (2002) to 2,701 (2003) give 3.69%, a difference of 7.21 percentage points; the level "
    "interval [3.646%, 3.724%] and printed interval [10.85%, 10.95%] are separated by 7.126 percentage points "
    "against an admissible bound of 0.094. Tolerance grids (0.04 to 0.50) and the interval-overlap rule flag the "
    "same cell (R5)."
)
NEW[41] = (
    "Historical reports show that the 2002 occurrence report gave 2,605 deaths (1,378 accident, 1,227 disease), and "
    "the 2003 report gave 2,923 (1,533 accident, 1,390 disease), printing an increase of 318 persons or 12.21% (Korea "
    "Workers' Compensation and Welfare Service, 2003, 2004). On 25 May 2011 the Ministry revised the death "
    "definition, giving 2,701 deaths from 2003 on the revised basis."
)
NEW[42] = (
    'The printed 10.9% cannot be reproduced from revised levels (3.69%) or pre-revision reports (12.21%); it implies a base of 2,435 to 2,436 deaths. Applying the 2002 accident fatality rate of 1.14 per 10,000 to 10,571,279 insured workers implies about 1,205 accident deaths; adding 1,227 disease deaths gives 2,432, and 2,701 divided by 2,432 gives 11.06%, close to 10.9%. The fatality rate row switched to the revised basis in 2002 and the death row in 2003; the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%. Three explanations remain open: an unpublished revised-basis 2002 count, mixed definitions, or reuse of the adjacent row value.'
)
NEW[44] = (
    "The overall injury rate was 0.68% in 1998, peaked at 0.90% in 2003, reached a low of 0.48% in 2017 and was "
    "0.65% in 2025 (Table 2, Figure 1). The full-period change was -4.41%, the under-300 rate fell 19.54%, and the "
    "accident fatality rate fell from 2.19 to 0.38 per 10,000 (-82.65%); alternative windows are in Supplementary "
    "Table S4."
)
NEW[45] = (
    "Deaths were 2,212 in 1998, peaked at 2,748 in 2001 on the pre-revision basis, fell to 1,777 in 2016 and reached "
    "2,248 in 2025 (+1.63% overall, +7.15% from 2024). Disease cases rose from 1,838 in 1998 to 33,825 in 2025 "
    "(31,987, +1,740.32%, 18.4-fold), from 18.91% of victims in 2024 to 22.99% in 2025; the deaths-to-disease ratio "
    "fell from 1.203 to 0.0665."
)
NEW[46] = (
    "Windows changed the rate direction: 2002-2025 fell 15.58%, 2011-2025 changed 0.00% and 2019-2022 rose 12.07%; "
    "excluding 2020-2021 gave -1.24% annualised against -1.21%. Across all 27 start years ending 2025 (R6), the rate "
    "change ranged from -27.78% (2003) to +35.42% (2017), median -2.99%; 15 windows were negative, two zero and 10 "
    "positive (positive for 2012-2021; among seven post-2018 starts, four positive, one zero, two negative). The "
    "accident fatality rate fell in all 27 windows (-82.65% to -2.56%), disease cases rose in all 27 (+25.29% to "
    "+1,740.32%) and deaths fell in 7 and rose in 20. Segmented trends (R7) were -1.41% (1998-2013), -4.33% "
    "(2003-2017), +1.19% (2011-2025), +3.17% (2014-2025) and +3.82% (2017-2025) against -1.21% overall; the accident "
    "fatality rate was negative in all ten windows (-6.75% to -3.51%)."
)
NEW[48] = (
    "In 2025 there were 147,130 victims against 142,771 in 2024 (+4,359, +3.05%) and 22,754,436 insured workers "
    "against 21,420,560 (+1,333,876, +6.23%). The printed injury rate fell from 0.67% to 0.65%; recomputed rates "
    "were 0.6665% and 0.6466% (Table 3, Figure 2). Under operator D, ratios are 1.030531, 1.062271 and 0.970121: "
    "victim effect +3.0531%, denominator effect -5.8620%, net -2.9879%, with (1+0.030531)(1-0.058620) = 0.970121 "
    "and residual zero. Log values are L_V = +3.0075, L_N = -6.0409, L_r = -3.0334, shares s_V = -0.9914 and s_N "
    "= 1.9914. With the 2024 insured count the 2025 rate would have been 0.6869%, 3.05% above the precise 2024 rate "
    "and 2.52% above printed 0.67%."
)
NEW[49] = (
    "The printed rate change lies in [-4.44%, -1.50%] and contains the exact -2.99%. The accident fatality rate "
    "printed interval [-5.06%, 0.00%] includes zero, whereas the count-based change is -0.74%. At the observed 2025 "
    "victim count, the rate would not have fallen unless insured workers stayed at or below 22,074,560, a growth of "
    "3.05% rather than 6.23%; at the observed denominator the break-even victim count is 151,661, 3.08% above "
    "147,130. Removing the 156,660 gap leaves a decline of 2.32%."
)
NEW[50] = (
    "Accident victims fell from 115,773 to 113,305 (-2,468, -2.1%) and disease victims rose from 26,998 to 33,825 "
    "(+6,827, +25.3%). Total deaths rose 2,098 to 2,248 (+150, +7.15%), accident deaths 827 to 872 (+45, +5.4%) and "
    "disease deaths 1,271 to 1,376 (+105, +8.3%). The accident fatality rate was 0.38 per 10,000 in 2025 and 0.39 "
    "in 2024 (0.3832 and 0.3861 recomputed)."
)
NEW[51] = (
    "By establishment size, workplaces with fewer than 300 workers had 128,256 victims among 18,297,939 insured "
    "workers in 2025 (0.7009%), compared with 123,654 among 17,588,746 in 2024 (0.7030%), a change of -0.30%. "
    "Workplaces with 300 or more workers had 18,874 victims among 4,299,837 insured (0.4389%), compared with 19,117 "
    "among 3,831,814 (0.4989%), a change of -12.02% (Table 3 note)."
)
NEW[53] = (
    "The 10 industry rows and six size rows each summed to 22,597,776 insured workers in 2025, 156,660 below the "
    "published total of 22,754,436 (0.69%); in 2024 both sums equalled 21,420,560. Victim and death sums closed "
    "exactly in both years (147,130 and 142,771; 2,248 and 2,098). The gap appeared only in the insured denominator, "
    "the same in both classifications. Under operator C, 1/(1-g) = 1.0069325; the component-sum denominator gives "
    "0.6511% and a change of -2.32% (Table 3). Pro-rata allocation multiplies component rates by 0.993115 with "
    "rankings unchanged; assigning the whole gap to one industry gives maximum declines of 1.16% for other services, "
    "3.66% for manufacturing and 6.26% for construction, while mining and fishing fall more than 90% under this "
    "upper bound. For size strata, 300 or more workers falls more than fewer than 300 in all three scenarios "
    "(-15.11% to -12.02% against -1.14% to -0.30%)."
)
NEW[54] = (
    'The 2025 report footnote states that platform workers may be counted on a net basis, so industry and size sums may differ from the total, without an amount. The 156,660 gap is an amount in the total denominator assigned to neither classification and cannot be equated with the number of platform workers.'
)
NEW[55] = (
    'Mining recorded 2,444 victims, 408 deaths and a rate of 27.37% against 31.54% in 2024, reflecting coal mining (2,102 victims, 377 deaths, 1,520 insured, 138.29%) rather than other mining (4.61%, 342 of 7,411; total 8,931 insured). Manufacturing recorded 32,847 victims, 538 deaths and 0.80% in both years; construction 36,059 victims, 569 deaths and 1.54% against 1.65%; other services 55,493 victims, 413 deaths and 0.42%. Manufacturing and construction accounted for 1,107 deaths (49.24%).'
)
NEW[57] = (
    'The 1514 page lists six comparability limits: breaks between 1998-2001 and 2002 onward for deaths and the accident fatality rate, between 1998-2010 and 2011 onward for the annual death basis, the 1 July 2014 ascertainment change, the 1 January 2015 death definition clarification, the 1 January 2018 exclusion of ordinary commuting accidents, and cumulative quarterly figures. Supplementary Table S3 gives year-before and year-after values.'
)
NEW[58] = (
    "The 2014 change did not produce a positive step: the injury rate fell from 0.59% to 0.53%, victims from 91,824 "
    "to 90,909 and deaths from 1,929 to 1,850 (kappa = -1), although expanded ascertainment would imply an upward "
    "step. The 2014 report described a combined basis of approved compensation and local labour office investigation "
    "forms, whereas the 2015 report described approved compensation alone. The 2015 death-definition change was "
    "followed by declines (0.53% to 0.50%, victims 90,909 to 90,129, deaths 1,850 to 1,810, kappa = +1), although "
    "the step cannot be separated from concurrent changes."
)
NEW[59] = (
    "The 2018 change was followed by a 12.50% single-year rise in the injury rate (0.48% to 0.54%), opposite to the "
    "stated exclusion (kappa = -1), with victims 89,848 to 102,305 (+13.86%) and deaths 1,957 to 2,142 (+9.45%). "
    "Insured workers were 19,073,438 against 18,560,142 in 2017 (+2.77%); recomputed rates were 0.4841% and 0.5364% "
    "(+10.80%), with victim effect +13.86% and denominator effect -2.69%. Accident victims rose 12.60%, disease "
    "victims 24.94%, accident deaths 0.73% and disease deaths 17.93%. The report states that commuting accidents were "
    "excluded and no other coverage change, and reports increases across injury types, sizes and regional offices "
    "without explanation. Rounding intervals for the 2013-2014, 2014-2015 and 2017-2018 changes exclude zero "
    "([-11.76%, -8.55%], [-7.48%, -3.81%], [10.31%, 14.74%]) (R9)."
)
NEW[61] = (
    'ILOSTAT publishes the Korean fatal rate and case counts for 1999 to 2025. Nineteen of the 27 comparison years, all 2007 to 2025, agreed with ten times the 1514 accident fatality rate within 0.05 per 100,000; the eight exceptions (1999 to 2006) differed by 0.62 to 2.43 per 100,000, largest in 2001. In 2024 and 2025 ILOSTAT reported 3.86 and 3.83 per 100,000, within rounding of the 1514 values 0.39 and 0.38 per 10,000 (3.861 and 3.832 from counts). Fatal cases were 827 and 872, equal to annual report counts, and reference-group workers 22,754,436 and 21,420,560, equal to published totals; across 24 years with worker counts, rates matched cases divided by workers within 0.0048 per 100,000. Non-fatal indicators have no Korean observations after 1993 (Supplementary Table S5).'
)
NEW[62] = (
    "The insured denominator covered 36.67% of LFS employment in 1999, 69.08% in 2017, 74.65% in 2024 and 78.79% in "
    "2025 (+42.11 percentage points). Insured workers grew 6.23% in 2024-2025 while LFS employment grew 0.65%, so "
    "coverage rose 4.14 percentage points; a log decomposition attributes 0.65 of the 6.04 log percentage points to "
    "employment and 5.40 to coverage. At 2024 coverage, insured workers would have been 21,559,241 rather than "
    "22,754,436, an excess of 1,195,195. With the LFS denominator the injury rate was 0.4975% in 2024 and 0.5094% "
    "in 2025 (+2.39%), whereas the official rate fell 2.99% from 0.6665% to 0.6466%; the fatal rate rose 4.76% "
    "from 2.882 to 3.019 per 100,000, whereas ILOSTAT fell 0.78% from 3.86 to 3.83. From 1999 to 2025 the published "
    "fatal rate fell 79.82% and the LFS-denominator rate 56.61%, a difference of 23.21 percentage points; across 24 "
    "paired years the rate ratio equalled employment divided by insured workers."
)
NEW[64] = (
    'Under ordinary least squares, the 95% interval excludes zero for all five series: -1.21% for the overall injury rate ([-1.83%, -0.59%]), -1.85% for the under-300 rate, -5.88% for the accident fatality rate, -0.80% for deaths and +6.99% for disease cases (Table 4). Bootstrap intervals exclude zero for all five. Newey-West HAC intervals with lag three exclude zero for all five, with the accident fatality rate at [-6.57%, -5.18%], and are 1.39 to 1.60 times wider than OLS. The jackknife leaves all five signs unchanged (maximum deviation 0.65 percentage points, disease cases; overall rate range -1.35% to -1.11%). Estimates and R5 to R9 outcomes are in Supplementary Table S6.'
)
NEW[66] = (
    'Indicator 8102 defines the occupational fatality rate as all deaths per 10,000 insured workers: for 2025, 2,248/22,754,436 times 10,000 = 0.9879, printed 0.99. Indicator 1514 reports an accident fatality rate of 0.38 per 10,000 (0.3832 recomputed) based on 872 accident deaths. Under operator M, the exact ratio is 2.577982, equal to 1 + 1,376/872; the printed ratio 2.605 lies in the rounding interval [2.5584, 2.6533] with the exact ratio. The 8102 page also gives 2.6 (2001), 1.36 (2010), 1.07 (2021), 1.10 (2022) and 0.98 (2023), with the 2025 and 2024 death counts.'
)
NEW[67] = (
    'The 1514 webpage narrative lagged its latest attachment: under operator L, the page was last updated on 8 December 2026 and reported a 2026 injury rate of 0.32%, 1,049 deaths and 20,419 disease cases for end-June, matching the second quarter cumulative report released on 16 September 2026. The third quarter report, released on 9 December 2026, reported 0.50%, 118,028 victims, 1,564 deaths, 584 accident deaths and 31,496 disease cases; the page update preceded the release by one day and omitted those values (Figure 3). Quarterly values differed by 0.18 percentage points in rate, 42,156 victims and 515 deaths; five 2025 values matched across the 1514 table and annual report.'
)

# ---------------------------------------------------------------- Discussion
NEW[70] = (
    'This audit examined the 1998-2025 annual series, its component tables, historical reports and two related products. The series is almost self-consistent (132 of 133 cells), the 2025 rate fell 2.99% as victims rose 3.05% and the insured population rose 6.23%, the 2025 component tables sum 156,660 insured workers below the total, the 2018 revision was followed by a 12.50% rise, and external benchmarks show ILOSTAT agreement from 2007 to 2025 and LFS coverage rising from 36.67% to 78.79%.'
)
NEW[72] = (
    'Earlier Korean analyses described injury patterns (Rhee et al., 2013) and forecast the accident rate (Choi et al., 2016) without breakpoint audits; evaluations of the Serious Accidents Punishment Act used national rates and counts (Park et al., 2026; Lee et al., 2026). The series contains denominator shifts, one unresolved splice and an unexplained 2018 jump, so studies using the published rate after 2016 may need to separate the 2018 shift from the policy period.'
)
NEW[73] = (
    "Orellana et al. (2021) used capture-recapture methods to show organisational factors shape injury reporting in Sweden; Kreshpaj et al. (2022) found under-reporting among precarious workers; and Collie (2024) highlighted comparability problems in fatality data. These studies concern individual reporting; Wangupadcha et al. (2026) described Thai workers' compensation trends."
)
NEW[76] = (
    'The 156,660 insured-worker gap is a measurement finding, not a claim about platform employment. The 2025 report footnote states platform workers may be counted on a net basis across several establishments; it gives no amount, so the gap cannot proxy that group. The gap counts insured workers, not unreported injuries, and is not comparable with capture-recapture estimates (Orellana et al., 2021; Kreshpaj et al., 2022). The 2024 total closed exactly; component rates use a denominator 0.69% below the total.'
)
NEW[77] = (
    'The 2018 increase may reflect reporting, enforcement, claim recognition or injury occurrence; the report notes increases across injury types, sizes and regional offices without decomposition. The commuting-accident exclusion cannot explain a victim-count rise, so the 2018 step remains an unexplained discontinuity.'
)
NEW[78] = (
    'The 2003 printed 10.9% implies a base of 2,435 to 2,436 deaths; with the 2011 revision and the off-by-one splice between the fatality-rate and death rows, treat the cell as a hard break, avoid short-term changes and do not interpolate.'
)
NEW[81] = (
    'Five reading rules follow. First, report numerator, denominator and closure residual with any rate: with the same victims, three denominator specifications give -2.99% (published total), -2.32% (component sum) and +2.39% (LFS employment), a spread of 5.38 percentage points; the fatal rate changes from -0.74% and -0.78% to +4.76%, a spread of 5.54 percentage points. Second, state the starting year and window distribution: across 27 start years the overall rate change ranges from -27.78% to +35.42%, a spread of 63.20 percentage points, with 15 declines, two zero changes and 10 increases. Third, report the interval matching the dependence assumption: ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC intervals are 1.39 to 1.60 times wider than OLS. Fourth, distinguish count from rounding differences: 132 of 133 cells agree within a maximum admissible bound of 0.1178 percentage points and the single mismatch is separated by 7.126 percentage points, 75.9 times its bound of 0.094. Fifth, use external benchmarks for tolerance and coverage: ILOSTAT agrees in 19 of 27 years, and the LFS coverage ratio rises 42.11 percentage points over 1999 to 2025 and explains the 23.21 percentage point difference in long-run fatal-rate decline.'
)
NEW[82] = (
    'A study using the published rate should state its denominator source, whether the window includes the 2018 step, and whether the outcome is accident fatalities or all occupational deaths.'
)
NEW[84] = (
    'This study audits aggregate tables and cannot estimate true incidence, individual risk or under-reporting. Individual data, working hours, exposure, age and sex are unavailable, so composition changes cannot be adjusted for. The historical report set is incomplete: the 1514 attachment list begins in 2007, the 2002 and 2003 reports came from another archive, the 2017 file is a table image, and the 2013-2014 comparison came from the 2014 report. Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched. The audit does not infer motives or causal effects. Because no validation data or accuracy parameters accompany the tables, misclassification cannot be modelled (Yang et al., 2026), and the audit provides no corrected counts. The log-linear trend depends on the window, and the annualised change describes 28 observations with breaks. Worst-case allocation changes the level of small categories, although large-category rankings are stable.'
)

# ---------------------------------------------------------------- apply edits
new_blocks = list(blocks)
for idx, txt in NEW.items():
    old = blocks[idx]
    chk(f"E-idx-{idx:03d}", f"block {idx} has expected long source paragraph",
        len(old.split()) > 10, old[:50])
    new_blocks[idx] = txt

out_text = "\n\n".join(new_blocks)
if not out_text.endswith("\n"):
    out_text += "\n"

# check_en numeric token list preserved
num_tokens = [
    "132 of 133", "7.126", "0.094", "3.69%", "10.9%", "0.1178", "1.471", "2.647",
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
    "[-6.57%, -5.18%]", "1.39 to 1.60",
    "-1.35% to -1.11%", "-27.78%", "+35.42%", "15 windows were negative", "two zero", "10 positive",
    "-1.41%", "-4.33%", "+1.19%", "+3.17%", "+3.82%", "-6.75%", "-3.51%",
    "0.993115", "1.16%", "3.66%", "6.26%", "-12.02%", "-0.30%", "-15.11%", "-1.14%",
    "[-11.76%, -8.55%]", "[-7.48%, -3.81%]", "[10.31%, 14.74%]",
    "5.38 percentage points", "5.54", "63.20 percentage points", "75.9 times",
]
missing_tokens = [x for x in num_tokens if x not in out_text]
chk("N-01", "check_en numeric token list retained", not missing_tokens, missing_tokens)

# locked blocks verbatim
u4 = json.loads((STAGE3 / "upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
u5 = json.loads((STAGE3 / "upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
locked_ok = True
for k in ("conclusions", "implications", "abstract_conclusion"):
    v = u4["prewritten_paragraphs"][k]
    if isinstance(v, dict):
        locked_ok = locked_ok and v["text"] in out_text
m_ab_tmp = re.search(r"^## Abstract\n(.*?)^Keywords:", out_text, re.S | re.M)
locked_ok = locked_ok and " ".join(m_ab_tmp.group(1).split()).rstrip().endswith(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"])
for k, s in u5["C_placement_and_draft_blocks"]["inserted_sentences"].items():
    locked_ok = locked_ok and s in out_text
chk("L-01", "all U4/U5 locked blocks verbatim", locked_ok)

# internal pipeline residue removed
chk("G-01", "internal pipeline code U1 to U3 scripts removed",
    "U1 to U3 scripts" not in out_text and "U1 to U3" not in out_text
    and "203 verification assertions" in out_text)
chk("G-02", "no residual workflow tokens",
    all(x not in out_text for x in ["Gate A", "Gate B", "R-07", "upgrade_U", "v0.6", "OEM", "rejection"]))
chk("G-03", "causal count and five boundary phrases retained",
    out_text.count("causal") == 5 and all(x in out_text for x in [
        "test causal effects", "do not identify causal effects", "not a causal effect of the rule",
        "no individual records, imputation or causal estimation", "does not infer motives or causal effects"]))
chk("G-04", "no overclaim tokens",
    all(x not in out_text.lower() for x in ["driven by", "reflects", "significant", "due to", "caused by",
                                            "led to", "resulted in"]))

# write output
OUT.write_text(out_text, encoding="utf-8")
lines = out_text.splitlines()
m_i = re.search(r"^## 1\. Introduction", out_text, re.M)
m_d = re.search(r"^## Declarations", out_text, re.M)
body_words = len(out_text[m_i.start():m_d.start()].split())
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", out_text, re.S | re.M)
ab_words = len(" ".join(m_ab.group(1).split()).split())
chk("W-01", "abstract <= 200 words and unchanged locked conclusion", 170 <= ab_words <= 200, ab_words)
chk("W-02", "body compressed below 5,550 words for 20-page target",
    4400 <= body_words <= 5550, body_words)
chk("W-03", "body compression at least 1,700 words", 7261 - body_words >= 1700, 7261 - body_words)
chk("W-04", "line count within 250-320", 250 <= len(lines) <= 320, len(lines))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
meta = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "unit": "R-07 step 3 U12 JAS English manuscript v1.1 compression build",
    "source": {"file": SRC.name, "bytes": SRC.stat().st_size, "lines": len(src_text.splitlines()),
               "sha256": sha(SRC)},
    "output": {"file": OUT.name, "bytes": OUT.stat().st_size, "lines": len(lines),
               "chars_lf": len(out_text), "sha256": sha(OUT),
               "abstract_words": ab_words, "body_words": body_words,
               "body_words_v1": 7261, "cut_words": 7261 - body_words},
    "edited_blocks": sorted(NEW.keys()),
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta["output"], ensure_ascii=False))
print("status", meta["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
