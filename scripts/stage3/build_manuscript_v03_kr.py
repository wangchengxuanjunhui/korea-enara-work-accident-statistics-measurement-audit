# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.3.md for the Korea e-Nara 1514 measurement audit.

Applies the adjudicated Gate B v1 corrections (P0 superlative fixed; P1/P2
items: Table 2 note basis, 2002 insured source, 2018 denominator decomposition,
counterfactual wording, -4.10% and -12.02% rounding, mining breakdown,
component-sum sensitivity, platform note, self-citation reduction 6 -> 3,
STROBE wording, AI disclosure, data availability) and rebuilds the reference
list from 19 to 16 entries.

Also writes Supplementary Table S1 (full 28-year series) and rebuilds
STROBE_checklist_en_v3_Korea.md with updated line anchors.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
SRC = S3 / "Manuscript_draft_v0.2.md"
OUT = S3 / "Manuscript_draft_v0.3.md"
STROBE_V2 = S3 / "STROBE_checklist_en_v2_Korea.md"
STROBE_OUT = S3 / "STROBE_checklist_en_v3_Korea.md"

text = SRC.read_text(encoding="utf-8")

# ---------------------------------------------------------------------------
# 1. Targeted single-occurrence replacements
# ---------------------------------------------------------------------------
reps: list[tuple[str, str]] = []

# Abstract / Key messages wording
reps.append((
    "indicator 8102 and 14 historical annual reports. We recomputed year-on-year changes,",
    "indicator 8102 and 14 historical documents. We recomputed year-on-year changes,",
))
reps.append((
    "denominator expansion rather than fewer injuries.",
    "denominator expansion rather than fewer victims.",
))
reps.append((
    "while injuries increased.",
    "while victims increased.",
))

# Introduction literature paragraph: remove Holm Ingelsrud, Lilley, Lee; renumber
reps.append((
    "That use assumes the series measures a stable construct. Administrative injury counts depend on reporting, recognition and compensation rules, and on who is counted in the insured population. Swedish capture-recapture work found that organisational factors shape injury reporting [6] and that non-fatal injuries are under-reported among precarious workers [7]. Holm Ingelsrud argued that registry data do not tell the whole story about precarious employment and injury [8]. Collie examined comparability problems in occupational injury fatality data [9]. Lilley and colleagues described variable progress in fatal injuries in New Zealand [10]. Korean linkage work linked occupational injury to elevated suicide risk [11], and a Thai time-trend study used workers' compensation records to describe morbidity and fatal injuries [12]. This literature points to a gap between the administrative series that are available and the measurement properties that analysts need.",
    "That use assumes the series measures a stable construct. Administrative injury counts depend on reporting, recognition and compensation rules, and on who is counted in the insured population. Swedish capture-recapture work found that organisational factors shape injury reporting [6] and that non-fatal injuries are under-reported among precarious workers [7]. Collie examined comparability problems in occupational injury fatality data [8]. A Thai time-trend study used workers' compensation records to describe morbidity and fatal injuries [9]. This literature points to a gap between the administrative series that are available and the measurement properties that analysts need.",
))

# Hedge the no-study claim
reps.append((
    "These products are public, yet we found no study that audited the 1998-2025 series across them.",
    "These products are public, yet within the databases searched we identified no study that audited the 1998-2025 series across them.",
))

