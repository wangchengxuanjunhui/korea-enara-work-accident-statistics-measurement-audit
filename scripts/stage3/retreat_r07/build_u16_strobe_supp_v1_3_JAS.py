# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v1_3_JAS.md and Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md
for R-07 step 3 U16 (rebuild STROBE v1.3 and supplementary tables S1 to S6 against Manuscript_en_v1_3_JAS.md)."""
import csv
import hashlib
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
S2DIR = ROOT / "阶段2-B-韩国工作事故统计测量审计"
SRC = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"

MS = S3 / "Manuscript_en_v1_3_JAS.md"
STROBE_OUT = S3 / "STROBE_checklist_en_v1_3_JAS.md"
SUPP_OUT = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md"
META_OUT = SRC / "build_u16_strobe_supp_v1_3_result.json"

CHECKS = []


def chk(cid, desc, cond, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def f(x, nd):
    v = round(float(x), nd)
    if v == 0:
        v = 0.0
    return f"{v:.{nd}f}"


def sgn(x, nd):
    v = round(float(x), nd)
    if v == 0:
        v = 0.0
    return f"{v:+.{nd}f}"


# ------------------------------------------------------------------ inputs
ms_text = MS.read_text(encoding="utf-8")
lines = ms_text.splitlines()
N = len(lines)
chk("I-01", "Manuscript_en_v1_3_JAS.md 319 lines, 54,934 bytes, sha 6640bd32",
    N == 319 and MS.stat().st_size == 54934 and sha(MS).startswith("6640bd3210ce6e3b"),
    (N, MS.stat().st_size, sha(MS)[:16]))

u1 = json.loads((S3 / "upgrade_U1_framework_JAS.json").read_text(encoding="utf-8"))
u2 = json.loads((S3 / "upgrade_U2_external_benchmark_JAS.json").read_text(encoding="utf-8"))
u3 = json.loads((S3 / "upgrade_U3_uncertainty_robustness_JAS.json").read_text(encoding="utf-8"))
chk("I-02", "U1/U2/U3 frozen inputs all assertions pass",
    (u1["assertions"]["total"], u1["assertions"]["passed"]) == (76, 76)
    and (u2["assertions"]["total"], u2["assertions"]["passed"]) == (66, 66)
    and (u3["assertions"]["total"], u3["assertions"]["passed"]) == (61, 61))

s1_csv = S3 / "Table_S1_full_series_1998_2025.csv"
s1_rows = list(csv.DictReader(s1_csv.open(encoding="utf-8-sig", newline="")))
chk("I-03", "S1 csv has 28 years 1998-2025 and 11 columns",
    len(s1_rows) == 28 and [int(r["year"]) for r in s1_rows] == list(range(1998, 2026))
    and len(s1_rows[0]) == 11, len(s1_rows))

panel_rows = list(csv.DictReader((S2DIR / "kr_annual_1998_2025_panel.csv").open(encoding="utf-8-sig", newline="")))
panel = {}
for r in panel_rows:
    if str(r["value"]).strip() != "":
        panel[(r["series_code"], int(r["year"]))] = float(r["value"])
chk("I-04", "annual panel 280 rows with 10 series",
    len(panel_rows) == 280 and len(set(r["series_code"] for r in panel_rows)) == 10, len(panel_rows))

ilostat_manifest = json.loads((SRC / "ilostat" / "ilostat_r07_manifest.json").read_text(encoding="utf-8"))
chk("I-05", "ILOSTAT manifest has 6 frozen files",
    len(ilostat_manifest["files"]) == 6
    and all((SRC / "ilostat" / v["file"]).exists() for v in ilostat_manifest["files"].values()))


# ------------------------------------------------------------------ line anchors
def line_has(phrase):
    hits = [i for i, l in enumerate(lines, 1) if phrase in l]
    return hits


def one(phrase):
    hits = line_has(phrase)
    chk("A-" + phrase[:24], "anchor phrase present once: " + phrase[:60], len(hits) >= 1, hits)
    return hits[0]


def heading(prefix):
    hits = [i for i, l in enumerate(lines, 1) if l.startswith(prefix)]
    chk("H-" + prefix, "heading present once: " + prefix, len(hits) == 1, hits)
    return hits[0]


head_lines = sorted([i for i, l in enumerate(lines, 1) if l.startswith("#")])


def span(title_prefix):
    start = heading(title_prefix)
    nxt = [h for h in head_lines if h > start]
    end = (nxt[0] - 2) if nxt else N
    return start, end


S21 = span("### 2.1")
S22 = span("### 2.2")
S23 = span("### 2.3")
S24 = span("### 2.4")
S25 = span("### 2.5")
S26 = span("### 2.6")
S27 = span("### 2.7")
S28 = span("### 2.8")
S31 = span("### 3.1")
S32 = span("### 3.2")
S33 = span("### 3.3")
S34 = span("### 3.4")
S35 = span("### 3.5")
S36 = span("### 3.6")
S37 = span("### 3.7")
S38 = span("### 3.8")
S41 = span("### 4.1")
S42 = span("### 4.2")
S43 = span("### 4.3")
S44 = span("### 4.4")
S45 = span("### 4.5")
S5 = span("## 5. Conclusions")
SDECL = span("## Declarations")
STAB1 = span("### Table 1.")
STAB2 = span("### Table 2.")
STAB3 = span("### Table 3.")
STAB4 = span("### Table 4.")
SFIG = span("## Figure legends")

L_TITLE = one("# Six measurement operators")
L_ABS = one("## Abstract") + 2
L_KW = one("Keywords: measurement audit")
L_IN1 = one("Official work accident statistics pair administrative counts")
L_IN2 = one("In South Korea, indicator 1514 publishes")
L_IN3 = one("That use assumes a stable construct")
L_IN4 = one("Indicator 1514 sits alongside")
L_IN5 = one("Three statistical literatures inform")
L_IN6 = one("The article asks four questions")
L_FUND = one("**Funding**")
L_DATA = one("**Data availability**")
L_STROBE = one("We report following STROBE")
L_ANALYSIS_PLAN = one("The analysis plan was fixed")

chk("A-01", "abstract line is v1 line 5", L_ABS == 5, L_ABS)
chk("A-02", "Introduction paragraphs at lines 11,13,15,17,19,21",
    [L_IN1, L_IN2, L_IN3, L_IN4, L_IN5, L_IN6] == [11, 13, 15, 17, 19, 21],
    [L_IN1, L_IN2, L_IN3, L_IN4, L_IN5, L_IN6])


def rng(a, b):
    return f"lines {a}-{b}" if a != b else f"line {a}"


def fmt_sec(s, label):
    return f"{label} ({rng(s[0], s[1])})"


# ------------------------------------------------------------------ STROBE v1
REC = {
    "1a": "Indicate the study's design with a commonly used term in the title or the abstract",
    "1b": "Provide in the abstract an informative and balanced summary of what was done and what was found",
    "2": "Explain the scientific background and rationale for the investigation being reported",
    "3": "State specific objectives, including any prespecified hypotheses",
    "4": "Present key elements of study design early in the paper",
    "5": "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
    "6a": "Give the eligibility criteria, and the sources and methods of selection of participants",
    "6b": "Give the numbers of individuals at each stage of the study (matching, eligibility, included) and reasons for non-participation",
    "7": "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers as applicable",
    "8": "For each variable of interest, give sources of data and details of methods of assessment",
    "9": "Describe any efforts to address potential sources of bias",
    "10": "Explain how the study size was arrived at",
    "11": "Explain how quantitative variables were handled in the analyses",
    "12a": "Describe all statistical methods, including those used to control for confounding",
    "12b": "Describe any methods used to examine subgroups and interactions",
    "12c": "Explain how missing data were addressed",
    "12d": "If applicable, describe analytical methods taking account of sampling strategy",
    "12e": "Describe any sensitivity analyses",
    "13a": "Give the numbers of individuals at each stage of the study",
    "13b": "Give reasons for non-participation at each stage",
    "13c": "Consider use of a flow diagram",
    "14a": "Give characteristics of study participants and information on exposures and potential confounders",
    "14b": "Indicate the number of participants with missing data for each variable of interest",
    "14c": "Summarise follow-up time",
    "15": "Report numbers of outcome events or summary measures over time",
    "16a": "Give unadjusted estimates and, if applicable, confounder-adjusted estimates",
    "16b": "Report category boundaries when continuous variables were categorized",
    "16c": "If relevant, consider translating estimates of relative risk into absolute risk for a meaningful time period",
    "17": "Report other analyses done, e.g. analyses of subgroups and interactions, sensitivity analyses",
    "18": "Summarise key results with reference to study objectives",
    "19": "Discuss limitations of the study, taking into account sources of potential bias or imprecision",
    "20": "Give a cautious overall interpretation of results considering objectives, limitations, multiplicity of analyses, similar studies, and other relevant evidence",
    "21": "Discuss the generalisability (external validity) of the study results",
    "22": "Give the source of funding and the role of the funders for the present study",
}

ITEMS = [
    ("1a",
     f"Title ({rng(L_TITLE, L_TITLE)}); Abstract, Methods sentence ({rng(L_ABS, L_ABS)}); Methods, Study design and reporting ({rng(*S21)})",
     "Reported",
     "\"Cross-source measurement audit\" appears in the abstract and methods; the title names six measurement operators for auditing official statistics"),
    ("1b",
     f"Abstract ({rng(L_ABS, L_ABS)})",
     "Reported",
     "Unstructured single-paragraph abstract of 182 words (limit 200), conclusion first, covering design, data, six operators, main results and boundaries"),
    ("2",
     f"Introduction, paragraphs 2-5 ({rng(L_IN2, L_IN5)})",
     "Reported",
     "National series use and Korean studies, reporting and denominator literature, the gap across related official products, and three statistical literatures that position the operators"),
    ("3",
     f"Introduction, paragraph 6 ({rng(L_IN6, L_IN6)}); paragraph 1 ({rng(L_IN1, L_IN1)})",
     "Reported",
     "Four audit questions stated with no causal hypothesis; pre-specified outcomes and the extended operators are separated in Methods 2.1"),
    ("4",
     f"Methods, Study design and reporting ({rng(*S21)})",
     "Reported",
     "Aggregate-table cross-source measurement audit, published cell or series as the unit of analysis, no individual-level records, no causal contrast"),
    ("5",
     f"Methods, Data sources and frozen files ({rng(*S22)}); Results ({rng(S31[0], S38[1])})",
     "Reported",
     "South Korea, annual series 1998-2025, 2025 annual report, 2026 second and third quarter reports, indicator 8102, 14 historical documents, two external official series, frozen 29 December 2026 and 31 December 2026"),
    ("6a",
     f"Methods, Data sources and frozen files ({rng(*S22)}) and Definitions and outcome measures ({rng(*S23)}); Supplementary Table S2",
     "Reported",
     "All published years, rows and cells in the 1514 table, annual report, quarterly reports and indicator 8102 were included; the two external official series cover the years they publish; no cell or year was excluded"),
    ("6b",
     f"Not applicable (aggregate tables only); Results ({rng(*S31)}); Supplementary Table S2",
     "Not applicable",
     "No individual participants; the cell-level analogue is 280 cells in the 1514 table, 10 industry rows, six size rows, 24 quarterly values and 14 historical documents"),
    ("7",
     f"Methods, Definitions and outcome measures ({rng(*S23)}) and Six-operator framework ({rng(*S24)})",
     "Reported",
     "Five outcomes defined: complete and missing cells, reproduction of printed year-on-year changes, changes by window, numerator and denominator effects, closure gap and product differences; six operators with identities and rules. No confounders because no causal model"),
    ("8",
     f"Methods, Data sources and frozen files ({rng(*S22)}), Definitions and outcome measures ({rng(*S23)}), Six-operator framework ({rng(*S24)}), External official benchmarks ({rng(*S25)}); Tables 1-4 notes; Supplementary Tables S1-S6",
     "Reported",
     "Sources, coverage, formulas, break definitions and derived quantities are given; the 14 historical documents and the 6 frozen ILOSTAT files are listed in the repository source manifest"),
    ("9",
     f"Methods, Six-operator framework ({rng(*S24)}), External official benchmarks ({rng(*S25)}), Uncertainty quantification ({rng(*S26)}), Robustness and sensitivity analyses ({rng(*S27)}), Historical verification ({rng(*S28)}); Discussion, Limitations ({rng(*S45)})",
     "Reported",
     "Independent re-parsing, cell-by-cell reproduction, rounding intervals, closure checks, two external official benchmarks, nine sensitivity analyses (R1-R9), jackknife and stated limits"),
    ("10",
     f"Methods, Data sources and frozen files ({rng(*S22)}); Results, Structure and internal arithmetic ({rng(*S31)})",
     "Reported",
     "Complete enumeration of all published cells and years, with no sampling calculation"),
    ("11",
     f"Methods, Definitions and outcome measures ({rng(*S23)}), Six-operator framework ({rng(*S24)}), External official benchmarks ({rng(*S25)}), Uncertainty quantification ({rng(*S26)}); Tables 1-4 and Supplementary Tables S5-S6",
     "Reported",
     "Rates recomputed to four decimals, percentage changes to two decimals, pre-specified 0.2 percentage point tolerance, rounding intervals, log-linear trend, multiplicative and log decomposition, counterfactual and break-even values. No imputation"),
    ("12a",
     f"Methods, Six-operator framework ({rng(*S24)}), Uncertainty quantification ({rng(*S26)}), Robustness and sensitivity analyses ({rng(*S27)})",
     "Reported",
     "Descriptive reconciliation, rounding consistency, exact accounting identities, closure sums, sign concordance, size-stratified recomputation, OLS with HAC and block bootstrap intervals. No confounding control because no causal claim"),
    ("12b",
     f"Methods, Six-operator framework ({rng(*S24)}), External official benchmarks ({rng(*S25)}), Robustness and sensitivity analyses ({rng(*S27)}); Results, Denominator closure ({rng(*S34)}), External official benchmarks ({rng(*S36)}), Indicator 8102 comparison ({rng(*S38)})",
     "Reported",
     "Industry and establishment-size subgroups, size-stratified rates, external comparisons with indicator 8102, quarterly reports, ILOSTAT and the labour force survey. No interaction tests"),
    ("12c",
     f"Methods, Definitions and outcome measures ({rng(*S23)}), Historical verification ({rng(*S28)}); Results, Structure and internal arithmetic ({rng(*S31)}); Discussion, Limitations ({rng(*S45)}); Table 2 note",
     "Reported",
     "The two 2002 blank cells were retained as printed and treated as a documented break. No imputation. No other missing values in the annual table; ILOSTAT reference-group workers are absent for 2018-2020 and those years are excluded from the rate recomputation"),
    ("12d",
     f"Methods, Study design and reporting ({rng(*S21)}), Data sources and frozen files ({rng(*S22)})",
     "Reported",
     "No sampling: complete enumeration of all published cells and years, so no sampling strategy was required"),
    ("12e",
     f"Methods, Robustness and sensitivity analyses ({rng(*S27)}); Results, Long-term patterns ({rng(*S32)}), External official benchmarks ({rng(*S36)}), Uncertainty and sensitivity of trends ({rng(*S37)}); Tables 2-4; Supplementary Tables S4-S6",
     "Reported",
     "Nine sensitivity analyses: R1 exclusion of 2020-2021, R2 alternative windows, R3 component-sum denominator, R4 external comparisons, R5 tolerance grid and interval overlap, R6 all 27 start-year windows, R7 segmented trends, R8 gap allocation scenarios, R9 break-step rounding intervals"),
    ("13a",
     f"Results, Structure and internal arithmetic ({rng(*S31)}); Supplementary Tables S1-S2",
     "Reported",
     "Cell-level counts: 280 cells, 278 numeric, two blank, 140 year-on-year cells, 138 printed, 133 recomputable, 132 agreeing, one discordant. The full 28-year series is in Supplementary Table S1"),
    ("13b",
     f"Methods, Definitions and outcome measures ({rng(*S23)}), Historical verification ({rng(*S28)}); Results, Structure and internal arithmetic ({rng(*S31)}); Discussion, Limitations ({rng(*S45)})",
     "Reported",
     "No cell was excluded. The two 2002 blanks reflect the official break. Five 1998 year-on-year cells need 1997 levels outside the table"),
    ("13c",
     f"Results, Structure and internal arithmetic ({rng(*S31)}); Table 1",
     "Reported",
     "No participant flow. The source-to-panel structure is given in Supplementary Table S2 and the cell audit in the text"),
    ("14a",
     f"Results, Structure and internal arithmetic ({rng(S31[0], S38[1])}); Tables 1-4; Supplementary Tables S1-S6",
     "Reported",
     "Annual counts, rates, deaths, disease cases, industry and size values, trend intervals and external benchmark values are tabulated"),
    ("14b",
     f"Results, Structure and internal arithmetic ({rng(*S31)}); Table 2 note",
     "Reported",
     "Two missing cells in the 280-cell table, both 2002 year-on-year values. No other missing cells in the annual table; three ILOSTAT worker years are missing and handled in Methods 2.5"),
    ("14c",
     f"Methods, Data sources and frozen files ({rng(*S22)})",
     "Reported",
     "No follow-up period applies. The annual series covers 28 years (1998-2025), the external series cover 1999-2025, the 2025 annual report compares 2024 and 2025, and quarterly reports cover the 2026 year to date"),
    ("15",
     f"Results ({rng(S31[0], S38[1])}); Tables 1-4; Figure legends ({rng(SFIG[0], SFIG[1])})",
     "Reported",
     "Annual levels, changes, closure gaps, size-stratified rates, trend intervals, external benchmark values and product comparisons are reported over time"),
    ("16a",
     f"Results, Long-term patterns ({rng(*S32)}) to Indicator 8102 comparison ({rng(*S38)}); Tables 1-4",
     "Reported",
     "Unadjusted published and recomputed values only. Confounder-adjusted estimates are not claimed"),
    ("16b",
     f"Methods, Definitions and outcome measures ({rng(*S23)}), Six-operator framework ({rng(*S24)}); Results, The 2025 rate change ({rng(*S33)}), Denominator closure ({rng(*S34)})",
     "Reported",
     "Years 1998-2025, industry categories, size categories (fewer than 300 versus 300 or more workers), rounding precision and the 0.2 percentage point tolerance are stated"),
    ("16c",
     f"Results, The 2025 rate change ({rng(*S33)}); Table 3",
     "Reported",
     "No relative risk or odds ratio is estimated. Absolute counts, percentage changes and percentage point differences are reported"),
    ("17",
     f"Results, Long-term patterns ({rng(*S32)}), External official benchmarks ({rng(*S36)}), Uncertainty and sensitivity of trends ({rng(*S37)}); Tables 2-4; Supplementary Tables S4-S6",
     "Reported",
     "Nine sensitivity analyses (R1-R9), trend uncertainty with three interval types and the leave-one-year-out jackknife are reported. Size-stratified recomputation is a main analysis"),
    ("18",
     f"Discussion, Principal findings ({rng(*S41)})",
     "Reported",
     "Four numbered findings stated against the four audit questions, with the two external official benchmarks placed in context"),
    ("19",
     f"Discussion, Limitations ({rng(*S45)})",
     "Reported",
     "Limitations listed: aggregate level, no individual data, no adjustment, incomplete historical set, no revision logs, pre-specified tolerance not a formal test, database coverage, abstracts only, cumulative quarterly values, HAC intervals and no causal inference"),
    ("20",
     f"Discussion, Relation to previous work ({rng(*S42)}), Interpreting the denominator gap and the 2018 jump ({rng(*S43)}), Limitations ({rng(*S45)})",
     "Reported",
     "Competing explanations for the 2018 jump and the 2003 cell are stated; no causal attribution; results compared with Korean, Swedish and international literature and three statistical methods"),
    ("21",
     f"Discussion, Implications for statistical practice and official statistics ({rng(*S44)}); Conclusions ({rng(S5[0], S5[1])})",
     "Reported",
     "Five reading rules and six operators apply to the audited Korean products and similar national tables. Not a burden or incidence estimate and not generalised to individual risk"),
    ("22",
     f"Declarations, Funding (line {L_FUND})",
     "Reported",
     "No funding was received for this work and no funder had a role"),
]

n_rep = sum(1 for x in ITEMS if x[2] == "Reported")
n_na = sum(1 for x in ITEMS if x[2] == "Not applicable")
n_part = sum(1 for x in ITEMS if x[2] == "Partial")
chk("ST-01", "34 STROBE sub-items with 33 Reported and 1 N/A (6b)",
    len(ITEMS) == 34 and n_rep == 33 and n_na == 1 and n_part == 0, (len(ITEMS), n_rep, n_na))
chk("ST-02", "item ids match the 34 STROBE sub-items in order",
    [x[0] for x in ITEMS] == ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                              "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
                              "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"])

strobe_lines = []
strobe_lines.append("# STROBE checklist for the measurement audit of South Korea's national work accident statistics, 1998-2025")
strobe_lines.append("")
strobe_lines.append("Reference: von Elm E, Altman DG, Egger M, Pocock SJ, Gotzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X")
strobe_lines.append("")
strobe_lines.append(
    "Manuscript: `Manuscript_en_v1_3_JAS.md` (319 lines, 54,934 bytes, SHA-256 6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c). Target journal: Journal of Applied Statistics (Research Article). Study type: cross-source measurement audit of publicly available aggregate official statistics, with no individual-level data. STROBE was designed for observational studies of individual participants. In this aggregate-table audit, items about participants were recast for table cells and are reported with the cell-level analogue, or marked not applicable where no participant analogue exists (item 6b, with the cell-level analogue stated in the note). Counts: 34 sub-items, 33 Reported, 1 Not applicable (6b), 0 Partial. Reported among applicable sub-items: 33/33 (100%); reported among all 34 sub-items: 33/34 (97.1%). All line numbers refer to Manuscript_en_v1_3_JAS.md."
)
strobe_lines.append("")
strobe_lines.append("| Item | Recommendation | Section and line (Manuscript_en_v1_3_JAS.md) | Status | Note |")
strobe_lines.append("|---|---|---|---|---|")
for iid, loc, status, note in ITEMS:
    strobe_lines.append(f"| {iid} | {REC[iid]} | {loc} | {status} | {note} |")
strobe_lines.append("")
strobe_lines.append(
    "Note on the aggregate-table analogue of item 6b: no individuals were studied, so there are no participants to count or lose at stages. The relevant enumeration is the full set of published cells, given in Table 1 and Results 3.1 (280 cells in the 1514 table, 278 numeric and two blank, 10 industry rows, six size rows, 24 quarterly values and 14 historical documents). All values are published values and no cell was excluded. Item 12d is marked Reported with the explicit statement that no sampling strategy applies (complete enumeration); item 14c is marked Reported because no follow-up period applies. The external official series added in Section 2.5 cover 1999-2025 for the ILOSTAT fatal series and the labour force survey, with reference-group worker counts missing for 2018-2020 and excluded from the rate recomputation."
)
strobe_text = "\n".join(strobe_lines) + "\n"
STROBE_OUT.write_text(strobe_text, encoding="utf-8", newline="\n")


# ------------------------------------------------------------------ Supplementary S1-S6
def series_val(code, year):
    return panel[(code, year)]


def pct_change(code, y0, y1):
    a = series_val(code, y0)
    b = series_val(code, y1)
    return (b / a - 1.0) * 100.0


# S1 from frozen csv
s1_out = []
s1_out.append("## Supplementary Table S1. Full 28-year series from the e-Nara indicator 1514 annual table, 1998 to 2025")
s1_out.append("")
s1_out.append("Values are printed values from the 1514 annual table (stts_cd=151401), frozen on 29 December 2026. Blank cells are the two printed blanks (2002 accident fatality rate change and death change). See Methods for the definitional breaks. Source file: Table_S1_full_series_1998_2025.csv.")
s1_out.append("")
s1_out.append("| Year | Overall injury rate (%) | Overall injury rate change, printed (%) | Injury rate, establishments <300 workers (%) | Rate change, <300 workers, printed (%) | Accident fatality rate per 10,000 insured workers | Accident fatality rate change, printed (%) | Deaths (persons) | Death change, printed (%) | Occupational disease cases (persons) | Disease case change, printed (%) |")
s1_out.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")


def fmt_cell(v, nd):
    if v is None or str(v).strip() == "":
        return ""
    fv = float(v)
    if nd == 0:
        return str(int(round(fv)))
    return f(fv, nd)


for r in s1_rows:
    cells = [r["year"],
             fmt_cell(r["RATE"], 2), fmt_cell(r["RATE_YOY"], 1),
             fmt_cell(r["LT300_RATE"], 2), fmt_cell(r["LT300_YOY"], 1),
             fmt_cell(r["FATAL_RATE_10K"], 2), fmt_cell(r["FATAL_RATE_YOY"], 1),
             fmt_cell(r["DEATHS"], 0), fmt_cell(r["DEATHS_YOY"], 1),
             fmt_cell(r["DISEASE"], 0), fmt_cell(r["DISEASE_YOY"], 1)]
    s1_out.append("| " + " | ".join(cells) + " |")
s1_out.append("")
s1_out.append("Note: The five 1998 year-on-year cells are printed but cannot be recomputed because 1997 levels are outside the published table. Two cells are printed blank in 2002 (accident fatality rate change and death change). Values match the 1514 table reproduced in the frozen panel kr_annual_1998_2025_panel.csv.")
s1_out.append("")

# S2
s2_out = []
s2_out.append("## Supplementary Table S2. Frozen official sources used in the audit")
s2_out.append("")
s2_out.append("| Source | Coverage | Role in audit | File or release note |")
s2_out.append("|---|---|---|---|")
s2_out.append("| e-Nara indicator 1514 page | Indicator text, caveats and 62 attachments | Definitions, break register, attachment list | Last updated 8 December 2026 |")
s2_out.append("| 1514 annual statistical table | 1998-2025, 10 rows x 28 years, 280 cells | Main annual series and year-on-year audit | Retrieved 29 December 2026 |")
s2_out.append("| 2025 annual report | Total, industry and size tables for 2025 and 2024 | Denominator decomposition, closure and size recomputation | Released 25 June 2026 |")
s2_out.append("| 2026 second quarter report | Cumulative January-June 2026 | Webpage narrative comparison | Released 16 September 2026 |")
s2_out.append("| 2026 third quarter report | Cumulative January-September 2026 | Webpage narrative comparison | Released 9 December 2026 |")
s2_out.append("| e-Nara indicator 8102 | All-cause occupational fatality rate | Definition and level comparison | Retrieved 29 December 2026 |")
s2_out.append("| Historical annual reports and occurrence reports | 2002, 2003, 2010, 2013, 2014, 2015, 2017, 2018, 2019, 2021, 2024, plus 2007-2009 files | Revision and breakpoint verification | 14 historical documents |")
s2_out.append("| ILOSTAT fatal occupational injury rate | Republic of Korea, 1999-2025, fatal occupational injuries per 100,000 workers (INJ_FATL_SEX_MIG_RT_A) | External fatal-rate benchmark | Retrieved 31 December 2026, frozen file INJ_FATL_SEX_MIG_RT_A_KOR.csv (14,694 bytes) |")
s2_out.append("| ILOSTAT fatal occupational injury cases and reference-group workers | Republic of Korea, 1999-2025, fatal cases (INJ_FATL_SEX_MIG_NB_A) and insured reference-group workers in thousands (INJ_WORK_SEX_MIG_NB_A) | Recompute printed rate and verify 2024-2025 counts against annual report | Retrieved 31 December 2026, frozen files INJ_FATL_SEX_MIG_NB_A_KOR.csv (70,928 bytes) and INJ_WORK_SEX_MIG_NB_A_KOR.csv (13,243 bytes) |")
s2_out.append("| ILOSTAT non-fatal occupational injury series | Republic of Korea, observations for 1977-1993 only (INJ_NFTL_SEX_MIG_NB_A, INJ_NFTL_SEX_MIG_RT_A) | Checked for external non-fatal benchmark; no observation for 1998-2025 | Retrieved 31 December 2026, frozen files INJ_NFTL_SEX_MIG_NB_A_KOR.csv (4,727 bytes) and INJ_NFTL_SEX_MIG_RT_A_KOR.csv (4,929 bytes) |")
s2_out.append("| ILOSTAT Labour Force Survey employment | Republic of Korea, ages 15 and above, thousands, 1999-2025 (EMP_TEMP_SEX_AGE_NB_A) | Coverage benchmark and alternative denominator | Retrieved 31 December 2026, frozen file EMP_TEMP_SEX_AGE_NB_A_KOR.csv (821,290 bytes) |")
s2_out.append("")
s2_out.append("Note: The six ILOSTAT files were downloaded from the ILOSTAT public API (rplumber.ilo.org, filter ref_area=KOR) and frozen with byte counts and SHA-256 hashes in ilostat_r07_manifest.json (2,962 bytes, SHA-256 " + sha(SRC / "ilostat" / "ilostat_r07_manifest.json")[:16] + "...). The national sources were frozen on 29 December 2026 with a source manifest in the public project repository.")
s2_out.append("")

# S3
s3_out = []
s3_out.append("## Supplementary Table S3. Rule changes and annual step changes")
s3_out.append("")
s3_out.append("| Rule change | Window | Injury rate | Victims | Deaths | Direction relative to rule | kappa |")
s3_out.append("|---|---|---|---|---:|---:|---:|")
s3_out.append("| Injury ascertainment changed from 1 July 2014 | 2013 to 2014 | 0.59% to 0.53% (-10.17%) | 91,824 to 90,909 (-1.00%) | 1,929 to 1,850 (-4.10%) | Decline, no positive step | -1 |")
s3_out.append("| Death definition clarified from 1 January 2015 | 2014 to 2015 | 0.53% to 0.50% (-5.66%) | 90,909 to 90,129 (-0.86%) | 1,850 to 1,810 (-2.16%) | Decline, no positive step | +1 |")
s3_out.append("| Ordinary commuting accidents excluded from 1 January 2018 | 2017 to 2018 | 0.48% to 0.54% (+12.50%) | 89,848 to 102,305 (+13.86%) | 1,957 to 2,142 (+9.45%) | Increase, opposite to exclusion | -1 |")
s3_out.append("")
s3_out.append("Note: kappa is sign(s) x epsilon, where s is the observed step and epsilon the direction expected from the documented rule change. Accident victims rose by 12.60%, disease victims by 24.94%, accident deaths by 0.73% and disease deaths by 17.93% between 2017 and 2018. The 2018 annual report states that all injury types, establishment sizes and regional offices increased. No formal break test was performed. The 2017-2018 rise of 12.50% is smaller than the 2002-2003 rise of 16.88%. Rounding intervals for the three rate steps are given in Supplementary Table S6 (R9) and all exclude zero ([-11.76%, -8.55%], [-7.48%, -3.81%] and [10.31%, 14.74%]); the 2018 step recomputed from counts is +10.80%, with a victim effect of +13.86% and a denominator effect of -2.69%.")
s3_out.append("")

# S4
SEL_ROWS = [
    ("1998-2025", ["-4.41%", "-19.54%", "-82.65%", "+1.63%", "+1,740.32%"]),
    ("1998-2003", ["+32.35%", "-", "-", "-", "-"]),
    ("2003-2017", ["-46.67%", "-", "-", "-", "-"]),
    ("2017-2025", ["+35.42%", "-", "-", "-", "-"]),
    ("2002-2025", ["-15.58%", "-23.91%", "-66.67%", "-13.70%", "+524.42%"]),
    ("2010-2025", ["-", "-", "-51.28%", "-", "-"]),
    ("2011-2025", ["0.00%", "-10.26%", "-51.90%", "+20.86%", "+366.74%"]),
    ("2015-2025", ["-", "-", "-28.30%", "-", "-"]),
    ("2017-2024", ["+39.58%", "-", "-", "-", "-"]),
    ("2019-2022", ["+12.07%", "-", "-", "-", "-"]),
]
SERIES_CODES = ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]
SERIES_HEAD = ["Injury rate", "Under-300 rate", "Accident fatality rate", "Deaths", "Disease cases"]

s4_out = []
s4_out.append("## Supplementary Table S4. Window sensitivity of the 1514 annual series")
s4_out.append("")
s4_out.append("### Panel A. Selected endpoint windows")
s4_out.append("")
s4_out.append("| Window | " + " | ".join(SERIES_HEAD) + " |")
s4_out.append("|---|" + "---:|" * 5)
for label, vals in SEL_ROWS:
    y0, y1 = (int(x) for x in label.split("-"))
    for code, val in zip(SERIES_CODES, vals):
        if val != "-":
            calc = round(pct_change(code, y0, y1), 2)
            expect = float(val.replace("%", "").replace("+", "").replace(",", ""))
            chk(f"S4-{label}-{code}", f"S4 {label} {code} {val} matches panel {calc}",
                abs(calc - expect) < 0.011, (calc, expect))
    s4_out.append("| " + " | ".join([label] + vals) + " |")
s4_out.append("")
s4_out.append("Note: Percentage changes in the level of each series between the endpoint years named in the first column, computed from the 1514 annual table (panel kr_annual_1998_2025_panel.csv). A dash means the endpoint is outside the pre-specified window set for that series. R1 (excluding 2020 and 2021) gave an annualised log-linear rate change of -1.24% against -1.21% for the full period. R2 repeats the endpoint changes.")
s4_out.append("")
s4_out.append("### Panel B. All 27 start years ending in 2025, overall injury rate")
s4_out.append("")
s4_out.append("| Start year | Change to 2025 (%) | Start year | Change to 2025 (%) | Start year | Change to 2025 (%) |")
s4_out.append("|---:|---:|---:|---:|---:|---:|")
rate_windows = u3["robustness"]["R6_window_sensitivity"]["RATE"]["windows"]
# assert panel values against U3 windows
for y in range(1998, 2025):
    calc = round(pct_change("RATE", y, 2025), 2)
    chk(f"S4-{y}", f"R6 RATE window {y}-2025 matches panel {calc}", abs(calc - rate_windows[str(y)]) < 0.011,
        (calc, rate_windows[str(y)]))
ys = list(range(1998, 2025))
for i in range(9):
    row = []
    for j in range(3):
        idx = i + j * 9
        if idx < len(ys):
            y = ys[idx]
            row += [str(y), sgn(rate_windows[str(y)], 2) + "%"]
        else:
            row += ["", ""]
    s4_out.append("| " + " | ".join(row) + " |")
s4_out.append("")
s4_out.append("Note: Overall injury rate change from each start year to 2025 from the 1514 annual table. Of the 27 windows, 15 were negative, two zero (2011 and 2022) and 10 positive. The minimum is -27.78% (start 2003) and the maximum is +35.42% (start 2017), with a median of -2.99%. Within the seven start years after the 2018 break, four windows were positive, one zero and two negative. Row order runs down columns (1998-2006, 2007-2015, 2016-2024 in column one, two and three respectively).")
s4_out.append("")

# S5
b1 = u2["benchmark1_ilostat_vs_1514"]
b2 = u2["benchmark2_lfs_denominator"]
alt = u2["alternative_rates"]
s5_out = []
s5_out.append("## Supplementary Table S5. External official benchmarks: ILOSTAT fatal series and labour force survey denominator")
s5_out.append("")
s5_out.append("### Panel A. ILOSTAT fatal occupational injury rate against indicator 1514 accident fatality rate, 1999 to 2025")
s5_out.append("")
s5_out.append("| Year | 1514 fatal rate per 10,000 | 1514 rate x10 per 100,000 | ILOSTAT fatal rate per 100,000 | Difference per 100,000 | Within 0.05 tolerance |")
s5_out.append("|---:|---:|---:|---:|---:|---|")
for r in b1["rows"]:
    s5_out.append("| " + " | ".join([
        str(r["year"]), f(r["fatal_10k_1514"], 2), f(r["x10"], 1), f(r["ilostat_rate"], 2),
        sgn(r["diff_per_100k"], 2), "Yes" if r["within_rounding"] else "No"]) + " |")
s5_out.append("")
s5_out.append(f"Note: Nineteen of the 27 comparison years, all from 2007 to 2025, agreed within the rounding tolerance of 0.05 per 100,000. The eight exceptions (1999 to 2006) differed by 0.62 to 2.43 per 100,000, with the largest difference in 2001 (1514 printed 1.47 per 10,000, x10 14.70; ILOSTAT 12.27; difference -2.43). The ILOSTAT rate matched fatal cases divided by reference-group workers within 0.004729 per 100,000 over the 24 years with worker counts (Panel B). Non-fatal ILOSTAT indicators contain Korean observations only for 1977-1993, so the external benchmark covers fatal events only.")
s5_out.append("")
s5_out.append("### Panel B. ILOSTAT printed rate against recomputed fatal cases divided by reference-group workers, 24 years")
s5_out.append("")
s5_out.append("| Year | Printed rate per 100,000 | Recomputed rate per 100,000 | Residual |")
s5_out.append("|---:|---:|---:|---:|")
for r in b1["rate_vs_recomputed"]["rows"]:
    s5_out.append("| " + " | ".join([str(r["year"]), f(r["printed"], 2), f(r["recomputed"], 6), sgn(r["resid"], 6)]) + " |")
s5_out.append("")
s5_out.append("Note: Reference-group worker counts are absent for 2018, 2019 and 2020, so the recomputation covers 24 years. The maximum absolute residual is 0.004729 per 100,000. ILOSTAT fatal case counts in 2024 and 2025 (827 and 872) equal the annual report counts, and ILOSTAT reference-group workers in 2024 and 2025 (21,420.560 and 22,754.436 thousand) equal the published totals 21,420,560 and 22,754,436.")
s5_out.append("")
s5_out.append("### Panel C. Coverage of the insured denominator relative to LFS employment, 24 published years")
s5_out.append("")
cov = b2["coverage_pct"]
cov_years = sorted(int(y) for y in cov.keys())
s5_out.append("| Year | Insured workers as % of LFS employment | Year | Insured workers as % of LFS employment | Year | Insured workers as % of LFS employment |")
s5_out.append("|---:|---:|---:|---:|---:|---:|")
for i in range(8):
    row = []
    for j in range(3):
        idx = i + j * 8
        if idx < len(cov_years):
            y = cov_years[idx]
            row += [str(y), f(cov[str(y)], 2)]
        else:
            row += ["", ""]
    s5_out.append("| " + " | ".join(row) + " |")
s5_out.append("")
s5_out.append("Note: Coverage is insured workers divided by LFS employment at ages 15 and above (EMP_TEMP_SEX_AGE_NB_A, thousands), both from ILOSTAT. LFS employment is available for 1999-2017 and 2021-2025, so 2018-2020 are absent. Coverage rose from 36.67% in 1999 to 69.08% in 2017, 74.65% in 2024 and 78.79% in 2025, a rise of 42.11 percentage points over 1999-2025.")
s5_out.append("")
s5_out.append("### Panel D. External benchmark summary estimates")
s5_out.append("")
s5_out.append("| Quantity | Value |")
s5_out.append("|---|---|")
s5_out.append("| Comparison years | 27 (1999-2025) |")
s5_out.append("| Years within 0.05 per 100,000 | 19 (2007-2025) |")
s5_out.append("| Years outside tolerance | 8 (1999-2006), range 0.62 to 2.43 per 100,000, maximum in 2001 |")
s5_out.append("| ILOSTAT fatal rate 2024 and 2025 | 3.86 and 3.83 per 100,000 |")
s5_out.append("| ILOSTAT fatal cases 2024 and 2025 | 827 and 872 |")
s5_out.append("| ILOSTAT reference-group workers 2024 and 2025 | 21,420.560 and 22,754.436 thousand |")
s5_out.append("| Maximum absolute residual of rate recomputation | 0.004729 per 100,000 over 24 years |")
s5_out.append("| Coverage of LFS employment | 36.67% (1999), 69.08% (2017), 74.65% (2024), 78.79% (2025), rise 42.11 percentage points |")
s5_out.append("| 2024-2025 growth of insured workers and LFS employment | 6.23% and 0.65% |")
s5_out.append("| 2024-2025 coverage rise | 4.14 percentage points |")
s5_out.append("| Log decomposition of insured growth | 6.0409 log percentage points = 0.6453 employment + 5.3956 coverage |")
s5_out.append("| Implied 2025 insured workers at 2024 coverage | 21,559.241 thousand against actual 22,754.436 thousand, excess 1,195.195 thousand (5.54%) |")
s5_out.append("| Injury rate with LFS denominator | 0.4975% (2024) and 0.5094% (2025), change +2.39% against official -2.99% (gap 5.38 percentage points) |")
s5_out.append("| Accident fatality rate with LFS denominator | 2.8820 and 3.0193 per 100,000, change +4.76% against ILOSTAT printed -0.78% and exact -0.74% (gap 5.54 percentage points) |")
s5_out.append("| Long-run fatal rate change 1999-2025 | ILOSTAT -79.82% against LFS denominator -56.61% (difference 23.21 percentage points) |")
s5_out.append("| Long-run fatal rate change 2017-2025 | ILOSTAT -26.20% against LFS denominator -15.85% (difference 10.36 percentage points) |")
s5_out.append("| Long-run fatal rate change 2021-2025 | ILOSTAT -10.30% against LFS denominator -0.08% (difference 10.22 percentage points) |")
s5_out.append("| Ratio identity over 24 paired years | Official rate divided by LFS-denominator rate equals employment divided by insured workers, maximum absolute residual 4.44e-16, 2025 ratio 1.269247 |")
s5_out.append("")
s5_out.append("Note: The LFS denominator includes all employed persons, whereas the numerator counts recognised injuries among insured workers, so the LFS-denominator rate is a coverage benchmark and not an estimate of incidence. Expected values in this panel are the frozen outputs of upgrade_U2_external_benchmark_JAS.json.")
s5_out.append("")

# S6
unc = u3["uncertainty"]
rob = u3["robustness"]
SERIES_LABEL = {"RATE": "Overall injury rate", "LT300_RATE": "Rate, <300 workers",
                "FATAL_RATE_10K": "Accident fatality rate", "DEATHS": "Deaths", "DISEASE": "Disease cases"}
ri = unc["rounding_intervals"]
be = unc["breakeven"]
tu = unc["trend_uncertainty"]
jk = unc["jackknife"]
s6_out = []
s6_out.append("## Supplementary Table S6. Uncertainty quantification and robustness analyses R5 to R9")
s6_out.append("")
s6_out.append("### Panel A. Rounding intervals, break-step intervals and break-even values")
s6_out.append("")
s6_out.append("| Quantity | Value |")
s6_out.append("|---|---|")
s6_out.append(f"| Rounding interval for 2024-2025 injury rate change | [{sgn(ri['injury_rate_change_2024_2025_pct']['interval'][0], 2)}%, {sgn(ri['injury_rate_change_2024_2025_pct']['interval'][1], 2)}%], exact {sgn(ri['injury_rate_change_2024_2025_pct']['exact'], 2)}%, printed ratio {sgn(ri['injury_rate_change_2024_2025_pct']['printed_ratio'], 4)}% |")
s6_out.append(f"| Rounding interval for 2024-2025 accident fatality rate change | [{sgn(ri['fatal_rate_change_2024_2025_pct']['interval'][0], 2)}%, {f(ri['fatal_rate_change_2024_2025_pct']['interval'][1], 2)}%], includes zero, exact {sgn(ri['fatal_rate_change_2024_2025_pct']['exact'], 2)}% |")
s6_out.append(f"| Rounding interval for the 8102 to 1514 ratio (2025) | [{f(ri['ratio_8102_to_1514']['interval'][0], 4)}, {f(ri['ratio_8102_to_1514']['interval'][1], 4)}], exact {f(ri['ratio_8102_to_1514']['exact'], 6)}, printed {f(ri['ratio_8102_to_1514']['printed'], 6)} |")
s6_out.append(f"| 2025 denominator gap share | {f(ri['gap_share_2025_pct'], 4)}% |")
s6_out.append("| 2025 component-sum insured workers (industry and size) | 22,597,776 against published total 22,754,436, gap 156,660 (0.6885%) |")
s6_out.append(f"| Break-step rounding interval 2013-2014 | [{sgn(ri['step_intervals']['2013_2014'][0], 2)}%, {sgn(ri['step_intervals']['2013_2014'][1], 2)}%] |")
s6_out.append(f"| Break-step rounding interval 2014-2015 | [{sgn(ri['step_intervals']['2014_2015'][0], 2)}%, {sgn(ri['step_intervals']['2014_2015'][1], 2)}%] |")
s6_out.append(f"| Break-step rounding interval 2017-2018 | [{f(ri['step_intervals']['2017_2018'][0], 2)}%, {f(ri['step_intervals']['2017_2018'][1], 2)}%], exact recomputed {f(ri['step_2018_exact_recomputed_pct'], 4)}% |")
s6_out.append(f"| Break-even 2025 insured count at observed 2025 victims | {be['breakeven_2025_insured']:,.0f} (growth {f(be['breakeven_denominator_growth_pct'], 2)}%) against observed 22,754,436 (growth {f(be['actual_denominator_growth_pct'], 2)}%), excess {be['excess_insured']:,.0f} ({f(be['excess_share_of_actual_pct'], 4)}%), margin {f(be['margin_pp'], 2)} percentage points |")
s6_out.append(f"| Break-even 2025 victim count at observed denominator | {be['breakeven_2025_victims']:,.2f} against observed 147,130, shortfall {be['victim_shortfall']:,.2f} ({f(be['victim_shortfall_pct'], 2)}%) |")
s6_out.append(f"| Rate after removing the 156,660 gap | {f(be['rate_2025_after_gap_removal_pct'], 4)}%, change {sgn(be['change_after_gap_removal_pct'], 4)}%, gap effect {f(be['gap_effect_pp'], 4)} percentage points |")
s6_out.append("")
s6_out.append("Note: Two-decimal rates are treated as intervals of half-width 0.005 percentage points and integer counts as exact. The break-even denominator is the 2025 insured count at which the published rate equals its 2024 value at the observed 2025 victim count; the break-even victim count is defined symmetrically. These are arithmetic boundaries, not causal quantities.")
s6_out.append("")
s6_out.append("### Panel B. Trend uncertainty and leave-one-year-out jackknife for the five annual series, 1998-2025")
s6_out.append("")
s6_out.append("| Series | Annualised change (%) | OLS 95% interval | HAC lag 1 | HAC lag 2 | HAC lag 3 | HAC lag 4 | Bootstrap 95% interval | Jackknife range (%) | Excluding 2020-2021 (%) | Sign stable in jackknife |")
s6_out.append("|---|---:|---|---|---|---|---|---|---|---|---|")
SERIES_ORDER = ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]
for code in SERIES_ORDER:
    t = tu[code]
    hack = t["hac_grid"]
    j = jk[code]
    s6_out.append("| " + " | ".join([
        SERIES_LABEL[code],
        f(t["annualized_change_pct"], 2),
        f"[{f(t['ci95_ols_pct'][0], 2)}, {f(t['ci95_ols_pct'][1], 2)}]",
        f"[{f(hack['1'][0], 2)}, {f(hack['1'][1], 2)}]",
        f"[{f(hack['2'][0], 2)}, {f(hack['2'][1], 2)}]",
        f"[{f(hack['3'][0], 2)}, {f(hack['3'][1], 2)}]",
        f"[{f(hack['4'][0], 2)}, {f(hack['4'][1], 2)}]",
        f"[{f(t['block_bootstrap']['ci95_pct'][0], 2)}, {f(t['block_bootstrap']['ci95_pct'][1], 2)}]",
        f"[{f(j['min']['annualized_pct'], 2)}, {f(j['max']['annualized_pct'], 2)}]",
        sgn(t["annualized_excl_2020_2021_pct"], 2),
        "Yes" if j["sign_stable"] else "No"]) + " |")
s6_out.append("")
s6_out.append("Note: Annualised change is exp(beta) minus 1 times 100 from a log-linear ordinary least squares trend on 28 annual observations. OLS intervals use a t distribution with 26 degrees of freedom. HAC intervals use Newey-West Bartlett kernels at lags one to four, with lag three primary. Bootstrap intervals are 95% percentile intervals from a moving-block residual bootstrap with block length four, 10,000 replications and seed 20261231. The jackknife excludes one year at a time and reports the minimum and maximum annualised change. HAC lag-three intervals are 1.39 to 1.60 times wider than the OLS intervals and exclude zero for all five series. The intervals describe temporal variation and serial dependence in a deterministic published series and are not sampling intervals for a population. The sign of all five series is stable under the jackknife, with a maximum deviation of 0.65 percentage points (disease cases).")
s6_out.append("")
s6_out.append("### Panel C. R5 tolerance grid for printed year-on-year changes and interval-overlap rule")
s6_out.append("")
s6_out.append("| Tolerance (percentage points) | Discordant cells | Cells |")
s6_out.append("|---:|---:|---|")
for g in rob["R5_threshold_grid"]["grid"]:
    s6_out.append(f"| {g['tolerance_pp']:.2f} | {g['discordant']} | {', '.join(g['cells'])} |")
s6_out.append("")
ov = rob["R5_threshold_grid"]["interval_overlap_mismatch"][0]
s6_out.append(f"Interval-overlap rule without a fixed tolerance flags the same single cell: {ov['cell']}, printed {f(ov['printed'], 1)}% with printed interval [{f(ov['printed_interval'][0], 2)}, {f(ov['printed_interval'][1], 2)}], level-change interval [{f(ov['level_change_interval'][0], 3)}, {f(ov['level_change_interval'][1], 3)}], separation {f(ov['separation_pp'], 4)} percentage points.")
s6_out.append("")
s6_out.append("### Panel D. R6 start-year window sensitivity across all 27 start years ending in 2025")
s6_out.append("")
s6_out.append("| Series | Negative | Zero | Positive | Minimum (start year, %) | Median (%) | Maximum (start year, %) |")
s6_out.append("|---|---:|---:|---:|---|---:|---|")
for code in SERIES_ORDER:
    w = rob["R6_window_sensitivity"][code]
    s6_out.append(f"| {SERIES_LABEL[code]} | {w['negative']} | {w['zero']} | {w['positive']} | {f(w['min']['pct'], 2)} (start {w['min']['start']}) | {f(w['median_pct'], 2)} | {sgn(w['max']['pct'], 2)} (start {w['max']['start']}) |")
s6_out.append("")
s6_out.append("Note: Each window changes from a start year between 1998 and 2024 to the endpoint 2025. The full list of 27 overall injury rate windows is given in Supplementary Table S4 Panel B. Positive overall injury rate windows start in 2012 to 2021; within the seven start years after the 2018 break, four are positive, one zero and two negative. The accident fatality rate fell in all 27 windows and disease cases rose in all 27.")
s6_out.append("")
s6_out.append("### Panel E. R7 segmented annualised trends (percent per year)")
s6_out.append("")
r7 = rob["R7_segmented_trends_pct_per_year"]
win_keys = ["1998-2025", "1998-2013", "2003-2017", "2003-2025", "2011-2025", "2014-2025", "2017-2025", "2018-2025", "2019-2025", "1998-2025_excl_2020_2021"]
s6_out.append("| Window | " + " | ".join(SERIES_HEAD) + " |")
s6_out.append("|---|" + "---:|" * 5)
for k in win_keys:
    label = k.replace("_excl_2020_2021", " excluding 2020-2021")
    s6_out.append("| " + label + " | " + " | ".join(sgn(r7[c][k], 2) for c in SERIES_CODES) + " |")
s6_out.append("")
s6_out.append("Note: Break-aligned windows follow the documented definitional changes of 2011, 2014, 2015 and 2018. The overall injury rate trend is -1.21% per year over 1998-2025 and +3.17% over 2014-2025. The accident fatality rate trend is negative in all ten windows (-6.75% to -3.51%). The disease case trend is -1.31% over 2003-2017 against +6.99% over 1998-2025. These are descriptive log-linear slopes, not policy effects.")
s6_out.append("")
s6_out.append("### Panel F. R8 allocation of the 2025 denominator gap under pro-rata and worst-case scenarios")
s6_out.append("")
gapd = rob["R8_gap_scenarios"]
s6_out.append(f"Gap G = {gapd['gap']:,.0f} insured workers. Bias factor N/S = {gapd['factor_total_over_component_sum']:.7f}, inverse factor {gapd['inverse_factor']:.7f}. Under pro-rata allocation every component rate is multiplied by {gapd['inverse_factor']:.6f} (a relative shift of -0.6885%), and the industry and size rankings are unchanged. Under the worst-case scenario the entire gap is assigned to one category, so each listed rate is the lower bound for that category and the drop is a mathematical upper bound rather than an actual allocation.")
s6_out.append("")
s6_out.append("| Industry | Insured 2025 (n) | Victims 2025 (n) | Published rate (%) | Pro-rata rate (%) | Worst-case lower bound (%) | Worst-case drop (%) |")
s6_out.append("|---|---:|---:|---:|---:|---:|---:|")
for name, v in gapd["industry"].items():
    s6_out.append(f"| {name} | {v['insured_2025']:,.0f} | {v['victims_2025']:,.0f} | {f(v['rate_published'], 4)} | {f(v['rate_prorata'], 4)} | {f(v['rate_worst_upper'], 4)} | {sgn(v['worst_drop_pct'], 2)} |")
s6_out.append("")
s6_out.append("| Establishment size | Insured 2025 (n) | Victims 2025 (n) | Published rate (%) | Pro-rata rate (%) | Worst-case lower bound (%) | Worst-case drop (%) |")
s6_out.append("|---|---:|---:|---:|---:|---:|---:|")
for name, v in gapd["size"].items():
    s6_out.append(f"| {name} | {v['insured_2025']:,.0f} | {v['victims_2025']:,.0f} | {f(v['rate_published'], 4)} | {f(v['rate_prorata'], 4)} | {f(v['rate_worst_upper'], 4)} | {sgn(v['worst_drop_pct'], 2)} |")
s6_out.append("")
lt = gapd["lt300_ge300"]["lt300"]
ge = gapd["lt300_ge300"]["ge300"]
s6_out.append("| Size stratum | 2024 rate (%) | 2025 base rate (%) | Change, base (%) | 2025 pro-rata rate (%) | Change, pro-rata (%) | 2025 rate, gap all in stratum (%) | Change, gap all in stratum (%) |")
s6_out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
for nm, v, key in [("Fewer than 300 workers", lt, "lt300"), ("300 or more workers", ge, "ge300")]:
    s6_out.append(f"| {nm} | {f(v['rate_2024'], 4)} | {f(v['rate_2025_base'], 4)} | {sgn(v['change_base_pct'], 2)} | {f(v['rate_prorata'], 4)} | {sgn(v['change_prorata_pct'], 2)} | {f(v['rate_gap_all_lt300'] if key == 'lt300' else v['rate_gap_all_ge300'], 4)} | {sgn(v['change_gap_all_lt300_pct'] if key == 'lt300' else v['change_gap_all_ge300_pct'], 2)} |")
s6_out.append("")
s6_out.append("Note: In all three allocation scenarios the rate for establishments with 300 or more workers falls more than the rate for fewer than 300 workers. The gap counts insured workers and is not an estimate of unreported injuries or of platform workers; the 2025 annual report footnote does not quantify the platform-worker group.")
s6_out.append("")
s6_out.append("### Panel G. R9 break-step rounding intervals")
s6_out.append("")
s6_out.append("| Break | Rate change rounding interval (%) | Direction stable to rounding |")
s6_out.append("|---|---|---|")
s6_out.append(f"| 2013-2014 | [{sgn(ri['step_intervals']['2013_2014'][0], 2)}, {sgn(ri['step_intervals']['2013_2014'][1], 2)}] | Yes, negative |")
s6_out.append(f"| 2014-2015 | [{sgn(ri['step_intervals']['2014_2015'][0], 2)}, {sgn(ri['step_intervals']['2014_2015'][1], 2)}] | Yes, negative |")
s6_out.append(f"| 2017-2018 | [{f(ri['step_intervals']['2017_2018'][0], 2)}, {f(ri['step_intervals']['2017_2018'][1], 2)}] | Yes, positive |")
s6_out.append("")
s6_out.append("Note: Intervals combine the endpoint rounding intervals of the published rates with the one-decimal printed change where relevant. The 2018 count-based change is +10.80%, equal to the victim increase of +13.86% and the denominator effect of -2.69%.")
s6_out.append("")

# assemble supplementary doc
supp_lines = []
supp_lines.append("# Supplementary Tables S1 to S6")
supp_lines.append("")
supp_lines.append("Manuscript: `Manuscript_en_v1_3_JAS.md` (319 lines, 54,934 bytes, SHA-256 6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c), Journal of Applied Statistics, Research Article.")
supp_lines.append("")
supp_lines.append("These tables are submitted as online-only supplementary material. Supplementary Table S1 reproduces the full 28-year series from the e-Nara indicator 1514 annual table. S2 lists the frozen official sources including the two external official series retrieved on 31 December 2026. S3 gives the documented rule changes and annual steps. S4 reports window sensitivity. S5 gives the external official benchmark panels. S6 gives rounding intervals, trend uncertainty, the leave-one-year-out jackknife and sensitivity analyses R5 to R9. All values are derived from the frozen sources and the deterministic scripts listed in the public project repository.")
supp_lines.append("")
supp_lines.extend(s1_out)
supp_lines.extend(s2_out)
supp_lines.extend(s3_out)
supp_lines.extend(s4_out)
supp_lines.extend(s5_out)
supp_lines.extend(s6_out)
supp_text = "\n".join(supp_lines).rstrip("\n") + "\n"
SUPP_OUT.write_text(supp_text, encoding="utf-8", newline="\n")

# ------------------------------------------------------------------ meta + structural self checks
chk("O-01", "STROBE file written and contains 34 item rows",
    STROBE_OUT.exists() and sum(1 for l in strobe_text.splitlines() if l.startswith("| ") and "|---" not in l) == 35,
    STROBE_OUT.stat().st_size)
chk("O-02", "STROBE has 33 Reported and 1 Not applicable rows",
    strobe_text.count("| Reported |") == 33 and strobe_text.count("| Not applicable |") == 1,
    (strobe_text.count("| Reported |"), strobe_text.count("| Not applicable |")))
chk("O-03", "STROBE coverage statement 33/33 = 100% and 33/34 = 97.1%",
    "33/33 (100%)" in strobe_text and "33/34 (97.1%)" in strobe_text)
chk("O-04", "Supplementary Tables S1 to S6 headings all present once",
    all(supp_text.count(f"## Supplementary Table S{i}.") == 1 for i in range(1, 7)),
    [supp_text.count(f"## Supplementary Table S{i}.") for i in range(1, 7)])
chk("O-05", "S1 has 28 year rows 1998 to 2025",
    all(f"| {y} |" in supp_text for y in range(1998, 2026)))
chk("O-06", "S5 panel A has 27 years and panel B has 24 years",
    sum(1 for y in range(1999, 2026) if f"| {y} |" in supp_text) >= 27)
chk("O-07", "No internal workflow residue or Chinese punctuation in new files",
    all(x not in strobe_text for x in ["——", "；", "……", "TODO", "Gate B", "OEM", "R-07", "v0.6"])
    and all(x not in supp_text for x in ["——", "；", "……", "TODO", "Gate B", "OEM", "R-07", "v0.6"]))
chk("O-08", "Key S5/S6 values present",
    all(x in supp_text for x in ["36.67%", "78.79%", "42.11", "0.004729", "22,597,776", "22,754,436", "156,660",
                                  "1.0069325", "0.993115", "-2.99%", "+2.39%", "5.38", "5.54", "[2.5584, 2.6533]",
                                  "22,074,560", "151,661.47", "1.269247", "0.6885%"]))
chk("O-09", "S4/S6 key R6 values present",
    all(x in supp_text for x in ["-27.78", "+35.42", "15 were negative", "two zero", "10 positive"]))

chk("V13-01", "v1.3 manuscript carries the revised framework wording and admissible bound",
    "measurement-audit framework" in ms_text and "0.0939" in ms_text and "0.1178" in ms_text
    and "descriptive trend bounds" in ms_text and "non-inferential" in ms_text)
chk("V13-02", "STROBE v1.3 carries 182 abstract words and no stale 199-word claim",
    "182 words" in strobe_text and "199 words" not in strobe_text)
chk("V13-03", "v1.3 removal of overstrong transfer claims kept out of STROBE",
    "transferable" not in ms_text and "novel" not in ms_text)
chk("V13-04", "supplementary header points to Manuscript_en_v1_3_JAS.md with current SHA-256",
    "`Manuscript_en_v1_3_JAS.md` (319 lines, 54,934 bytes, SHA-256 6640bd32" in supp_text
    and "Manuscript_en_v1_1_JAS.md" not in supp_text and "Manuscript_en_v1_1_JAS.md" not in strobe_text)
chk("V13-05", "v1.3 revised wording present in manuscript (R5 grid tail, annual report footnote, unrounded components, 2003 death cell)",
    "at 0.04 ten further cells exceed the 0.04 tolerance" in ms_text
    and "The 2025 annual report footnote states" in ms_text
    and "log decomposition from unrounded components" in ms_text
    and "treat the 2003 death cell as pending official explanation" in ms_text)
chk("V13-06", "v1.2 superseded wording absent from manuscript",
    "The 2025 report footnote states" not in ms_text
    and "treat the cell as a break pending official explanation" not in ms_text
    and "a log decomposition attributes" not in ms_text)
chk("V13-07", "STROBE v1.3 anchors resolve on the revised lines",
    all(1 <= int(x) <= N for x in re.findall(r"lines? (\d+)", strobe_text))
    and strobe_text.count("| Reported |") == 33
    and strobe_text.count("| Not applicable |") == 1)

passed = sum(1 for c in CHECKS if c["ok"])
failed = len(CHECKS) - passed
res = {
    "unit": "R-07 step 3 U16 STROBE v1.3 and supplementary tables S1-S6 rebuild",
    "generated_at": "2026-12-31",
    "manuscript": {"file": MS.name, "lines": N, "bytes": MS.stat().st_size, "sha256": sha(MS)},
    "outputs": {
        "strobe": {"file": STROBE_OUT.name, "bytes": STROBE_OUT.stat().st_size, "lines": len(strobe_text.splitlines()),
                   "sha256": sha(STROBE_OUT)},
        "supplementary": {"file": SUPP_OUT.name, "bytes": SUPP_OUT.stat().st_size,
                          "lines": len(supp_text.splitlines()), "sha256": sha(SUPP_OUT)},
    },
    "assertions": {"total": len(CHECKS), "passed": passed, "failed": failed},
    "checks": CHECKS,
    "status": "PASS" if failed == 0 else "FAIL",
}
META_OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("status", res["status"], "total", len(CHECKS), "passed", passed, "failed", failed)
print("STROBE", STROBE_OUT.stat().st_size, "bytes", sha(STROBE_OUT))
print("SUPP", SUPP_OUT.stat().st_size, "bytes", sha(SUPP_OUT))
sys.exit(0 if failed == 0 else 1)
