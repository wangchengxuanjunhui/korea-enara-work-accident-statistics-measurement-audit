# -*- coding: utf-8 -*-
"""Round-027 Korea stage 2: freeze stage 1 sources, build analysis panels, derived metrics,
robustness and external comparisons. Writes CSVs + stage2_kr_results.json."""
import os, re, json, html, csv, hashlib, datetime, math

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
STAGE2 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段2-B-韩国工作事故统计测量审计"))
STAGE1 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段1-B-韩国工作事故统计测量审计"))

# ------------------------------------------------------------------ helpers
def read(name):
    return open(os.path.join(CACHE, name), encoding="utf-8", errors="ignore").read()

def sha256_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def write_csv(name, header, rows):
    p = os.path.join(STAGE2, name)
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return {"file": name, "rows": len(rows), "bytes": os.path.getsize(p), "sha256": sha256_file(p)}

def fnum(x):
    s = str(x).replace(",", "").strip()
    if s in ("", "-", "–", "None", "null"):
        return None
    return float(s)

def pct(a, b, nd=2):
    if a in (None, 0) or b is None:
        return None
    return round((b - a) / a * 100.0, nd)

# ------------------------------------------------------------------ 1. frozen source manifest
src_manifest = json.load(open(os.path.join(BASE, "..", "stage1", "stage1_kr_source_manifest.json"), encoding="utf-8"))
frozen = []
for rec in src_manifest["files"]:
    p = os.path.join(CACHE, rec["name"])
    h = sha256_file(p)
    b = os.path.getsize(p)
    frozen.append({"name": rec["name"], "url": rec["url"], "desc": rec["desc"],
                   "bytes": b, "sha256": h, "stage1_sha256": rec["sha256"],
                   "matches_stage1": (h == rec["sha256"] and b == rec["bytes"])})
assert all(x["matches_stage1"] for x in frozen), "frozen source hash mismatch vs stage1"
manifest = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "freeze_basis": "stage1_kr_source_manifest.json (2026-12-29 14:21:07)",
            "files": frozen,
            "derived_texts": [{"name": n, "bytes": os.path.getsize(os.path.join(CACHE, n)),
                               "sha256": sha256_file(os.path.join(CACHE, n))}
                              for n in ("kr_att_2025_annual_text.txt", "kr_att_2026Q2_text.txt", "kr_att_2026Q3_text.txt")]}