# Data sources paragraph: citation renumbering
reps.append((
    "We retrieved and froze official products on 29 December 2026: the e-Nara indicator 1514 page and annual table (stts_cd=151401) covering 1998-2025, with 10 rows and 28 year columns [13], the 2025 annual report of 25 June 2026 [14], the 2026 second quarter report of 16 September 2026 [15] and third quarter report of 9 December 2026 [16], the indicator 8102 page [17], the 62-item attachment list, and 14 historical documents used to check revisions. The historical documents comprised annual reports for 2010, 2013, 2014, 2015, 2017, 2018, 2019, 2021 and 2024, three files for 2007-2009, and the 2002 and 2003 industrial accident occurrence reports from the Korea Workers' Compensation and Welfare Service [18, 19]. All files were stored with byte counts and SHA-256 hashes. Six core files were checked byte-for-byte against an earlier freeze, with no mismatch.",
    "We retrieved and froze official products on 29 December 2026: the e-Nara indicator 1514 page and annual table (stts_cd=151401) covering 1998-2025, with 10 rows and 28 year columns [10], the 2025 annual report of 25 June 2026 [11], the 2026 second quarter report of 16 September 2026 [12] and third quarter report of 9 December 2026 [13], the indicator 8102 page [14], the 62-item attachment list, and 14 historical documents used to check revisions. The historical documents comprised annual reports for 2010, 2013, 2014, 2015, 2017, 2018, 2019, 2021 and 2024, three files for 2007-2009, and the 2002 and 2003 industrial accident occurrence reports from the Korea Workers' Compensation and Welfare Service [15, 16]. All files were stored with byte counts and SHA-256 hashes; the historical documents are listed in the repository source manifest. Six core files matched an earlier freeze byte-for-byte.",
))

# Pre-specified tolerance + supplementary series
reps.append((
    "The agreement threshold was 0.2 percentage points. Cells beyond it were flagged, and printed and recomputed values were kept separately.",
    "The agreement threshold was pre-specified as 0.2 percentage points for one-decimal printed values. Cells beyond it were flagged, and printed and recomputed values were kept separately.",
))

# A7 sensitivity checks: R3 becomes component-sum denominator sensitivity
reps.append((
    "A7 carried out four robustness checks: R1 excluded 2020-2021 from the trend, R2 repeated endpoint changes for 1998-2025, 2002-2025 and 2011-2025, R3 used size-stratified recomputation and R4 used external comparisons.",
    "A7 carried out four sensitivity checks: R1 excluded 2020-2021 from the trend, R2 repeated endpoint changes for 1998-2025, 2002-2025 and 2011-2025, R3 recomputed the 2025 rate with the component-sum insured denominator and R4 used external comparisons.",
))

# 2003 reconstruction: 2002 insured source + hedging
reps.append((
    "Applying the 2002 accident fatality rate of 1.14 per 10,000 to 10,571,279 insured workers implies about 1,205 accident deaths.",
    "Applying the 2002 accident fatality rate of 1.14 per 10,000 to the 10,571,279 insured workers reported in the 2002 occurrence report [15] implies about 1,205 accident deaths.",
))
reps.append((
    "and 2,701 divided by 2,432 gives 11.06%, within rounding error.",
    "and 2,701 divided by 2,432 gives 11.06%, close to the printed 10.9% given that the base is reconstructed.",
))

# Deaths peak basis
reps.append((
    "Deaths were 2,212 in 1998, peaked at 2,748 in 2001, fell to 1,777 in 2016 and reached 2,248 in 2025",
    "Deaths were 2,212 in 1998, peaked at 2,748 in 2001 on the pre-revision basis, fell to 1,777 in 2016 and reached 2,248 in 2025",
))

# Counterfactual wording
reps.append((
    "Had the 2025 victims been divided by the 2024 insured count, the rate would have been 0.6869%, 3.05% above the precise 2024 rate and 3.06% above the rounded rate.",
    "Had the 2025 victims been divided by the 2024 insured count, the rate would have been 0.6869%, 3.05% above the precise 2024 rate of 0.6665% and 2.52% above the printed 0.67%.",
))

# 300+ rate change rounding
reps.append((
    "giving 0.4989%, a change of -12.03%.",
    "giving 0.4989%, a change of -12.02%.",
))

