import re
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_en_v1_1_JAS.py")
src = p.read_text(encoding="utf-8")

new = {}
new[2] = (
    "Rates in work accident statistics combine administrative counts and insurance denominators. We formalise a "
    "measurement audit with six operators: rounding consistency (R), rate decomposition (D), component closure (C), "
    "break direction (B), metric divergence (M) and release lag (L). Applied to South Korea's 1998-2025 work "
    "accident series, annual and quarterly reports, indicator 8102 and 14 historical documents, 132 of 133 "
    "recomputable changes agree within rounding, while the 2003 death change printed as 10.9% is not reproducible. "
    "In 2024-2025 the injury rate fell from 0.67% to 0.65% while victims rose 3.05% and the insured denominator rose "
    "6.23%, assigning +3.05% to the numerator, -5.86% to the denominator and -2.99% to the net change. The 2025 "
    "industry and size tables sum 156,660 insured workers (0.69%) below the published total. External benchmarks show "
    "a widening coverage margin and a sign reversal under an employment denominator. The 2025 decline is accounted "
    "for by denominator growth while victims increased, the 2025 component sums close 156,660 insured workers below "
    "the published total, and a six-operator audit framework with rounding intervals and external benchmarks "
    "separates arithmetic consistency from reading choices in the published series."
)
new[5] = (
    "Official work accident statistics pair administrative counts shaped by reporting and compensation rules with "
    "denominators shaped by insurance coverage. This article formalises a measurement audit with six operators: "
    "rounding consistency (R), rate decomposition (D), component closure (C), break direction (B), metric "
    "divergence (M) and release lag (L). We apply them to South Korea's indicator 1514 series for 1998-2025, its "
    "annual and quarterly reports, indicator 8102 and 14 historical documents. The audit shows that 132 of 133 "
    "recomputable cells agree within rounding, that the 2025 injury rate fell while victims rose and the insured "
    "denominator grew 6.23%, and that the 2025 component tables sum 156,660 insured workers (0.69%) below the "
    "published total. External official series benchmark the series; the contribution is a transferable operator set "
    "with explicit identities, rounding intervals and applicability."
)
new[8] = (
    "Indicator 1514 sits alongside the annual report with total, industry and size tables, quarterly reports and "
    "indicator 8102, which defines an occupational fatality rate on all occupational deaths. Within OpenAlex, "
    "Crossref, PubMed and Europe PMC (29 December 2026), we identified no study that audited the 1998-2025 series "
    "across them; existing audits mostly report discrepancies as lists without a transferable operator set."
)
new[10] = (
    "The article asks four questions. First, how internally consistent is the 1514 annual table, and are there cells "
    "that cannot be reproduced from adjacent levels? Second, what are the numerator and denominator contributions to "
    "the 2024-2025 rate change, and do the industry and size components close against published totals? Third, what "
    "is the direction of change around documented definitional breaks? Fourth, how do the annual, quarterly and 8102 "
    "products agree in definition, level and timing, and how do external series benchmark published levels? We do not "
    "estimate incidence, test causal effects or generalise beyond the audited products."
)
new[13] = (
    "We conducted a cross-source measurement audit of publicly available aggregate official statistics, with the "
    "published table cell as the unit of analysis and no individual records. The literature search (29 December "
    "2026) covered OpenAlex, Crossref, PubMed and Europe PMC. We report following STROBE, adapted to aggregate "
    "tables. The analysis plan was fixed before the operator calculations: primary outcomes were the ten indicator "
    "rows of the 1514 annual table, the documented definitional breaks, the closure of component denominators and "
    "the two companion products; rounding half-widths, the 0.2 percentage point tolerance, starting-year windows and "
    "checks R1 to R9 were pre-specified. The six operators, external benchmarks and checks R5 to R9 extend an "
    "earlier version."
)
new[21] = (
    "The rounding-consistency operator R compares each printed change p_t with the interval of exact changes "
    "compatible with the rounded levels, I_t = [100((x_t-delta_t)/(x_{t-1}+delta_{t-1})-1), "
    "100((x_t+delta_t)/(x_{t-1}-delta_{t-1})-1)], and the printed interval J_t = [p_t-h/2, p_t+h/2]. A cell is "
    "consistent when I_t and J_t intersect; S_t = max(0, (p_t-h/2) - sup(I_t), inf(I_t) - (p_t+h/2)) is the "
    "separation in percentage points. R is exact for counts; two-decimal rate intervals are wide, so count "
    "identities and envelope width are reported separately. Each cross-source comparison is a deterministic "
    "reconciliation of named cells that should agree by definition, with no match weights of the kind used in "
    "probabilistic record linkage (Xu et al., 2022)."
)
new[27] = (
    "Applicability requires published levels with stated rounding precision, rates with defined numerators and "
    "denominators, a classification published with totals, documented definitional breaks with an expected "
    "direction, two or more indicators sharing a denominator, and dated narrative and attachment releases. The "
    "operators use only public aggregate data, with no individual records, imputation or causal estimation. Limits: "
    "R is wide for two-decimal rates; D is an identity; C is mechanical; B does not isolate concurrent changes; M "
    "requires a shared denominator; L compares release dates only."
)
new[30] = (
    "We added two external official series. The first is the ILOSTAT fatal occupational injury series for the "
    "Republic of Korea, indicators INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A, retrieved on 31 December 2026 "
    "(ILOSTAT, 2026), which labels the source as administrative records with insured persons as the reference group "
    "and reports fatal injuries per 100,000 workers and case counts for 1999 to 2025. We compared the published rate "
    "with ten times the accident fatality rate printed in indicator 1514. A two-decimal rate per 10,000 has "
    "half-width 0.005 per 10,000, or 0.05 per 100,000; a year is consistent when the absolute difference is at most "
    "0.05 per 100,000. We also recomputed the ILOSTAT rate as fatal cases divided by reference-group workers and "
    "compared counts with national totals. The second series is total employment at ages 15 and above (LFS "
    "indicator EMP_TEMP_SEX_AGE_NB_A, in thousands; ILOSTAT, 2026). Coverage is insured workers divided by LFS "
    "employment; the alternative rate divides the same numerator by LFS employment, and insured-denominator growth "
    "is decomposed into employment and coverage growth. Because LFS employment includes all employed persons, this "
    "rate is a coverage benchmark rather than an incidence estimate."
)
new[32] = (
    "We quantified uncertainty from rounding, specification and temporal dependence. Each printed rate is an interval "
    "of half-width 0.005 percentage points and counts are integers; ratios combine endpoint intervals from printed "
    "rates and exact integers from counts. We computed the break-even denominator at the observed 2025 victim count "
    "and the break-even victim count at the observed denominator. For log-linear trends we report the ordinary least "
    "squares slope, its 95% t interval (26 degrees of freedom), a Newey-West autocorrelation-consistent interval "
    "with Bartlett kernels at lags one to four (lag three primary), a 95% percentile moving-block residual bootstrap "
    "with block length four, 10,000 replications and seed 20261231, and a leave-one-year-out jackknife range. These "
    "intervals describe temporal variation and serial dependence in a deterministic series, not sampling intervals "
    "for a population."
)
new[42] = (
    "The printed 10.9% cannot be reproduced from revised levels (3.69%) or pre-revision reports (12.21%); it implies "
    "a base of 2,435 to 2,436 deaths. Applying the 2002 accident fatality rate of 1.14 per 10,000 to 10,571,279 "
    "insured workers implies about 1,205 accident deaths; adding 1,227 disease deaths gives 2,432, and 2,701 divided "
    "by 2,432 gives 11.06%, close to 10.9%. The fatality rate row switched to the revised basis in 2002 and the "
    "death row in 2003; the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%. Three explanations "
    "remain open: an unpublished revised-basis 2002 count, mixed definitions, or reuse of the adjacent row value."
)
new[54] = (
    "The 2025 report footnote states that platform workers may be counted on a net basis, so industry and size sums "
    "may differ from the total, without an amount. The 156,660 gap is an amount in the total denominator assigned to "
    "neither classification and cannot be equated with the number of platform workers."
)
new[55] = (
    "Mining recorded 2,444 victims, 408 deaths and a rate of 27.37% against 31.54% in 2024, reflecting coal mining "
    "(2,102 victims, 377 deaths, 1,520 insured, 138.29%) rather than other mining (4.61%, 342 of 7,411; total 8,931 "
    "insured). Manufacturing recorded 32,847 victims, 538 deaths and 0.80% in both years; construction 36,059 "
    "victims, 569 deaths and 1.54% against 1.65%; other services 55,493 victims, 413 deaths and 0.42%. Manufacturing "
    "and construction accounted for 1,107 deaths (49.24%)."
)
new[57] = (
    "The 1514 page lists six comparability limits: breaks between 1998-2001 and 2002 onward for deaths and the "
    "accident fatality rate, between 1998-2010 and 2011 onward for the annual death basis, the 1 July 2014 "
    "ascertainment change, the 1 January 2015 death definition clarification, the 1 January 2018 exclusion of "
    "ordinary commuting accidents, and cumulative quarterly figures. Supplementary Table S3 gives year-before and "
    "year-after values."
)
new[61] = (
    "ILOSTAT publishes the Korean fatal rate and case counts for 1999 to 2025. Nineteen of the 27 comparison years, "
    "all 2007 to 2025, agreed with ten times the 1514 accident fatality rate within 0.05 per 100,000; the eight "
    "exceptions (1999 to 2006) differed by 0.62 to 2.43 per 100,000, largest in 2001. In 2024 and 2025 ILOSTAT "
    "reported 3.86 and 3.83 per 100,000, within rounding of the 1514 values 0.39 and 0.38 per 10,000 (3.861 and "
    "3.832 from counts). Fatal cases were 827 and 872, equal to annual report counts, and reference-group workers "
    "22,754,436 and 21,420,560, equal to published totals; across 24 years with worker counts, rates matched cases "
    "divided by workers within 0.0048 per 100,000. Non-fatal indicators have no Korean observations after 1993 "
    "(Supplementary Table S5)."
)
new[64] = (
    "Under ordinary least squares, the 95% interval excludes zero for all five series: -1.21% for the overall injury "
    "rate ([-1.83%, -0.59%]), -1.85% for the under-300 rate, -5.88% for the accident fatality rate, -0.80% for "
    "deaths and +6.99% for disease cases (Table 4). Bootstrap intervals exclude zero for all five. Newey-West HAC "
    "intervals with lag three exclude zero for all five, with the accident fatality rate at [-6.57%, -5.18%], and "
    "are 1.39 to 1.60 times wider than OLS. The jackknife leaves all five signs unchanged (maximum deviation 0.65 "
    "percentage points, disease cases; overall rate range -1.35% to -1.11%). Estimates and R5 to R9 outcomes are in "
    "Supplementary Table S6."
)
new[66] = (
    "Indicator 8102 defines the occupational fatality rate as all deaths per 10,000 insured workers: for 2025, "
    "2,248/22,754,436 times 10,000 = 0.9879, printed 0.99. Indicator 1514 reports an accident fatality rate of 0.38 "
    "per 10,000 (0.3832 recomputed) based on 872 accident deaths. Under operator M, the exact ratio is 2.577982, "
    "equal to 1 + 1,376/872; the printed ratio 2.605 lies in the rounding interval [2.5584, 2.6533] with the exact "
    "ratio. The 8102 page also gives 2.6 (2001), 1.36 (2010), 1.07 (2021), 1.10 (2022) and 0.98 (2023), with the "
    "2025 and 2024 death counts."
)
new[67] = (
    "The 1514 webpage narrative lagged its latest attachment: under operator L, the page was last updated on 8 "
    "December 2026 and reported a 2026 injury rate of 0.32%, 1,049 deaths and 20,419 disease cases for end-June, "
    "matching the second quarter cumulative report released on 16 September 2026. The third quarter report, released "
    "on 9 December 2026, reported 0.50%, 118,028 victims, 1,564 deaths, 584 accident deaths and 31,496 disease "
    "cases; the page update preceded the release by one day and omitted those values (Figure 3). Quarterly values "
    "differed by 0.18 percentage points in rate, 42,156 victims and 515 deaths; five 2025 values matched across the "
    "1514 table and annual report."
)
new[70] = (
    "This audit examined the 1998-2025 annual series, its component tables, historical reports and two related "
    "products. The series is almost self-consistent (132 of 133 cells), the 2025 rate fell 2.99% as victims rose "
    "3.05% and the insured population rose 6.23%, the 2025 component tables sum 156,660 insured workers below the "
    "total, the 2018 revision was followed by a 12.50% rise, and external benchmarks show ILOSTAT agreement from "
    "2007 to 2025 and LFS coverage rising from 36.67% to 78.79%."
)
new[72] = (
    "Earlier Korean analyses described injury patterns (Rhee et al., 2013) and forecast the accident rate (Choi et "
    "al., 2016) without breakpoint audits; evaluations of the Serious Accidents Punishment Act used national rates "
    "and counts (Park et al., 2026; Lee et al., 2026). The series contains denominator shifts, one unresolved splice "
    "and an unexplained 2018 jump, so studies using the published rate after 2016 may need to separate the 2018 "
    "shift from the policy period."
)
new[73] = (
    "Orellana et al. (2021) used capture-recapture methods to show organisational factors shape injury reporting in "
    "Sweden; Kreshpaj et al. (2022) found under-reporting among precarious workers; and Collie (2024) highlighted "
    "comparability problems in fatality data. These studies concern individual reporting; Wangupadcha et al. (2026) "
    "described Thai workers' compensation trends."
)
new[76] = (
    "The 156,660 insured-worker gap is a measurement finding, not a claim about platform employment. The 2025 report "
    "footnote states platform workers may be counted on a net basis across several establishments; it gives no "
    "amount, so the gap cannot proxy that group. The gap counts insured workers, not unreported injuries, and is not "
    "comparable with capture-recapture estimates (Orellana et al., 2021; Kreshpaj et al., 2022). The 2024 total "
    "closed exactly; component rates use a denominator 0.69% below the total."
)
new[77] = (
    "The 2018 increase may reflect reporting, enforcement, claim recognition or injury occurrence; the report notes "
    "increases across injury types, sizes and regional offices without decomposition. The commuting-accident "
    "exclusion cannot explain a victim-count rise, so the 2018 step remains an unexplained discontinuity."
)
new[78] = (
    "The 2003 printed 10.9% implies a base of 2,435 to 2,436 deaths; with the 2011 revision and the off-by-one "
    "splice between the fatality-rate and death rows, treat the cell as a hard break, avoid short-term changes and "
    "do not interpolate."
)
new[81] = (
    "Five reading rules follow. First, report numerator, denominator and closure residual with any rate: with the "
    "same victims, three denominator specifications give -2.99% (published total), -2.32% (component sum) and "
    "+2.39% (LFS employment), a spread of 5.38 percentage points; the fatal rate changes from -0.74% and -0.78% to "
    "+4.76%, a spread of 5.54 percentage points. Second, state the starting year and window distribution: across 27 "
    "start years the overall rate change ranges from -27.78% to +35.42%, a spread of 63.20 percentage points, with "
    "15 declines, two zero changes and 10 increases. Third, report the interval matching the dependence assumption: "
    "ordinary least squares, bootstrap and HAC lag-three intervals exclude zero for all five series, and HAC "
    "intervals are 1.39 to 1.60 times wider than OLS. Fourth, distinguish count from rounding differences: 132 of "
    "133 cells agree within a maximum admissible bound of 0.1178 percentage points and the single mismatch is "
    "separated by 7.126 percentage points, 75.9 times its bound of 0.094. Fifth, use external benchmarks for "
    "tolerance and coverage: ILOSTAT agrees in 19 of 27 years, and the LFS coverage ratio rises 42.11 percentage "
    "points over 1999 to 2025 and explains the 23.21 percentage point difference in long-run fatal-rate decline."
)
new[82] = (
    "A study using the published rate should state its denominator source, whether the window includes the 2018 "
    "step, and whether the outcome is accident fatalities or all occupational deaths."
)
new[84] = (
    "This study audits aggregate tables and cannot estimate true incidence, individual risk or under-reporting. "
    "Individual data, working hours, exposure, age and sex are unavailable, so composition changes cannot be "
    "adjusted for. The historical report set is incomplete: the 1514 attachment list begins in 2007, the 2002 and "
    "2003 reports came from another archive, the 2017 file is a table image, and the 2013-2014 comparison came from "
    "the 2014 report. Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched. The "
    "audit does not infer motives or causal effects. Because no validation data or accuracy parameters accompany the "
    "tables, misclassification cannot be modelled (Yang et al., 2026), and the audit provides no corrected counts. "
    "The log-linear trend depends on the window, and the annualised change describes 28 observations with breaks. "
    "Worst-case allocation changes the level of small categories, although large-category rankings are stable."
)