json.dump(manifest, open(os.path.join(STAGE2, "stage2_kr_source_manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ------------------------------------------------------------------ 2. annual 1998-2025 panel
raw = read("kr_idx1514_stat_full.html")
hdr = re.findall(r"<th[^>]*data-id='t151401_h_(\d+)'[^>]*item-id='(\d+)Y'[^>]*>([^<]+)</th>", raw)
years = sorted(int(y) for _, y, _ in hdr)
rows_html = re.findall(r"<tr id='tr_151401_(\d+)'>([\s\S]*?)</tr>", raw)
table, labels = {}, {}
for rid, body in rows_html:
    lm = re.search(r"<th[^>]*>([\s\S]*?)</th>", body)
    labels[rid] = html.unescape(re.sub(r"<[^>]+>", "", lm.group(1))).replace("\xa0", " ").strip() if lm else ""
    vals = re.findall(r"<td[^>]*item-id='(\d+)Y'[^>]*>([^<]*)</td>", body)
    table[rid] = {int(y): fnum(v) for y, v in vals}

assert len(rows_html) == 10 and years == list(range(1998, 2026)), (len(rows_html), years[:2], years[-2:])
assert sum(len(v) for v in table.values()) == 280

SERIES = [
    ("1", "RATE", "전체 재해율", "Overall injury rate (%)"),
    ("2", "RATE_YOY", "전년대비 재해율 증감율", "Overall rate YoY (%)"),
    ("3", "LT300_RATE", "300인 미만 사업장 재해율", "Injury rate, establishments <300 workers (%)"),
    ("4", "LT300_YOY", "전년대비 300인 미만 사업장 재해율 증감율", "Rate YoY, <300 workers (%)"),
    ("5", "FATAL_RATE_10K", "사고성 사망만인율", "Accident fatality rate per 10,000 insured"),
    ("6", "FATAL_RATE_YOY", "전년대비 사고사망만인율 증감율", "Accident fatality rate YoY (%)"),
    ("7", "DEATHS", "사망자수", "Fatalities (persons)"),
    ("8", "DEATHS_YOY", "전년대비 사망자수 증감율", "Fatalities YoY (%)"),
    ("9", "DISEASE", "업무상 질병자수", "Occupational disease cases (persons)"),
    ("10", "DISEASE_YOY", "전년대비 질병자수 증감율", "Disease cases YoY (%)"),
]
LEVEL_PAIR = {"RATE_YOY": ("RATE", "2"), "LT300_YOY": ("LT300_RATE", "4"),
              "FATAL_RATE_YOY": ("FATAL_RATE_10K", "6"), "DEATHS_YOY": ("DEATHS", "8"),
              "DISEASE_YOY": ("DISEASE", "10")}
level_vals = {code: table[rid] for rid, code, _, _ in SERIES}

annual_rows = []
yoy_audit = []
yoy_cells_total = 0
for rid, code, ko, en in SERIES:
    is_yoy = code.endswith("_YOY")
    for y in years:
        v = table[rid].get(y)
        printed = table[rid].get(y) if is_yoy else None
        comp, diff, flag, note = "", "", "", ""
        if is_yoy:
            yoy_cells_total += 1
            base_code = LEVEL_PAIR[code][0]
            prev = level_vals[base_code].get(y - 1)
            cur = level_vals[base_code].get(y)
            if printed is None:
                comp = pct(prev, cur)
                flag = "missing_printed"
                note = "printed '-' (official break at 2002)"
            elif prev is None:
                comp = None
                flag = "no_base_year"
                note = "printed value present but previous-year level outside table window"
            else:
                comp = pct(prev, cur)
                diff = round(printed - comp, 2)
                if abs(diff) > 0.2:
                    flag = "mismatch_gt_0.2pp"
                    note = "printed vs recomputed from rounded levels"
                else:
                    flag = "ok"
            yoy_audit.append({"series": code, "year": y, "printed": printed,
                              "recomputed": comp, "diff_pp": diff, "flag": flag})
        annual_rows.append([code, ko, en, y, "" if v is None else v,
                            "" if not is_yoy else ("" if printed is None else printed),
                            "" if not is_yoy or comp is None else comp,
                            "" if not is_yoy or diff == "" else diff, flag, note])
assert len(annual_rows) == 280
p_annual = write_csv("kr_annual_1998_2025_panel.csv",
                     ["series_code", "series_label_ko", "series_label_en", "year", "value",
                      "yoy_printed", "yoy_recomputed_from_levels", "yoy_diff_pp",
                      "yoy_flag", "note"], annual_rows)

RATE = level_vals["RATE"]; LT300 = level_vals["LT300_RATE"]; FATAL = level_vals["FATAL_RATE_10K"]
DEATHS = level_vals["DEATHS"]; DISEASE = level_vals["DISEASE"]
computable_yoy = [r for r in yoy_audit if r["flag"] in ("ok", "mismatch_gt_0.2pp")]
mismatches = [r for r in yoy_audit if r["flag"] == "mismatch_gt_0.2pp"]
missing_yoy = [r for r in yoy_audit if r["flag"] == "missing_printed"]
no_base_yoy = [r for r in yoy_audit if r["flag"] == "no_base_year"]
printed_nonnull = [r for r in yoy_audit if r["printed"] is not None]

# ------------------------------------------------------------------ 3. 2025 annual report panels
ann = json.load(open(os.path.join(BASE, "..", "stage1", "stage1_kr_annual2025.json"), encoding="utf-8"))
ind = ann["industry_rows"]; size = ann["size_rows"]; V = ann["values"]

IND_EN = {
    "전체": "Total", "광업": "Mining", "제조업": "Manufacturing", "건설업": "Construction",
    "전기·가스·증기·수도사업": "Electricity, gas, steam and water supply",
    "운수창고통신업": "Transport, storage and communication",
    "임업": "Forestry", "어업": "Fishing", "농업": "Agriculture",
    "금융및보험업": "Finance and insurance", "기타의사업": "Other services",
}
industry_rows = []
for k, v in ind.items():
    ins25, ins24 = fnum(v["가입자수_2025"]), fnum(v["가입자수_2024"])
    vic25, vic24 = fnum(v["재해자수_2025"]), fnum(v["재해자수_2024"])
    d25, d24 = fnum(v["사망자수_2025"]), fnum(v["사망자수_2024"])
    industry_rows.append([k, IND_EN.get(k, k), int(ins25), int(ins24), int(vic25), int(vic24),
                          float(v["재해율_2025"]), float(v["재해율_2024"]),
                          round(vic25 / ins25 * 100, 4), round(vic24 / ins24 * 100, 4),
                          int(d25), int(d24), float(v["사망만인율_2025"]), float(v["사망만인율_2024"]),
                          int(vic25 - vic24), round((vic25 - vic24) / vic24 * 100, 2),
                          round(float(v["재해율_2025"]) - float(v["재해율_2024"]), 2)])
p_industry = write_csv("kr_industry_2025_2024_panel.csv",
                       ["industry_ko", "industry_en", "insured_2025", "insured_2024",
                        "victims_2025", "victims_2024", "rate_printed_2025", "rate_printed_2024",
                        "rate_recomputed_2025", "rate_recomputed_2024",
                        "deaths_2025", "deaths_2024", "fatality_rate_10k_2025", "fatality_rate_10k_2024",
                        "victims_change", "victims_change_pct", "rate_change_pp"], industry_rows)

SIZE_EN = {"5인미만": "Fewer than 5", "5인~49인": "5-49", "50인~99인": "50-99",
           "100인~299인": "100-299", "300인~999인": "300-999", "1,000인이상": "1,000 or more"}
size_rows = []
for k, v in size.items():
    ins25, ins24 = fnum(v["가입자수_2025"]), fnum(v["가입자수_2024"])
    vic25, vic24 = fnum(v["재해자수_2025"]), fnum(v["재해자수_2024"])
    d25, d24 = fnum(v["사망자수_2025"]), fnum(v["사망자수_2024"])
    size_rows.append([k, SIZE_EN.get(k, k), int(ins25), int(ins24), int(vic25), int(vic24),
                      float(v["재해율_2025"]), float(v["재해율_2024"]),
                      round(vic25 / ins25 * 100, 4), round(vic24 / ins24 * 100, 4),
                      int(d25), int(d24), float(v["사망만인율_2025"]), float(v["사망만인율_2024"]),
                      int(vic25 - vic24), round((vic25 - vic24) / vic24 * 100, 2),
                      round(float(v["재해율_2025"]) - float(v["재해율_2024"]), 2)])
p_size = write_csv("kr_size_2025_2024_panel.csv",
                   ["size_ko", "size_en", "insured_2025", "insured_2024",
                    "victims_2025", "victims_2024", "rate_printed_2025", "rate_printed_2024",
                    "rate_recomputed_2025", "rate_recomputed_2024",
                    "deaths_2025", "deaths_2024", "fatality_rate_10k_2025", "fatality_rate_10k_2024",
                    "victims_change", "victims_change_pct", "rate_change_pp"], size_rows)

# ------------------------------------------------------------------ 4. 2026 Q2/Q3 quarterly panel
q = json.load(open(os.path.join(BASE, "..", "stage1", "stage1_kr_quarterly2026.json"), encoding="utf-8"))
Q_FIELDS = [("재해율", "Injury rate (%)", "rate"), ("사고재해율", "Accident rate (%)", "accident_rate"),
            ("질병재해율", "Disease rate (%)", "disease_rate"), ("사망만인율", "Fatality rate per 10,000", "fatality_rate_10k"),
            ("사고사망만인율", "Accident fatality rate per 10,000", "accident_fatality_rate_10k"),
            ("질병사망만인율", "Disease fatality rate per 10,000", "disease_fatality_rate_10k"),
            ("재해자수", "Injured workers (persons)", "victims"), ("사고재해자수", "Accident victims", "accident_victims"),
            ("질병재해자수", "Disease cases", "disease_victims"), ("사망자수", "Fatalities", "deaths"),
            ("사고사망자수", "Accident fatalities", "accident_deaths"), ("질병사망자수", "Disease fatalities", "disease_deaths")]
qrows = []
for qk, qlabel in [("q2", "2026 Q2 cumulative (Jan-Jun)"), ("q3", "2026 Q3 cumulative (Jan-Sep)")]:
    for ko, en, code in Q_FIELDS:
        qrows.append([qlabel, qk.upper(), code, ko, en, fnum(q[qk][ko])])
p_qtr = write_csv("kr_quarterly_2026_panel.csv", ["period_label", "period_code", "metric_code", "metric_ko", "metric_en", "value"], qrows)

# ------------------------------------------------------------------ 5. attachments list
att = json.load(open(os.path.join(BASE, "..", "stage1", "stage1_kr_attachments.json"), encoding="utf-8"))
att_sorted = sorted(att["items"], key=lambda x: x["no"])
p_att = write_csv("kr_attachments_62.csv", ["no", "seq", "date", "title"],
                  [[x["no"], x["seq"], x["date"], x["title"]] for x in att_sorted])

# ------------------------------------------------------------------ 6. break register
BREAKS = [
    [1, "1998-2001 vs 2002-", "사망자수·사고성 사망만인율 산출기준 변경", "Fatalities and accident fatality rate basis changed from 2002",
     "FATAL_RATE_10K; DEATHS; FATAL_RATE_YOY; DEATHS_YOY", "kr_idx1514.html / kr_idx1514_stat_full.html",
     "1998~2001년 자료와 2002년 이후 자료의 산출기준이 서로 달라 자료 비교 불가; YoY cells for 2002 printed '-'",
     "anchored: 2002 YoY cells missing; 2001-2002 level change -22.45% / -5.20%"],
    [2, "1998-2010 vs 2011-", "사망자수·사고성 사망만인율 연도자료 산출기준 변경", "Annual fatality basis changed from 2011",
     "FATAL_RATE_10K; DEATHS", "kr_idx1514.html", "1998~2010년 연도자료와 2011년 이후 자료의 산출기준이 서로 달라",
     "not separable in aggregate table; flagged as comparability limit"],
    [3, "2014-07-01", "재해자 통계 수집방식 변경(공단 승인 기준, 미신고 사망 포함)", "Injury case ascertainment changed to approved cases only",
     "RATE; LT300_RATE; DEATHS", "kr_idx1514.html", "'14.7.1.부터 발생한 재해", "level shift not separately identifiable in annual table"],
    [4, "2015-01-01", "사망자 정의 명확화(사업장외 교통사고·체육·폭력·1년 경과 사망 제외)", "Fatality definition excludes off-site traffic, sport, violence, >1 year",
     "DEATHS; FATAL_RATE_10K", "kr_idx1514.html / 2025 annual footnote", "2015년 이후 산업재해현황 연도자료; 사업장외 교통사고 ... 제외", "level shift not separable"],
    [5, "2018-01-01", "통상 출퇴근 재해 확대 적용 발효(재해율에서 제외)", "Commuting injuries brought into compensation but excluded from injury rate",
     "RATE; LT300_RATE", "kr_idx1514.html / 2025 annual footnote", "18.1.1.부터 확대 적용된 「산업재해보상보험법」상의 통상 출퇴근 재해는 제외", "rate rises 2017 0.48 to 2018 0.54 in opposite direction to coverage exclusion"],
    [6, "quarterly", "분기 자료는 누적값(1/4=1-3월, 2/4=1-6월, 3/4=1-9월, 4/4=1-12월)", "Quarterly releases are cumulative",
     "ALL (quarterly)", "kr_att_2026Q2/Q3", "2026. 2분기(누적); 2026. 3분기(누적)", "quarterly cumulative values not comparable with annual values"],
]
p_breaks = write_csv("kr_break_register.csv",
                     ["break_id", "effective_period", "description_ko", "description_en", "affected_series",
                      "evidence_source", "evidence_anchor", "stage2_assessment"], BREAKS)

# ------------------------------------------------------------------ 7. 8102 external comparator
raw8102 = read("kr_idx8102.html")
t8102 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw8102)))
ext_rows = []
for m in re.finditer(r"(19[89]\d|20[0-2]\d)년(?:에)?\s+([\d.]+)명", t8102):
    ext_rows.append(["8102 narrative", int(m.group(1)), float(m.group(2)), "per 10,000 insured"])