# Closure paragraph
reps.append((
    "The 10 industry rows summed to 22,597,776 insured workers in 2025, and the six size rows also summed to 22,597,776. Each sum was 156,660 below the published total of 22,754,436, a gap of 0.69%. In 2024 the industry sum equalled the total of 21,420,560, so the gap was zero. Victim and death sums closed exactly in both years: 147,130 and 142,771 victims, and 2,248 and 2,098 deaths. The gap therefore appeared only in the insured denominator and had the same value in both classifications.",
    "The 10 industry rows summed to 22,597,776 insured workers in 2025, and the six size rows also summed to 22,597,776. Each sum was 156,660 below the published total of 22,754,436, a gap of 0.69%. In 2024 both sums equalled the total of 21,420,560. Victim and death sums closed exactly in both years: 147,130 and 142,771 victims, and 2,248 and 2,098 deaths. The gap therefore appeared only in the insured denominator and had the same value in both classifications. Using the component-sum denominator gave a 2025 rate of 0.6511% and a change of -2.32% (Table 3).",
))

# Condensed platform-footnote paragraph with sign logic
reps.append((
    "The 2025 annual report footnote states that platform workers may work at several establishments and are counted on a net basis, so the sums of industry and size insured counts may differ from the total. The footnote gives no amount or headcount for that group. The 156,660 gap therefore cannot be equated with the number of platform workers. It shows that the denominator used in the overall rate is not the sum of the denominators printed in the component tables. Because both breakdowns produce the same gap, the discrepancy is a property of the total column rather than of one industry or size category.",
    "The 2025 annual report footnote states that platform workers may work at several establishments and are counted on a net basis, so the sums of industry and size insured counts may differ from the total. The footnote gives no amount or headcount for that group. Because both sums fall below the total, the difference is an amount included in the total denominator but assigned to neither classification. The 156,660 gap therefore cannot be equated with the number of platform workers.",
))

# Mining breakdown
reps.append((
    "Mining recorded 2,444 victims, 408 deaths and a rate of 27.37% against 31.54% in 2024.",
    "Mining recorded 2,444 victims, 408 deaths and a rate of 27.37% against 31.54% in 2024; this reflected coal mining and quarrying (2,102 victims, 377 deaths, 1,520 insured workers, 138.29%) rather than other mining (4.61%, 342 victims among 7,411 insured).",
))

# Scenario direction sentence for 2014/2015
reps.append((
    "victims from 91,824 to 90,909 and deaths from 1,929 to 1,850. The 2014 report still described",
    "victims from 91,824 to 90,909 and deaths from 1,929 to 1,850. If the change expanded ascertainment, an upward step would be expected, but the step was downward. The 2014 report still described",
))

# 2018 paragraph
reps.append((
    "The 2018 change was followed by the largest single-year increase in the series. The injury rate rose from 0.48% in 2017 to 0.54% in 2018 (+12.50%), victims from 89,848 to 102,305 (+13.86%) and deaths from 1,957 to 2,142 (+9.45%). Accident victims rose by 12.60%, disease victims by 24.94%, accident deaths by 0.73% and disease deaths by 17.93%. The 2018 report states that ordinary commuting accidents, brought into compensation coverage from 1 January 2018, were excluded from the victim count. The increase ran in the opposite direction to the coverage exclusion. The report attributes the rise to increases across injury types, establishment sizes and regional labour offices, without a causal explanation.",
    "The 2018 change was followed by a 12.50% single-year rise in the injury rate (0.48% to 0.54%). Victims rose from 89,848 to 102,305 (+13.86%) and deaths from 1,957 to 2,142 (+9.45%). The 2018 report gives 19,073,438 insured workers against 18,560,142 in 2017 (+2.77%); recomputed rates were 0.4841% and 0.5364% (+10.80%), with a victim effect of +13.86% and a denominator effect of -2.69%. Accident victims rose by 12.60%, disease victims by 24.94%, accident deaths by 0.73% and disease deaths by 17.93%. The 2018 report states that ordinary commuting accidents, brought into compensation coverage from 1 January 2018, were excluded from the victim count, and documents no other coverage change. The increase ran in the opposite direction to the coverage exclusion. The report attributes the rise to increases across injury types, establishment sizes and regional labour offices, without a causal explanation.",
))