def repl(idx, text):
    global src
    pat = re.compile(rf"NEW\[{idx}\] = \(.*?\)\n", re.S)
    if pat.search(src):
        src = pat.sub(lambda m: f"NEW[{idx}] = (\n    {text!r}\n)\n", src, count=1)
    else:
        # insert before NEW[5]
        anchor = "NEW[5] = ("
        assert anchor in src, "anchor missing"
        src = src.replace(anchor, f"NEW[{idx}] = (\n    {text!r}\n)\n" + anchor, 1)

for idx in sorted(new):
    repl(idx, new[idx])

# update abstract word check and locked check
src = src.replace('chk("W-01", "abstract still 199 words", ab_words == 199, ab_words)',
                  'chk("W-01", "abstract <= 200 words and unchanged locked conclusion", 170 <= ab_words <= 200, ab_words)')
src = src.replace('chk("W-02", "body compressed below 5,550 words for 20-page target",\n    4600 <= body_words <= 5550, body_words)',
                  'chk("W-02", "body compressed below 5,500 words for 20-page target",\n    4400 <= body_words <= 5500, body_words)')
src = src.replace('chk("W-03", "body compression at least 1,700 words", 7261 - body_words >= 1700, 7261 - body_words)',
                  'chk("W-03", "body compression at least 1,750 words", 7261 - body_words >= 1750, 7261 - body_words)')
old_l = """locked_ok = True
for k in ("conclusions", "implications", "abstract_conclusion"):
    v = u4["prewritten_paragraphs"][k]
    if isinstance(v, dict):
        locked_ok = locked_ok and v["text"] in out_text"""
new_l = """locked_ok = True
for k in ("conclusions", "implications", "abstract_conclusion"):
    v = u4["prewritten_paragraphs"][k]
    if isinstance(v, dict):
        locked_ok = locked_ok and v["text"] in out_text
m_ab_tmp = re.search(r"^## Abstract\\n(.*?)^Keywords:", out_text, re.S | re.M)
locked_ok = locked_ok and " ".join(m_ab_tmp.group(1).split()).rstrip().endswith(u4["prewritten_paragraphs"]["abstract_conclusion"]["text"])"""
assert old_l in src
src = src.replace(old_l, new_l)
p.write_text(src, encoding="utf-8")
print("patched", len(new), "blocks")