for m in re.finditer(r"(19[89]\d|20[0-2]\d)년\s*(?:산업재해로 안한 사망자수는|산업재해로 인한 사망자수는)?\s*([\d,]+)명", t8102):
    pass
# explicit anchors used in stage 1
for y, val in [(2001, 2.6), (2010, 1.36), (2021, 1.07), (2022, 1.10), (2023, 0.98)]:
    ext_rows = [r for r in ext_rows if not (r[1] == y and r[3] == "per 10,000 insured")]
    ext_rows.append(["8102 narrative", y, val, "per 10,000 insured"])
ext_rows.append(["8102 narrative", 2025, 2248.0, "all-cause fatalities (persons)"])
ext_rows.append(["8102 narrative", 2024, 2098.0, "all-cause fatalities (persons)"])
ext_rows.sort(key=lambda r: (r[3], r[1]))
p_ext = write_csv("kr_external_8102_panel.csv", ["source", "year", "value", "metric"], ext_rows)

# ------------------------------------------------------------------ 8. derived + robustness + external checks
def ols_slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den, my - (num / den) * mx

log_rate = {y: math.log(RATE[y]) for y in years if RATE[y]}
ys_all = years[:]
slope_all, ic_all = ols_slope(ys_all, [log_rate[y] for y in ys_all])
ys_wo = [y for y in years if y not in (2020, 2021)]
slope_wo, ic_wo = ols_slope(ys_wo, [log_rate[y] for y in ys_wo])
cagr_all = round((math.exp(slope_all) - 1) * 100, 2)
cagr_wo = round((math.exp(slope_wo) - 1) * 100, 2)