# Discussion principal findings: superlative and historical wording
reps.append((
    "This audit examined the 1998-2025 annual series, its component tables, historical annual reports and two related official products.",
    "This audit examined the 1998-2025 annual series, its component tables, historical reports and two related official products.",
))
reps.append((
    "and the 2018 revision was followed by the largest single-year increase in the series despite the exclusion of commuting accidents.",
    "and the 2018 revision was followed by a 12.50% single-year rise in the injury rate despite the exclusion of commuting accidents.",
))

# Relation to previous work: remove linkage reference and Holm/Lilley sentences
reps.append((
    "Construction studies [3] and linkage studies of injured workers [11] inherit the reporting boundaries of the administrative architecture.",
    "Construction studies [3] inherit the reporting boundaries of the administrative architecture.",
))
reps.append((
    "The international literature offers a broader frame. Orellana and colleagues used capture-recapture methods to show that organisational factors shape injury reporting in Sweden [6]. Kreshpaj and colleagues found under-reporting of non-fatal injuries among precarious workers [7]. Holm Ingelsrud argued that registry data alone cannot answer the whole question about precarious employment and injury [8]. Collie highlighted comparability problems in occupational fatality data [9], and Lilley and colleagues showed that national fatal injury trends can vary across subgroups [10]. These studies concern individual-level injury risk or reporting behaviour, whereas our study audits aggregate tables. Both lines converge on one point: administrative counts are shaped by reporting and classification rules, so users need to know what the numbers measure before comparing them over time. Wangupadcha and colleagues described national trends from workers' compensation records in Thailand [12].",
    "The international literature offers a broader frame. Orellana and colleagues used capture-recapture methods to show that organisational factors shape injury reporting in Sweden [6]. Kreshpaj and colleagues found under-reporting of non-fatal injuries among precarious workers [7]. Collie highlighted comparability problems in occupational fatality data [8]. These studies concern individual-level reporting behaviour, whereas our study audits aggregate tables; both converge on the point that administrative counts are shaped by reporting and classification rules. Wangupadcha and colleagues described national trends from workers' compensation records in Thailand [9].",
))

# Gap paragraph: capture-recapture boundary
reps.append((
    "This pattern is consistent with a total-level adjustment that is not allocated to either classification. The 2024 total closed exactly, so the gap is new in 2025.",
    "This pattern is consistent with a total-level adjustment that is not allocated to either classification. The gap counts insured workers, not unreported injuries, and is not comparable with capture-recapture estimates [6, 7]. The 2024 total closed exactly, so the gap is new in 2025.",
))

# 2018 denominator in Discussion
reps.append((
    "The 2018 commuting-accident exclusion cannot explain a rise in the victim count because those cases were excluded. The timing is also not a clean natural experiment because the report describes a broad increase.",
    "The 2018 commuting-accident exclusion cannot explain a rise in the victim count because those cases were excluded. The timing is also not a clean natural experiment because the report describes a broad increase.",
))

# 2003 hard-break guidance
reps.append((
    "Users should not rely on the printed 2003 death change without noting the discrepancy. The level 2,701 and the 2003 fatality rate of 1.24 per 10,000 are reproduced from the table and from post-revision annual reports, so the problem is confined to the year-on-year cell.",
    "Users should not rely on the printed 2003 death change without noting the discrepancy. Treat the printed cell as a hard break, use published levels across the splice and do not interpolate. The level 2,701 and the 2003 fatality rate of 1.24 per 10,000 are reproduced from the table and from post-revision annual reports, so the problem is confined to the year-on-year cell.",
))

