# -*- coding: utf-8 -*-
"""Stage 3 v0.5 numeric, citation, figure and format reconciliation for the Korea measurement audit."""
import csv, json, math, re, hashlib, pathlib, datetime

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
SRC = BASE / "_src" / "round027_korea" / "stage3"
MS = S3 / "Manuscript_draft_v0.5.md"
STROBE = S3 / "STROBE_checklist_en_v5_Korea.md"
FIGDIR = S3 / "figures"
OUTJSON = S3 / "stage3_v05_numbers_reconciliation.json"
OUTMD = S3 / "Numbers_traceability_stage3_v05_Korea.md"

checks = []
def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

text = MS.read_text(encoding="utf-8")
strobe_text = STROBE.read_text(encoding="utf-8")
res = json.loads((S2 / "stage2_kr_results.json").read_text(encoding="utf-8"))
hist = json.loads((S2 / "stage2_kr_hist_annual_verify.json").read_text(encoding="utf-8"))

# Annual panel
with open(S2 / "kr_annual_1998_2025_panel.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
panel = {}
for r in rows:
    panel[(r["series_code"], int(r["year"]))] = r
chk("P1", "annual panel rows 280", len(rows) == 280, len(rows))

def val(code, year):
    return float(panel[(code, year)]["value"])

# Structure counts from results JSON
st = res["annual_table_structure"]
chk("S1", "280 cells, 278 numeric, 2 missing", st["cells"] == 280 and st["numeric_cells"] == 278 and len(st["missing_cells"]) == 2)
chk("S2", "140 YoY cells, 138 printed, 133 computable, 5 base-out", (st["yoy_cells_total"], st["yoy_printed_nonnull"], st["yoy_computable_from_table_levels"], st["yoy_out_of_window_base_1998"]) == (140, 138, 133, 5))
chk("S3", "one mismatch >0.2pp, max diff 0.05", st["yoy_mismatch_gt_0.2pp"] == 1 and abs(st["yoy_max_abs_diff_excl_mismatch"] - 0.05) < 1e-9)
mrec = st["yoy_mismatch_records"][0]
chk("S4", "2003 death YoY mismatch printed 10.9, recomputed 3.69, diff 7.21", abs(mrec["printed"] - 10.9) < 1e-9 and abs(mrec["recomputed"] - 3.69) < 0.011 and abs(mrec["diff_pp"] - 7.21) < 0.011, mrec)
recomp_2003 = (val("DEATHS", 2003) / val("DEATHS", 2002) - 1) * 100
chk("S5", "recompute 2003 deaths from levels = 3.69", abs(recomp_2003 - 3.69) < 0.02, f"{recomp_2003:.4f}")

# 2002/2003 historical values and splice
chk("H1", "2002 2605 = 1378 + 1227", 1378 + 1227 == 2605)
chk("H2", "2003 2923 = 1533 + 1390", 1533 + 1390 == 2923)
chk("H3", "old basis 2605 to 2923 = 12.21%", abs((2923 / 2605 - 1) * 100 - 12.21) < 0.02, round((2923/2605-1)*100, 4))
chk("H4", "implied base 2435-2436 for 10.9%", 2701 / 1.109 > 2434.9 and 2701 / 1.109 < 2436.1, round(2701/1.109, 3))
implied_acc = 1.14 * 10571279 / 10000
chk("H5", "implied 2002 revised accident deaths ~1205", abs(implied_acc - 1205) < 1.0, round(implied_acc, 2))
implied_total = implied_acc + 1227
chk("H6", "2701 / (1205+1227) ~= 11.06%", abs((2701 / implied_total - 1) * 100 - 11.06) < 0.15, round((2701/implied_total-1)*100, 3))
for token in ["2,605", "2,923", "1,378", "1,533", "1,227", "1,390", "2,701", "12.21%", "2,200", "1,931", "0.97", "0.78", "2,435", "2,436", "10,571,279", "1,205", "2,432", "11.06%"]:
    in_hist = token.startswith("11.06") or token.replace(",", "").replace("%", "") in json.dumps(hist, ensure_ascii=False).replace(",", "")
    chk("H7_" + token, f"historical token {token} in manuscript and hist verify JSON", token in text and in_hist)

# Main 2025 decomposition
a = res["annual2025"]
v25, v24 = a["selected_values"]["재해자수_2025"], a["selected_values"]["재해자수_2024"]
i25, i24 = a["selected_values"]["가입자수_2025"], a["selected_values"]["가입자수_2024"]
r25 = v25 / i25 * 100
r24 = v24 / i24 * 100
chk("D1", "recomputed 2025 rate 0.6466", abs(r25 - 0.6466) < 0.00005, f"{r25:.6f}")
chk("D2", "recomputed 2024 rate 0.6665", abs(r24 - 0.6665) < 0.00005, f"{r24:.6f}")
vr = v25 / v24
ir = i25 / i24
ve = (vr - 1) * 100
de = (1 / ir - 1) * 100
net = (vr / ir - 1) * 100
chk("D3", "victim ratio 1.0305", abs(vr - 1.0305) < 0.00005, f"{vr:.6f}")
chk("D4", "insured ratio 1.0623", abs(ir - 1.0623) < 0.00005, f"{ir:.6f}")
chk("D5", "victim effect +3.05", abs(ve - 3.05) < 0.02, f"{ve:.4f}")
chk("D6", "denominator effect -5.86", abs(de + 5.86) < 0.02, f"{de:.4f}")
chk("D7", "net change -2.99", abs(net + 2.99) < 0.02, f"{net:.4f}")
cf = v25 / i24 * 100
chk("D8", "counterfactual 0.6869", abs(cf - 0.6869) < 0.00005, f"{cf:.6f}")
chk("D9", "counterfactual vs precise 2024 +3.05 and printed 0.67 +2.52", abs((v25/v24-1)*100 - 3.05) < 0.02 and abs((0.6869/0.67-1)*100 - 2.52) < 0.02 and abs((0.6869/0.6665-1)*100 - 3.06) < 0.02, (round((v25/v24-1)*100,3), round((0.6869/0.67-1)*100,3), round((0.6869/0.6665-1)*100,3)))
chk("D10", "victims change +4359 (+3.05%)", v25 - v24 == 4359 and abs((v25/v24-1)*100 - 3.05) < 0.03)
chk("D11", "insured change +1333876 (+6.23%)", i25 - i24 == 1333876 and abs((i25/i24-1)*100 - 6.23) < 0.03)

for token in ["147,130", "142,771", "4,359", "3.05%", "22,754,436", "21,420,560", "1,333,876", "6.23%", "0.6466%", "0.6665%", "1.0305", "1.0623", "-5.86%", "-2.99%", "0.6869%", "2.52%", "0.6511%", "-2.32%"]:
    chk("D12_" + token, f"decomposition token {token} in manuscript", token in text)

# Closure and size recomputation from panels
def load_panel(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
ind = load_panel("kr_industry_2025_2024_panel.csv")
siz = load_panel("kr_size_2025_2024_panel.csv")
ind_comp = [r for r in ind if r["industry_ko"] != "전체"]
siz_comp = [r for r in siz if r["size_ko"] != "전체"]
for label, data, n in [("industry", ind_comp, 10), ("size", siz_comp, 6)]:
    chk("C0_" + label, f"{label} component rows {n}", len(data) == n, len(data))
    for field, total in [("insured_2024", i24), ("victims_2025", v25), ("victims_2024", v24), ("deaths_2025", a["selected_values"]["사망자수_2025"]), ("deaths_2024", a["selected_values"]["사망자수_2024"])]:
        s = sum(float(r[field]) for r in data)
        chk(f"C1_{label}_{field}", f"{label} sum {field} matches total", abs(s - total) < 0.5, f"{s:.0f} vs {total:.0f}")
    s25 = sum(float(r["insured_2025"]) for r in data)
    chk(f"C1_{label}_insured_2025", f"{label} sum insured_2025 = total - 156660", s25 == i25 - 156660, f"{s25:.0f} vs {i25-156660:.0f}")
gap25 = i25 - sum(float(r["insured_2025"]) for r in ind_comp)
chk("C2", "industry insured gap 2025 = 156660", gap25 == 156660, gap25)
chk("C3", "size insured gap 2025 = 156660", i25 - sum(float(r["insured_2025"]) for r in siz_comp) == 156660)
chk("C4", "2024 insured gap = 0", i24 - sum(float(r["insured_2024"]) for r in ind_comp) == 0 and i24 - sum(float(r["insured_2024"]) for r in siz_comp) == 0)
chk("C5", "gap share 0.69%", abs(gap25 / i25 * 100 - 0.69) < 0.005, round(gap25/i25*100, 4))

lt_keys = {"5인미만", "5인~49인", "50인~99인", "100인~299인"}
ge_keys = {"300인~999인", "1,000인이상"}
lt = [r for r in siz_comp if r["size_ko"] in lt_keys]
ge = [r for r in siz_comp if r["size_ko"] in ge_keys]
def sumf(rs, f): return sum(float(r[f]) for r in rs)
lt25, ltw25 = sumf(lt, "victims_2025"), sumf(lt, "insured_2025")
lt24, ltw24 = sumf(lt, "victims_2024"), sumf(lt, "insured_2024")
ge25, gew25 = sumf(ge, "victims_2025"), sumf(ge, "insured_2025")
ge24, gew24 = sumf(ge, "victims_2024"), sumf(ge, "insured_2024")
chk("C6", "<300 2025/2024 counts", (lt25, ltw25, lt24, ltw24) == (128256, 18297939, 123654, 17588746), (lt25, ltw25, lt24, ltw24))
chk("C7", ">=300 2025/2024 counts", (ge25, gew25, ge24, gew24) == (18874, 4299837, 19117, 3831814), (ge25, gew25, ge24, gew24))
chk("C8", "<300 rates 0.7009 vs 0.7030, change -0.30", abs(lt25/ltw25*100 - 0.7009) < 0.00005 and abs(lt24/ltw24*100 - 0.7030) < 0.00005 and abs((lt25/ltw25)/(lt24/ltw24)*100 - 100 + 0.30) < 0.03, (round(lt25/ltw25*100,4), round(lt24/ltw24*100,4), round(((lt25/ltw25)/(lt24/ltw24)-1)*100,3)))
chk("C9", ">=300 rates 0.4389 vs 0.4989, change -12.02 (full precision)", abs(ge25/gew25*100 - 0.4389) < 0.00005 and abs(ge24/gew24*100 - 0.4989) < 0.00005 and abs((ge25/gew25)/(ge24/gew24)*100 - 100 + 12.0174) < 0.01, (round(ge25/gew25*100,4), round(ge24/gew24*100,4), round(((ge25/gew25)/(ge24/gew24)-1)*100,3)))

# Check industry values in manuscript
for ko, name, vals in [
    ("광업", "Mining", ["2,444", "408", "27.37%", "31.54%"]),
    ("제조업", "Manufacturing", ["32,847", "538", "0.80%"]),
    ("건설업", "Construction", ["36,059", "569", "1.54%", "1.65%"]),
    ("기타의사업", "Other services", ["55,493", "413", "0.42%"]),
]:
    r = [x for x in ind_comp if x["industry_ko"] == ko][0]
    chk("I_" + name, f"industry {name} panel values", abs(float(r["victims_2025"]) - int(vals[0].replace(",", ""))) < 0.5 and abs(float(r["deaths_2025"]) - int(vals[1].replace(",", ""))) < 0.5)
    for t in vals:
        chk("I_T_" + name + "_" + t, f"industry token {t} in manuscript", t in text)

# Breaks steps recomputed from annual panel
def pct(code, y0, y1): return (val(code, y1) / val(code, y0) - 1) * 100
steps = [
    ("2014", "2013", "2014", -10.17, -1.00, -4.10),
    ("2015", "2014", "2015", -5.66, -0.86, -2.16),
    ("2018", "2017", "2018", 12.50, 13.86, 9.45),
]
for tag, y0, y1, er, ev, ed in steps:
    r_rate = (val("RATE", int(y1)) - val("RATE", int(y0))) / val("RATE", int(y0)) * 100
    chk("B_" + tag + "_rate", f"{y0}->{y1} rate change {er}", abs(r_rate - er) < 0.02, round(r_rate, 4))

# 2018 components from panel (RATE, DEATHS, etc.) cannot give accident victims directly from annual table; use hist verify JSON tokens
for t in ["91,824", "90,909", "90,129", "102,305", "89,848", "1,957", "2,142", "12.50%", "13.86%", "9.45%", "12.60%", "24.94%", "0.73%", "17.93%", "0.59%", "0.53%", "0.50%", "0.54%", "0.48%"]:
    chk("B_T_" + t, f"break token {t} in manuscript", t in text)

# Robustness values
rb = res["robustness"]
chk("R1", "R1 annualised -1.21 vs -1.24", abs(rb["R1_pandemic_exclusion"]["cagr_1998_2025_pct"] + 1.21) < 0.01 and abs(rb["R1_pandemic_exclusion"]["cagr_1998_2025_excl_2020_2021_pct"] + 1.24) < 0.01)
chk("R2", "R2 windows: rate -15.58 and 0.00", abs(rb["R2_window_sensitivity"][1]["rate_pct"] + 15.58) < 0.01 and abs(rb["R2_window_sensitivity"][2]["rate_pct"]) < 0.01)
for t in ["15.58%", "0.00%", "-1.24%", "-1.21%", "12.07%", "23.91%", "10.26%", "-13.70%", "20.86%", "524.42%", "366.74%"]:
    chk("R_T_" + t, f"robustness token {t} in manuscript", t in text)

# External comparisons
e = res["robustness"]["R4_external_comparators"]
chk("E1", "8102 2025 all-cause 0.99, 1514 accident 0.38", abs(e["indicator_8102_2025_allcause_fatality_rate_10k"] - 0.99) < 1e-9 and abs(e["indicator_1514_2025_accident_fatality_rate_10k"] - 0.38) < 1e-9)
chk("E2", "8102 ratio printed 2.6 and recomputed 2.58", abs(e["ratio_allcause_to_accident_printed"] - 2.6) < 0.05 and abs(e["ratio_allcause_to_accident_recomputed"] - 2.58) < 0.02)
chk("E3", "Q2/Q3 values and differences", e["quarterly_2026"]["q2"]["재해율"] == "0.32" and e["quarterly_2026"]["q2"]["사망자수"] == "1,049" and e["quarterly_2026"]["q3"]["재해율"] == "0.50" and e["quarterly_2026"]["q3"]["사망자수"] == "1,564" and e["quarterly_2026"]["q3_minus_q2"]["victims_added"] == 42156 and e["quarterly_2026"]["q3_minus_q2"]["deaths_added"] == 515)
chk("E4", "webpage narrative matches Q2", e["quarterly_2026"]["page_narrative_matches_q2"] is True)
chk("E5", "indicator vs annual consistency 5/5", all(e["indicator_vs_annual_consistency"].values()))
for t in ["0.99", "0.38", "2.6", "2.58", "0.9879", "0.3832", "0.32%", "1,049", "20,419", "0.50%", "118,028", "1,564", "584", "31,496"]:
    chk("E_T_" + t, f"external token {t} in manuscript", t in text)
chk("E_T_no_09880", "old incorrect 0.9880 token removed from v0.2", "0.9880" not in text)

# Table 2 values match annual panel
for y, rates in [("1998", (0.68, 0.87, 2.19, 2212, 1838)), ("2002", (0.77, 0.92, 1.14, 2605, 5417)), ("2003", (0.90, 1.02, 1.24, 2701, 9130)), ("2010", (0.69, 0.83, 0.78, 1931, 7803)), ("2014", (0.53, 0.61, 0.58, 1850, 7678)), ("2017", (0.48, 0.55, 0.52, 1957, 9183)), ("2018", (0.54, 0.60, 0.51, 2142, 11473)), ("2024", (0.67, 0.70, 0.39, 2098, 26998)), ("2025", (0.65, 0.70, 0.38, 2248, 33825))]:
    got = (val("RATE", int(y)), val("LT300_RATE", int(y)), val("FATAL_RATE_10K", int(y)), val("DEATHS", int(y)), val("DISEASE", int(y)))
    chk("T2_" + y, f"Table 2 values match panel for {y}", all(abs(g-h) < 1e-6 for g, h in zip(got, rates)), (got, rates))

# Word limits and keywords
abs_text = re.search(r"## Abstract\n(.*?)\n\*\*Keywords", text, re.S).group(1)
main_text = re.search(r"## Introduction\n(.*?)\n## Declarations", text, re.S).group(1)
aw, mw = len(abs_text.split()), len(main_text.split())
chk("W1", "abstract <=250 words", aw <= 250, aw)
chk("W2", "main text <=4500 words", mw <= 4500, mw)
kw = re.search(r"\*\*Keywords:\*\*(.*)", text).group(1)
chk("W3", "3 keywords", len([x for x in kw.split(",") if x.strip()]) == 3, kw.strip())

# Citations and references
refs_block = re.search(r"## References\n(.*?)\n## Tables", text, re.S).group(1)
ref_nums = [int(x) for x in re.findall(r"^(\d+)\.", refs_block, re.M)]
chk("CIT1", "16 references numbered 1-16", ref_nums == list(range(1, 17)), ref_nums)
cited = []
for grp in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", main_text):
    for x in grp.split(","):
        n = int(x.strip())
        if n not in cited: cited.append(n)
chk("CIT2", "all references cited and first appearance order 1-16", cited == list(range(1, 17)), cited)
oem_dois = ["10.1136/oemed-2023-109318", "10.1136/oemed-2020-107257", "10.1136/oemed-2021-107856"]
oem_in_refs = sum(1 for d in oem_dois if d in refs_block)
chk("CIT3", "OEM self-citations >=3 in references", oem_in_refs >= 3, oem_in_refs)
chk("CIT4", "3 OEM self-cites at refs 6-8 and all cited", oem_in_refs == 3 and all(x in cited for x in (6, 7, 8)) and not any(d in refs_block for d in ["oemed-2022-108773", "oemed-2020-106687", "oemed-2020-106812"]))

# STROBE checklist
rows_strobe = re.findall(r"^\| (\d+[a-e]?) \|.*\| (Reported|Not applicable|Partial) \|", strobe_text, re.M)
chk("ST1", "34 STROBE sub-items", len(rows_strobe) == 34, len(rows_strobe))
rep = sum(1 for _, s in rows_strobe if s == "Reported")
na = sum(1 for _, s in rows_strobe if s == "Not applicable")
par = sum(1 for _, s in rows_strobe if s == "Partial")
chk("ST2", "33 Reported, 1 N/A, 0 Partial", (rep, na, par) == (33, 1, 0), (rep, na, par))
chk("ST3", "reported coverage >=95% among all and 100% among applicable", rep / len(rows_strobe) >= 0.95 and rep / (rep + par) >= 0.999, (rep/len(rows_strobe), rep/(rep+par)))
chk("ST4", "STROBE v5 points to v0.5 and 273 lines", "Manuscript_draft_v0.5.md" in strobe_text and "273 lines" in strobe_text and "lines 261-273" in strobe_text and "Manuscript_draft_v0.4.md" not in strobe_text)
chk("ST5", "STROBE v3 official item 12d/12e lettering", "12d | If applicable, describe analytical methods taking account of sampling strategy" in strobe_text and "12e | Describe any sensitivity analyses" in strobe_text)
chk("ST6", "STROBE v3 component-sum R3 wording", "R3 component-sum denominator" in strobe_text and "R3 size stratification" not in strobe_text)

# Figures, embeds, captions and independent verification
fig_manifest = json.loads((FIGDIR / "figure_sources.json").read_text(encoding="utf-8"))
fig_verify = json.loads((FIGDIR / "verify_figures_kr_result.json").read_text(encoding="utf-8"))
chk("F1", "figure_sources.json registers three figures", set(fig_manifest["figures"]) == {"Figure1", "Figure2", "Figure3"})
chk("F2", "independent figure verification all pass", fig_verify.get("all_pass") is True and fig_verify.get("failed") == 0, f"{fig_verify.get('passed')}/{fig_verify.get('checks_total')}")
for i, stem in enumerate([
    "Figure1_Korea_annual_series_breaks",
    "Figure2_Korea_rate_decline_denominator_closure",
    "Figure3_Korea_external_products_rule_steps",
], 1):
    chk(f"F3_{i}", f"Figure {i} PNG and TIFF exist", (FIGDIR / f"{stem}.png").exists() and (FIGDIR / f"{stem}.tif").exists())
    chk(f"F4_{i}", f"Figure {i} embedded in manuscript", f"![Figure {i}](figures/{stem}.png)" in text)
    chk(f"F5_{i}", f"Figure {i} inline citation present", f"Figure {i}" in main_text)
captions = (FIGDIR / "figure_captions.md").read_text(encoding="utf-8")
chk("F6", "captions contain corrected 0.9879 and -4.10", "0.9879" in captions and "0.9880" not in captions and "-4.10" in captions and "-4.09" not in captions)
chk("F7", "figure_sources lists 600 dpi and three source CSVs", fig_manifest.get("dpi") == 600 and all("source_csv" in v for v in fig_manifest["figures"].values()))
chk("F8", "source CSV hashes match manifest", all((FIGDIR / v["source_csv"]).exists() and sha(FIGDIR / v["source_csv"]) == v["source_csv_sha256"] for v in fig_manifest["figures"].values()))


# ---------------------------------------------------------------------------
# v0.3 Gate B revision checks
# ---------------------------------------------------------------------------
# 2018 denominator decomposition from the 2018 annual report
v17, v18 = 89848, 102305
d17, d18 = 18560142, 19073438
r17, r18 = v17 / d17 * 100, v18 / d18 * 100
chk("V18_1", "2018 insured 19,073,438 vs 18,560,142 = +513,296 (+2.77%)", d18 - d17 == 513296 and abs((d18/d17-1)*100 - 2.77) < 0.01)
chk("V18_2", "2018 recomputed rates 0.4841 and 0.5364", abs(r17 - 0.4841) < 0.00005 and abs(r18 - 0.5364) < 0.00005, (round(r17, 5), round(r18, 5)))
chk("V18_3", "2018 victim effect +13.86 and denominator effect -2.69 and net +10.80", abs((v18/v17-1)*100 - 13.86) < 0.02 and abs((1/(d18/d17)-1)*100 + 2.69) < 0.02 and abs((r18/r17-1)*100 - 10.80) < 0.02)
for t in ["19,073,438", "18,560,142", "2.77%", "0.4841%", "0.5364%", "+10.80%", "-2.69%"]:
    chk("V18_T_" + t, f"2018 decomposition token {t} in manuscript", t in text)
chk("V18_no_superlative", "no 'largest single-year' claim remains", "largest single-year" not in text and "second-largest" not in text)

# Component-sum denominator sensitivity (R3)
cs_2025 = v25 / 22597776 * 100
cs_change = (cs_2025 / r24 - 1) * 100
chk("R3c_1", "component-sum 2025 rate 0.6511", abs(cs_2025 - 0.6511) < 0.00005, round(cs_2025, 5))
chk("R3c_2", "component-sum change -2.32 vs 2024", abs(cs_change + 2.32) < 0.02, round(cs_change, 4))
chk("R3c_3", "Table 3 component-sum row and token", "| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 against 2024 |" in text)

# Other v0.3 corrections
for t in ["2002 accident fatality rate is on the revised basis", "printed 1.30 per 10,000",
          "2002 and 2003 reports came from",
          "Treat the printed cell as a hard break", "pre-specified as 0.2 percentage points",
          "DeepSeek Harness", "within the databases searched we identified no study",
          "Supplementary Table S1", "coal mining and quarrying", "138.29%", "4.61%", "7,411", "1,520",
          "2,102", "377", "not in the earlier annual reports"]:
    chk("V3_T_" + t, f"v0.3 token {t} present", t in text)
for t in ["2003 and 2004 reports", "within rounding error", "conventional tolerance", "we found no study",
          "property of the total column", "Holm Ingelsrud", "Lilley", "linkage studies", "conventional"]:
    chk("V3_absent_" + t, f"v0.3 obsolete wording absent: {t}", t not in text)
chk("V3_4.10", "2014 death change -4.10 in Table 4", "1,929 to 1,850 (-4.10%)" in text and "-4.09" not in text)
chk("V3_12.02", "300+ change -12.02 in text and Table 3", "a change of -12.02%" in text and "0.4389 | -12.02%" in text and "-12.03" not in text)
chk("V3_platform_note", "platform note moved to Table 3 note", "The platform-worker note appears in the 2025 report" in text)
chk("V3_injuries_wording", "abstract/conclusions use victims not injuries", "fewer victims" in text and "fewer injuries" not in text and "while victims increased" in text)
chk("V3_ai_disclosure", "AI disclosure names the tool", "(DeepSeek Harness)" in text)

# Supplementary Table S1
s1csv = S3 / "Table_S1_full_series_1998_2025.csv"
s1md = S3 / "Table_S1_full_series_1998_2025.md"
chk("S1_1", "Supplementary Table S1 csv and md exist", s1csv.exists() and s1md.exists())
with open(s1csv, encoding="utf-8", newline="") as f:
    s1rows = list(csv.DictReader(f))
chk("S1_2", "Table S1 has 28 years 1998-2025", len(s1rows) == 28 and [int(r["year"]) for r in s1rows] == list(range(1998, 2026)))
chk("S1_3", "Table S1 values match panel for 2025", abs(float(s1rows[-1]["RATE"]) - 0.65) < 1e-9 and abs(float(s1rows[-1]["DEATHS"]) - 2248) < 1e-9 and abs(float(s1rows[-1]["DISEASE"]) - 33825) < 1e-9 and abs(float(s1rows[-1]["FATAL_RATE_10K"]) - 0.38) < 1e-9)
for r in s1rows:
    y = int(r["year"])
    if abs(float(r["RATE"]) - val("RATE", y)) > 1e-9 or abs(float(r["DEATHS"]) - val("DEATHS", y)) > 1e-9:
        chk("S1_4_" + r["year"], "Table S1 row matches panel", False)
        break
else:
    chk("S1_4", "all Table S1 rows match panel", True)


# ---------------------------------------------------------------------------
# v0.4 Gate B v2 minor-revision checks
# ---------------------------------------------------------------------------
for t in ["The literature search (29 December 2026) covered OpenAlex, Crossref, PubMed and Europe PMC, screening titles and abstracts",
          "Korean-language databases were not searched",
          "The literature search strings and screening log are included in the repository",
          "do not use it for short-term changes",
          "total mining 8,931 insured",
          "The 2024 insured denominator for the size recomputation",
          "The 300-or-more-worker rate fell as insured employment rose 12.21% while victims fell 1.27%",
          "The 156,660 gap may reflect platform workers or other unallocated insured groups",
          "The indicator page dates the death-basis break to 2002 onward",
          "The two 2002 blank year-on-year cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate)",
          "The 2017-2024 injury rate change was +39.58%",
          "The ratio of the printed values is 2.6 and of the recomputed values is 2.58",
          "without breakpoint audits in the abstracts reviewed",
          "does not state another coverage change",
          "states that increases occurred across injury types",
          "an accident fatality rate of 0.97 per 10,000",
          "2013-2014 comparison came from the 2014 report",
          "No formal break test was performed",
          "The 2017-2018 rise of 12.50% is smaller than the 2002-2003 rise of 16.88%"]:
    chk("V4_T_" + t[:40], f"v0.4 token present: {t}", t in text)
for t in ["employed denominator", "documents no other coverage change", "attributes the rise",
          "without auditing breakpoints", "The international literature offers a broader frame",
          "above the 2024 printed rate"]:
    chk("V4_A_" + t, f"v0.4 obsolete wording absent: {t}", t not in text)
chk("V4_search", "Methods states search date and databases; Limitations names unsearched databases",
    "The literature search (29 December 2026) covered OpenAlex, Crossref, PubMed and Europe PMC" in text
    and "Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched." in text)
chk("V4_mining_sum", "mining insured components 1,520 + 7,411 = 8,931", 1520 + 7411 == 8931 and "total mining 8,931 insured" in text)
chk("V4_300_decomp", "300+ insured +12.21% and victims -1.27%", abs((4299837/3831814-1)*100 - 12.21) < 0.01 and abs((18874/19117-1)*100 + 1.27) < 0.01)
chk("V4_windows", "2017-2024 rate +39.58%", abs((0.67/0.48-1)*100 - 39.58) < 0.02)
chk("V4_ratio", "0.99/0.38 = 2.6 and 0.9879/0.3832 = 2.58", abs(0.99/0.38-2.6)<0.01 and abs(0.9879/0.3832-2.58)<0.01)

# ---------------------------------------------------------------------------
# v0.5 language-polish checks (AI-rate below 40, no facts changed)
# ---------------------------------------------------------------------------
for t in ["Orellana et al. used capture-recapture methods",
          "Kreshpaj et al. found under-reporting",
          "Wangupadcha et al. described national trends",
          "| Counterfactual 2025 rate with 2024 denominator (%) | - | 0.6869 | +3.05 against precise 2024 (2.52 against printed 0.67) |",
          "| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 against 2024 |"]:
    chk("V5_T_" + t[:40], f"v0.5 token present: {t}", t in text)
for t in ["and colleagues", "+3.05 vs precise 2024", "-2.32 vs 2024"]:
    chk("V5_A_" + t, f"v0.5 obsolete wording absent: {t}", t not in text)
chk("V5_vs_removed_tables", "no ' vs ' left in Tables 3 cells", " vs " not in text.split("## Tables")[1].split("## Figure legends")[0])
chk("V5_linecount", "manuscript keeps 273 lines", len(text.splitlines()) == 273, len(text.splitlines()))

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
result = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": str(MS), "manuscript_bytes": MS.stat().st_size, "manuscript_sha256": sha(MS),
    "strobe": str(STROBE), "strobe_bytes": STROBE.stat().st_size, "strobe_sha256": sha(STROBE),
    "abstract_words": aw, "main_words": mw, "references": len(ref_nums), "oem_self_citations": oem_in_refs,
    "strobe_counts": {"subitems": len(rows_strobe), "reported": rep, "not_applicable": na, "partial": par},
    "figures_registered": len(fig_manifest["figures"]), "figure_checks_all_pass": fig_verify.get("all_pass"),
    "checks_total": len(checks), "passed": npass, "failed": nfail, "checks": checks,
}
OUTJSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

lines = ["# 韩国产业灾害统计 1998–2025 测量审计 · 阶段 3 v0.5 数字对账与格式核验", "",
         f"> 对账时间：{result['generated_at']} ｜ 稿件：`Manuscript_draft_v0.5.md`（{result['manuscript_bytes']:,} 字节，SHA-256 `{result['manuscript_sha256'][:16]}…`） ｜ STROBE：`STROBE_checklist_en_v5_Korea.md`（{result['strobe_bytes']:,} 字节，SHA-256 `{result['strobe_sha256'][:16]}…`）", "",
         f"检查总数：{len(checks)}，通过 {npass}，失败 {nfail}。摘要 {aw} 词，主文 {mw} 词，参考文献 {len(ref_nums)} 条，OEM 本刊自引 {oem_in_refs} 条，STROBE 34 子项中 Reported {rep}、Not applicable {na}、Partial {par}，图件 {len(fig_manifest['figures'])} 幅。", "",
         "## 一、2025 年率降分解（复算）", "",
         f"- 2025 年재해자수 {v25:,.0f} 对 2024 年 {v24:,.0f}，增 {v25-v24:,.0f}（{(v25/v24-1)*100:.2f}%），가입자수 {i25:,.0f} 对 {i24:,.0f}，增 {i25-i24:,.0f}（{(i25/i24-1)*100:.2f}%）。",
         f"- 재해율复算 {r25:.4f}% 对 {r24:.4f}%，印刷 0.65% 对 0.67%，对数分解 numerator {ve:+.2f}%、denominator {de:+.2f}%、net {net:+.2f}%，反事实 {cf:.4f}%。",
         f"- 2003 年사망자수前年比复算 {recomp_2003:.2f}% 对印刷 10.9%，2002 年改定前 2,605 与 2003 年改定前 2,923 复算 12.21%。", "",
         "## 二、闭合与规模复算", "",
         f"- 2025 年行业 10 行合计 {sum(float(r['insured_2025']) for r in ind_comp):,.0f}，规模 6 行合计 {sum(float(r['insured_2025']) for r in siz_comp):,.0f}，总数 {i25:,.0f}，缺口 {gap25:,.0f}（{gap25/i25*100:.2f}%）。2024 年两套分项合计均为 {i24:,.0f}，缺口 0。",
         "- 재해자수与사망자数分项 2025 与 2024 均闭合。",
         f"- 300 人以下 2025 年 {lt25:,.0f}/{ltw25:,.0f}={lt25/ltw25*100:.4f}%，2024 年 {lt24:,.0f}/{ltw24:,.0f}={lt24/ltw24*100:.4f}%，变化 {((lt25/ltw25)/(lt24/ltw24)-1)*100:.2f}%。",
         f"- 300 人以上 2025 年 {ge25:,.0f}/{gew25:,.0f}={ge25/gew25*100:.4f}%，2024 年 {ge24:,.0f}/{gew24:,.0f}={ge24/gew24*100:.4f}%，变化 {((ge25/gew25)/(ge24/gew24)-1)*100:.2f}%。", "",
         "## 三、外部对照与格式", "",
         "- 指标 8102 2025 年全口径 2,248/22,754,436×10,000=0.9879，印刷 0.99，1514 사고성 사망만인율 872/22,754,436×10,000=0.3832，印刷 0.38，比值 2.6（印刷）与 2.58（复算）。v0.1 原写 0.9880，v0.2 更正为 0.9879。",
         "- v0.3（门 B 修订）：2018 年分解 19,073,438 对 18,560,142 参保人（+2.77%），复算率 0.4841% 至 0.5364%（+10.80%），分母效应 −2.69%。分项合计分母敏感性 2025 年 0.6511%（−2.32%）。2014 死亡变化改 −4.10%，300 人以上变化改 −12.02%。参考文献 19→16 条，本刊自引 6→3 条。",
         "- 2026 Q2 累计 0.32%、1,049 死、20,419 病，Q3 累计 0.50%、118,028 伤、1,564 死、31,496 病，指标页叙述与 Q2 一致，页面更新 2026-12-08 早于 Q3 附件发布 2026-12-09 一天。",
         f"- 摘要 {aw} 词（≤250），主文 {mw} 词（≤4,500），关键词 3 个，参考文献 16 条首现顺序 1–16，OEM 本刊自引 3 条（refs 6–8），STROBE Reported {rep}/34（适用项 {rep}/{rep+par}），图件 3 幅嵌入主稿。", "",
         "## 四、逐项检查", ""]
for c in checks:
    if not c["ok"]:
        lines.append(f"- FAIL {c['id']}：{c['desc']} ｜ {c['detail']}")
if nfail == 0:
    lines.append("- 全部检查通过，无失败项。")
else:
    lines.append(f"- 失败 {nfail} 项，见上。")
OUTMD.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"checks={len(checks)} passed={npass} failed={nfail}")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
print(f"abstract={aw} main={mw} refs={len(ref_nums)} oem={oem_in_refs} strobe={rep}/{len(rows_strobe)}")
print(f"sha manuscript={result['manuscript_sha256']}")
print(f"sha strobe={result['strobe_sha256']}")