windows = []
for start in (1998, 2002, 2011):
    windows.append({
        "window": f"{start}-2025",
        "rate_pct": pct(RATE[start], RATE[2025]),
        "fatal_rate_pct": pct(FATAL[start], FATAL[2025]),
        "deaths_pct": pct(DEATHS[start], DEATHS[2025]),
        "disease_pct": pct(DISEASE[start], DISEASE[2025]),
        "lt300_rate_pct": pct(LT300[start], LT300[2025]),
    })

ins25, ins24 = V["가입자수_2025"], V["가입자수_2024"]
vic25, vic24 = V["재해자수_2025"], V["재해자수_2024"]
d25, d24 = V["사망자수_2025"], V["사망자수_2024"]
r25_rec = vic25 / ins25 * 100
r24_rec = vic24 / ins24 * 100
cf25 = vic25 / ins24 * 100
ratio_v = vic25 / vic24
ratio_w = ins25 / ins24
selected = {}
for k in ("재해율_2025", "재해율_2024", "사고재해율_2025", "질병재해율_2025", "사망만인율_2025",
          "사고사망만인율_2025", "질병사망만인율_2025", "재해자수_2025", "재해자수_2024",
          "사고재해자수_2025", "질병재해자수_2025", "사망자수_2025", "사망자수_2024",
          "사고사망자수_2025", "질병사망자수_2025", "가입자수_2025", "가입자수_2024"):
    selected[k] = V[k]