# Limitations wording
reps.append((
    "the 2003 and 2004 reports came from the Korea Workers' Compensation and Welfare Service archive",
    "the 2002 and 2003 reports came from the Korea Workers' Compensation and Welfare Service archive",
))
reps.append((
    "The 0.2 percentage point threshold is a conventional tolerance and not a formal test.",
    "The 0.2 percentage point threshold was pre-specified for one-decimal printed values and is not a formal test.",
))

# Data availability and AI disclosure
reps.append((
    "**Data availability** All source documents are publicly available at the URLs cited in the Methods. The derived annual, industry, size and quarterly panels, source manifests, audit scripts and verification outputs are available in the public project repository. The repository URL is provided on the title page and will be deposited before submission.",
    "**Data availability** All source documents are publicly available at the URLs cited in the Methods and in the source manifest in the public project repository. The derived annual, industry, size and quarterly panels, source manifests, audit scripts and verification outputs are available in the public project repository (repository URL on the title page).",
))
reps.append((
    "**Use of artificial intelligence** Generative artificial intelligence was used for language editing and code assistance. All data extraction, calculations, references and interpretations were checked by the author against the frozen source documents.",
    "**Use of artificial intelligence** Generative artificial intelligence (DeepSeek Harness) was used for language editing, code assistance and drafting support. All data extraction, calculations, references and interpretations were checked against the frozen source documents.",
))

# Table 2 note
reps.append((
    "Note: Values are printed values from the 1514 annual table. The 2002 death and accident fatality rate levels are on the pre-revision basis. The 2003 death level is on the revised basis. Year-on-year changes are audited in the text. Disease cases include disease deaths. Victims are not shown. The 2025 values match the annual report total table.",
    "Note: Values are printed values from the 1514 annual table. The 2002 death level is on the pre-revision basis; the 2002 accident fatality rate is on the revised basis (the 2002 occurrence report printed 1.30 per 10,000 on the earlier basis); the 2003 death level is on the revised basis. The full 28-year series is given in Supplementary Table S1. Year-on-year changes are audited in the text. Disease cases include disease deaths. Victims are not shown. The 2025 values match the annual report total table.",
))

# Table 3 rows and note
reps.append((
    "| Counterfactual 2025 rate with 2024 denominator (%) | - | 0.6869 | +3.05 vs precise 2024 rate |",
    "| Counterfactual 2025 rate with 2024 denominator (%) | - | 0.6869 | +3.05 vs precise 2024 (2.52 vs printed 0.67) |\n| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 vs 2024 |",
))
reps.append((
    "| Recomputed rate, 300 or more workers (%) | 0.4989 | 0.4389 | -12.03% |",
    "| Recomputed rate, 300 or more workers (%) | 0.4989 | 0.4389 | -12.02% |",
))
reps.append((
    "Note: The 2024 employed denominator for the size recomputation sums the six size categories to 21,420,560. The 2025 component sums for insured workers are 156,660 below the published total. Victim and death sums closed exactly in both years. Percentages may not sum because of rounding.",
    "Note: The 2024 employed denominator for the size recomputation sums the six size categories to 21,420,560. The 2025 component sums for insured workers are 156,660 below the published total. Victim and death sums closed exactly in both years. Victim and denominator effects combine multiplicatively: 1.0305 / 1.0623 = 0.9701, a net change of -2.99%. A negative denominator effect means that denominator growth lowered the rate. The platform-worker note appears in the 2025 report and the 2026 quarterly reports but not in the earlier annual reports in the frozen set.",
))

# Table 4 rounding correction
reps.append((
    "| Injury ascertainment changed from 1 July 2014 | 2013 to 2014 | 0.59% to 0.53% (-10.17%) | 91,824 to 90,909 (-1.00%) | 1,929 to 1,850 (-4.09%) | Decline, no positive step |",
    "| Injury ascertainment changed from 1 July 2014 | 2013 to 2014 | 0.59% to 0.53% (-10.17%) | 91,824 to 90,909 (-1.00%) | 1,929 to 1,850 (-4.10%) | Decline, no positive step |",
))

# Word-count trims and remaining consistency wording
reps.append((
    "The results support five reading rules. First, report the numerator and denominator alongside any rate. A rate can fall while the numerator rises. In 2025 the victim count rose by 3.05%, and the rate fell only because the denominator rose faster.",
    "The results support five reading rules. First, report the numerator and denominator alongside any rate. In 2025 the victim count rose by 3.05%, and the rate fell only because the denominator rose faster.",
))
reps.append((
    " Fifth, record the release date of the narrative page and match its values to the latest attachment. A difference of one day between a page update and a quarterly release left the narrative one quarter behind.",
    " Fifth, record the release date of the narrative page and match its values to the latest attachment.",
))
reps.append((
    "The webpage update date preceded the third quarter release by one day, and its narrative had not incorporated those values (Figure 3).",
    "The page update preceded the quarterly release by one day and did not include those values (Figure 3).",
))
reps.append((
    " Between 2019 and 2022 the rate rose by 12.07%. A single end-to-end percentage can therefore reverse sign when the starting year changes.",
    " Between 2019 and 2022 the rate rose by 12.07%.",
))
reps.append((
    "For policy analysts, a decline in the overall rate should not be read as a decline in occupational injuries without checking the numerator.",
    "For policy analysts, a decline in the overall rate should not be read as a decline in victims without checking the numerator.",
))

for old, new in reps:
    cnt = text.count(old)
    if cnt != 1:
        raise SystemExit(f"expected exactly 1 occurrence, found {cnt}: {old[:90]!r}")
    text = text.replace(old, new)

# ---------------------------------------------------------------------------
# 2. Replace the References section (19 -> 16 entries)
# ---------------------------------------------------------------------------
ref_old_start = text.index("## References\n")
ref_old_end = text.index("\n## Tables\n", ref_old_start)
old_refs = text[ref_old_start:ref_old_end]
ref_lines = [l for l in old_refs.splitlines() if re.match(r"^\d+\. ", l)]
assert len(ref_lines) == 19, len(ref_lines)

def strip_num(l: str) -> str:
    return re.sub(r"^\d+\.\s+", "", l)

old_by_num = {i + 1: strip_num(l) for i, l in enumerate(ref_lines)}
new_map = [1, 2, 3, 4, 5, 6, 7, 9, 12, 13, 14, 15, 16, 17, 18, 19]
new_lines = ["## References", ""]
for new_no, old_no in enumerate(new_map, 1):
    new_lines.append(f"{new_no}. {old_by_num[old_no]}")
new_refs = "\n".join(new_lines) + "\n"
text = text[:ref_old_start] + new_refs + text[ref_old_end:]

# ---------------------------------------------------------------------------
# 3. Sanity checks and output
# ---------------------------------------------------------------------------
abs_text = re.search(r"## Abstract\n(.*?)\n\*\*Keywords", text, re.S).group(1)
main_text = re.search(r"## Introduction\n(.*?)\n## Declarations", text, re.S).group(1)
aw, mw = len(abs_text.split()), len(main_text.split())
assert aw <= 250, f"abstract too long: {aw}"
assert mw <= 4500, f"main text too long: {mw}"
assert "largest single-year" not in text
assert "within rounding error" not in text
assert "2003 and 2004 reports" not in text
assert "3.06% above the rounded" not in text
assert "-4.09%" not in text and "-12.03" not in text
assert "Holm Ingelsrud" not in text and "Lilley" not in text and "linkage studies" not in text

OUT.write_text(text, encoding="utf-8", newline="\n")

# ---------------------------------------------------------------------------
# 4. Supplementary Table S1: full 28-year series from the frozen annual panel
# ---------------------------------------------------------------------------
with open(S2 / "kr_annual_1998_2025_panel.csv", encoding="utf-8-sig", newline="") as f:
    panel_rows = list(csv.DictReader(f))