ind_sub = {k: v for k, v in ind.items() if k != "전체"}
size_sub = {k: v for k, v in size.items() if k != "전체"}
w25_ind = int(sum(fnum(v["가입자수_2025"]) for v in ind_sub.values()))
w25_sz = int(sum(fnum(v["가입자수_2025"]) for v in size_sub.values()))
w24_ind = int(sum(fnum(v["가입자수_2024"]) for v in ind_sub.values()))
lt_keys = ["5인미만", "5인~49인", "50인~99인", "100인~299인"]
ge_keys = ["300인~999인", "1,000인이상"]
lt = {
    "victims_2025": int(sum(fnum(size[k]["재해자수_2025"]) for k in lt_keys)),
    "workers_2025": int(sum(fnum(size[k]["가입자수_2025"]) for k in lt_keys)),
    "victims_2024": int(sum(fnum(size[k]["재해자수_2024"]) for k in lt_keys)),
    "workers_2024": int(sum(fnum(size[k]["가입자수_2024"]) for k in lt_keys)),
}
lt["rate_2025"] = round(lt["victims_2025"] / lt["workers_2025"] * 100, 4)
lt["rate_2024"] = round(lt["victims_2024"] / lt["workers_2024"] * 100, 4)
ge = {
    "victims_2025": int(sum(fnum(size[k]["재해자수_2025"]) for k in ge_keys)),
    "workers_2025": int(sum(fnum(size[k]["가입자수_2025"]) for k in ge_keys)),
    "victims_2024": int(sum(fnum(size[k]["재해자수_2024"]) for k in ge_keys)),
    "workers_2024": int(sum(fnum(size[k]["가입자수_2024"]) for k in ge_keys)),
}
ge["rate_2025"] = round(ge["victims_2025"] / ge["workers_2025"] * 100, 4)
ge["rate_2024"] = round(ge["victims_2024"] / ge["workers_2024"] * 100, 4)

results = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "candidate": "round-027 candidate 2 (P1): Korea e-나라지표 1514 산업재해 현황 1998-2025 measurement audit",
    "panels": [p_annual, p_industry, p_size, p_qtr, p_att, p_breaks, p_ext],
    "annual_table_structure": {"rows": 10, "years": [1998, 2025], "cells": 280,
                               "numeric_cells": sum(1 for r in annual_rows if r[4] != ""),
                               "missing_cells": [(r[0], r[3]) for r in annual_rows if r[4] == ""],
                               "yoy_cells_total": yoy_cells_total,
                               "yoy_printed_nonnull": len(printed_nonnull),
                               "yoy_computable_from_table_levels": len(computable_yoy),
                               "yoy_out_of_window_base_1998": len(no_base_yoy),
                               "yoy_missing_printed": len(missing_yoy),
                               "yoy_mismatch_gt_0.2pp": len(mismatches),
                               "yoy_mismatch_records": mismatches,
                               "yoy_missing_records": missing_yoy,
                               "yoy_max_abs_diff_excl_mismatch": round(max(abs(r["diff_pp"]) for r in computable_yoy if r["flag"] == "ok"), 2)},
    "summary": {
        "rate_endpoints_pct": {f"{a}-{b}": pct(RATE[a], RATE[b]) for a, b in [(1998, 2025), (1998, 2003), (2003, 2017), (2017, 2025), (2017, 2024), (2024, 2025)]},
        "rate_levels": {str(y): RATE[y] for y in (1998, 2003, 2017, 2019, 2020, 2021, 2022, 2024, 2025)},
        "lt300_endpoints_pct": {f"{a}-{b}": pct(LT300[a], LT300[b]) for a, b in [(1998, 2025), (2017, 2025), (2017, 2024)]},
        "fatal_endpoints_pct": {f"{a}-{b}": pct(FATAL[a], FATAL[b]) for a, b in [(1998, 2025), (2002, 2025), (2010, 2025), (2015, 2025)]},
        "deaths_endpoints_pct": {f"{a}-{b}": pct(DEATHS[a], DEATHS[b]) for a, b in [(1998, 2025), (2024, 2025), (2016, 2017), (2017, 2018)]},
        "disease_endpoints_pct": {f"{a}-{b}": pct(DISEASE[a], DISEASE[b]) for a, b in [(1998, 2025), (2017, 2025), (2024, 2025), (2020, 2021)]},
        "disease_share_2025_pct": round(DISEASE[2025] / vic25 * 100, 2),
        "disease_share_2024_pct": round(DISEASE[2024] / vic24 * 100, 2),
        "deaths_per_disease_1998": round(DEATHS[1998] / DISEASE[1998], 3),
        "deaths_per_disease_2025": round(DEATHS[2025] / DISEASE[2025], 4),
    },
    "annual2025": {
        "selected_values": selected,
        "rate_recomputed_2025": round(r25_rec, 4),
        "rate_recomputed_2024": round(r24_rec, 4),
        "fatal_rate_recomputed_2025": round(872 / ins25 * 10000, 4),
        "fatal_rate_recomputed_2024": round(827 / ins24 * 10000, 4),
        "accident_rate_recomputed_2025": round(113305 / ins25 * 100, 4),
        "disease_rate_recomputed_2025": round(33825 / ins25 * 100, 4),
        "rate_2025_if_denominator_2024": round(cf25, 4),
        "rate_2025_if_denominator_2024_pct_vs_2024_precise": round((vic25 / vic24 - 1) * 100, 2),
        "rate_2025_if_denominator_2024_pct_vs_2024_rounded_repr": round((0.6869 / 0.6665 - 1) * 100, 2),
        "victims_ratio": round(ratio_v, 4),
        "denominator_ratio": round(ratio_w, 4),
        "victims_effect_pct": round((ratio_v - 1) * 100, 2),
        "denominator_effect_pct": round((1 / ratio_w - 1) * 100, 2),
        "net_rate_change_pct": round((ratio_v / ratio_w - 1) * 100, 2),
        "deaths_change_pct": pct(DEATHS[2024], DEATHS[2025]),
        "lt300_recomputed": lt,
        "ge300_recomputed": ge,
        "ge300_change_pct": pct(ge["rate_2024"], ge["rate_2025"]),
        "lt300_change_pct": pct(lt["rate_2024"], lt["rate_2025"]),
        "closure": {
            "workers_2025_total": int(ins25), "workers_2025_industry_sum": w25_ind,
            "workers_2025_size_sum": w25_sz, "workers_2025_gap_industry": int(ins25 - w25_ind),
            "workers_2025_gap_size": int(ins25 - w25_sz),
            "workers_2025_gap_share_pct": round((ins25 - w25_ind) / ins25 * 100, 2),
            "workers_2024_total": int(ins24), "workers_2024_industry_sum": w24_ind,
            "workers_2024_gap_industry": int(ins24 - w24_ind),
            "victims_2025_industry_sum": int(sum(fnum(v["재해자수_2025"]) for v in ind_sub.values())),
            "victims_2024_industry_sum": int(sum(fnum(v["재해자수_2024"]) for v in ind_sub.values())),
            "deaths_2025_industry_sum": int(sum(fnum(v["사망자수_2025"]) for v in ind_sub.values())),
            "deaths_2024_industry_sum": int(sum(fnum(v["사망자수_2024"]) for v in ind_sub.values())),
            "victims_2025_size_sum": int(sum(fnum(v["재해자수_2025"]) for v in size_sub.values())),
            "deaths_2025_size_sum": int(sum(fnum(v["사망자수_2025"]) for v in size_sub.values())),
        },
        "industry_top": {
            k: {"victims_2025": int(fnum(ind[k]["재해자수_2025"])), "victims_2024": int(fnum(ind[k]["재해자수_2024"])),
                "rate_2025": float(ind[k]["재해율_2025"]), "rate_2024": float(ind[k]["재해율_2024"]),
                "deaths_2025": int(fnum(ind[k]["사망자수_2025"])), "deaths_2024": int(fnum(ind[k]["사망자수_2024"]))}
            for k in ("광업", "제조업", "건설업", "운수창고통신업", "기타의사업")
        },
        "manufacturing_construction_death_share_2025_pct": round((538 + 569) / 2248 * 100, 2),
    },
    "robustness": {
        "R1_pandemic_exclusion": {
            "rate_2019": RATE[2019], "rate_2022": RATE[2022],
            "rate_2019_2022_pct": pct(RATE[2019], RATE[2022]),
            "cagr_1998_2025_pct": cagr_all,
            "cagr_1998_2025_excl_2020_2021_pct": cagr_wo,
            "ols_slope_full": round(slope_all, 5), "ols_slope_excl": round(slope_wo, 5),
            "note": "log-linear OLS on annual rate, 27 vs 25 points",
        },
        "R2_window_sensitivity": windows,
        "R3_size_recomputation": {"lt300": lt, "ge300": ge,
                                  "indicator_lt300_2025": LT300[2025], "indicator_lt300_2024": LT300[2024]},
        "R4_external_comparators": {
            "indicator_8102_2025_allcause_fatality_rate_10k": round(DEATHS[2025] / ins25 * 10000, 2),
            "indicator_1514_2025_accident_fatality_rate_10k": FATAL[2025],
            "ratio_allcause_to_accident_printed": round((DEATHS[2025] / ins25 * 10000) / FATAL[2025], 2),
            "ratio_allcause_to_accident_recomputed": round((DEATHS[2025] / ins25 * 10000) / (872 / ins25 * 10000), 2),
            "8102_narrative_anchors": {"2001": 2.6, "2010": 1.36, "2021": 1.07, "2022": 1.10, "2023": 0.98},
            "8102_narrative_present": {k: (k in t8102) for k in ["2001년 2.6명", "2010년 1.36명", "2021년 1.07명", "2022년에 1.10명", "2023년에 0.98명", "2,248명", "2,098명"]},
            "quarterly_2026": {
                "q2": {k: q["q2"][k] for k in ("재해율", "재해자수", "사망자수", "사고사망자수", "질병재해자수")},
                "q3": {k: q["q3"][k] for k in ("재해율", "재해자수", "사망자수", "사고사망자수", "질병재해자수")},
                "q3_minus_q2": {
                    "rate_pp": round(fnum(q["q3"]["재해율"]) - fnum(q["q2"]["재해율"]), 2),
                    "victims_added": int(fnum(q["q3"]["재해자수"]) - fnum(q["q2"]["재해자수"])),
                    "deaths_added": int(fnum(q["q3"]["사망자수"]) - fnum(q["q2"]["사망자수"])),
                },
                "page_narrative_matches_q2": "2026. 6월말 현재 재해율은 0.32%" in re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", read("kr_idx1514.html")))),
            },
            "indicator_vs_annual_consistency": {
                "rate_2025": RATE[2025] == V["재해율_2025"],
                "rate_2024": RATE[2024] == V["재해율_2024"],
                "deaths_2025": DEATHS[2025] == V["사망자수_2025"],
                "fatal_2025": FATAL[2025] == V["사고사망만인율_2025"],
                "disease_2025": DISEASE[2025] == V["질병재해자수_2025"],
            },
        },
    },
    "break_register_count": len(BREAKS),
    "source_manifest": manifest,
}
json.dump(results, open(os.path.join(STAGE2, "stage2_kr_results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("stage2 panels written")
for p in results["panels"]:
    print(" ", p["file"], p["rows"], p["bytes"], p["sha256"][:16])
print("yoy printed nonnull", len(computable_yoy), "missing", len(missing_yoy), "mismatch", len(mismatches), mismatches)
print("rate endpoints", results["summary"]["rate_endpoints_pct"])
print("cagr all/wo", cagr_all, cagr_wo, "rate 2019->2022", pct(RATE[2019], RATE[2022]))
print("windows", windows)
print("closure", results["annual2025"]["closure"])
print("8102 ratio", results["robustness"]["R4_external_comparators"]["ratio_allcause_to_accident_printed"])
print("8102 presence", results["robustness"]["R4_external_comparators"]["8102_narrative_present"])
print("page_narrative_matches_q2", results["robustness"]["R4_external_comparators"]["quarterly_2026"]["page_narrative_matches_q2"])