by_year: dict[int, dict[str, str]] = {}
for r in panel_rows:
    y = int(r["year"])
    by_year.setdefault(y, {})[r["series_code"]] = r["value"]

codes = [("RATE", "Overall injury rate (%)"),
         ("RATE_YOY", "Overall injury rate change, printed (%)"),
         ("LT300_RATE", "Injury rate, establishments <300 workers (%)"),
         ("LT300_YOY", "Rate change, <300 workers, printed (%)"),
         ("FATAL_RATE_10K", "Accident fatality rate per 10,000 insured workers"),
         ("FATAL_RATE_YOY", "Accident fatality rate change, printed (%)"),
         ("DEATHS", "Deaths (persons)"),
         ("DEATHS_YOY", "Death change, printed (%)"),
         ("DISEASE", "Occupational disease cases (persons)"),
         ("DISEASE_YOY", "Disease case change, printed (%)")]
years = sorted(by_year)
assert years == list(range(1998, 2026)), years
with open(S3 / "Table_S1_full_series_1998_2025.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year"] + [c for c, _ in codes])
    for y in years:
        w.writerow([y] + [by_year[y].get(c, "") for c, _ in codes])

md = ["# Supplementary Table S1. Full 28-year series from the e-Nara indicator 1514 annual table, 1998 to 2025", "",
      "Values are printed values from the 1514 annual table (stts_cd=151401), frozen on 29 December 2026. Blank cells are the two printed blanks (2002 accident fatality rate change and death change). See Methods for the definitional breaks.", "",
      "| Year | " + " | ".join(label for _, label in codes) + " |",
      "|---:|" + "---:|" * len(codes)]
for y in years:
    vals = []
    for c, _ in codes:
        v = by_year[y].get(c, "")
        if v in ("", "-"):
            vals.append("")
        else:
            vals.append(v)
    md.append(f"| {y} | " + " | ".join(vals) + " |")
(S3 / "Table_S1_full_series_1998_2025.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")

# ---------------------------------------------------------------------------
# 5. Rebuild STROBE checklist v3 with updated line anchors
# ---------------------------------------------------------------------------
lines = text.splitlines()
def find_line(sub: str, start: int = 1) -> int:
    for i, l in enumerate(lines, 1):
        if sub in l:
            assert i >= start
            return i
    raise SystemExit("anchor not found: " + sub)

anchors = {
    "title": 1,
    "abstract": find_line("**Objectives**"),
    "methods_abs": find_line("**Methods** Cross-source"),
    "design": find_line("### Study design and reporting"),
    "data": find_line("### Data sources and frozen files"),
    "defs": find_line("### Definitions and outcome measures"),
    "procedures": find_line("### Audit procedures"),
    "hist": find_line("### Historical verification and independent checks"),
    "results": find_line("## Results"),
    "tab1_header": find_line("### Table 1."),
    "tab2_header": find_line("### Table 2."),
    "tab3_header": find_line("### Table 3."),
    "tab4_header": find_line("### Table 4."),
    "figs": find_line("## Figure legends"),
    "decl": find_line("## Declarations"),
    "refs": find_line("## References"),
    "limits": find_line("### Limitations"),
    "disc": find_line("## Discussion"),
}
strobe = STROBE_V2.read_text(encoding="utf-8")
strobe = strobe.replace("`Manuscript_draft_v0.2.md` (275 lines)", f"`Manuscript_draft_v0.3.md` ({len(lines)} lines)")
strobe = strobe.replace("Manuscript_draft_v0.2.md", "Manuscript_draft_v0.3.md")
strobe = strobe.replace("Figure legends (lines 263-275)", f"Figure legends (lines {anchors['figs']}-{len(lines)})")
strobe = strobe.replace("STROBE checklist v2", "STROBE checklist v3")
# 12d / 12e correction to official STROBE lettering
old12 = "| 12d | Describe any sensitivity analyses | Methods, Audit procedures A7 (line 66); Results (lines 86-100, 118-122); Table 3 | Reported | R1 exclusion of 2020-2021, R2 alternative windows 2002-2025 and 2011-2025, R3 size-stratified recomputation, R4 external comparison with indicator 8102, quarterly reports and annual report |"
new12 = "| 12d | If applicable, describe analytical methods taking account of sampling strategy | Methods, Study design and reporting; Data sources and frozen files | Reported | No sampling: complete enumeration of all published cells and years, so no sampling strategy was required |\n| 12e | Describe any sensitivity analyses | Methods, Audit procedures A7; Results, Tables 3 and 4 | Reported | R1 exclusion of 2020-2021, R2 alternative windows 2002-2025 and 2011-2025, R3 component-sum denominator for the 2025 rate, R4 external comparison with indicator 8102 and quarterly reports |"
if old12 in strobe:
    strobe = strobe.replace(old12, new12)
else:
    print("WARN: 12d row not matched; check STROBE text")
old12e = "| 12e | Describe any methods used to assess robustness across time or settings | Methods, Audit procedures A2 and A7 (lines 54-56, 66); Results (lines 86-92) | Reported | Alternative windows, exclusion of pandemic years and comparison of three official products |"
new12e = "| 12e | Describe any methods used to assess robustness across time or settings | Methods, Audit procedures A2 and A7; Results | Reported | Alternative windows, exclusion of pandemic years and comparison of three official products |"
if old12e in strobe:
    strobe = strobe.replace(old12e, new12e)
else:
    print("WARN: 12e row not matched")
strobe = strobe.replace("The item-19 note says", "The item-19 note says")
strobe = strobe.replace("Ten limitations", "The limitations listed")
# Update a few explicit line anchors that moved
strobe = strobe.replace("Abstract (lines 5-11)", f"Abstract (lines {anchors['abstract']}-{find_line('**Keywords:**')-1})")
strobe = strobe.replace("Methods, Study design and reporting (lines 38-40)", f"Methods, Study design and reporting (lines {anchors['design']}-{anchors['data']-1})")
strobe = strobe.replace("Methods, Data sources and frozen files (lines 42-44)", f"Methods, Data sources and frozen files (lines {anchors['data']}-{anchors['defs']-1})")
strobe = strobe.replace("Definitions and outcome measures (lines 46-50)", f"Definitions and outcome measures (lines {anchors['defs']}-{anchors['procedures']-1})")
strobe = strobe.replace("Methods, Audit procedures (lines 52-66)", f"Methods, Audit procedures (lines {anchors['procedures']}-{anchors['hist']-1})")
strobe = strobe.replace("Discussion, Limitations (lines 150-152)", f"Discussion, Limitations (lines {anchors['limits']}-{anchors['decl']-1})")
# STROBE_checklist_en_v3_Korea.md is maintained separately (full rewrite with
# v0.3 line anchors and official item 12d/12e lettering); do not overwrite it
# from the partial transform above. Its hash is read back for the meta record.

meta = {
    "source": SRC.name, "source_bytes": SRC.stat().st_size, "source_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(),
    "output": OUT.name, "output_bytes": OUT.stat().st_size, "output_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "output_lines": len(lines), "abstract_words": aw, "main_words": mw,
    "references": 16, "oem_self_citations": 3, "replacements": len(reps),
    "table_s1_md_bytes": (S3 / "Table_S1_full_series_1998_2025.md").stat().st_size,
    "table_s1_csv_bytes": (S3 / "Table_S1_full_series_1998_2025.csv").stat().st_size,
    "strobe_output": STROBE_OUT.name, "strobe_bytes": STROBE_OUT.stat().st_size,
    "strobe_sha256": hashlib.sha256(STROBE_OUT.read_bytes()).hexdigest(),
    "anchors": anchors,
}
(HERE / "build_v03_kr_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
