# -*- coding: utf-8 -*-
"""Round-027 Korea stage 2: independent re-parse of frozen sources against the stage 2 CSV panels
and results JSON. Writes stage2_kr_verify_result.json."""
import os, re, json, csv, html, hashlib
from html.parser import HTMLParser

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
STAGE2 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段2-B-韩国工作事故统计测量审计"))

OUT = []
def ck(name, cond, detail=""):
    OUT.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        print("FAIL", name, detail)

def read_csv(name):
    return list(csv.DictReader(open(os.path.join(STAGE2, name), encoding="utf-8")))

# ------------------------------------------------------------ A. independent HTML parse
class TParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.in_tr, self.in_cell, self.cur_row, self.cur, self.buf = [], False, False, None, None, ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "tr" and a.get("id", "").startswith("tr_151401_"):
            self.in_tr, self.cur_row = True, {"id": a["id"], "cells": []}
        elif tag in ("th", "td") and self.in_tr:
            self.in_cell, self.buf = True, ""
            self.cur = {"tag": tag, "item": a.get("item-id", "")}
    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.in_cell:
            self.cur["text"] = self.buf.strip()
            self.cur_row["cells"].append(self.cur)
            self.in_cell = False
        elif tag == "tr" and self.in_tr:
            self.rows.append(self.cur_row)
            self.in_tr = False
    def handle_data(self, data):
        if self.in_cell:
            self.buf += data

raw = open(os.path.join(CACHE, "kr_idx1514_stat_full.html"), encoding="utf-8", errors="ignore").read()
tp = TParser(); tp.feed(raw)
ck("A1_rows_10", len(tp.rows) == 10, len(tp.rows))
parsed = {}
for r in tp.rows:
    rid = r["id"].replace("tr_151401_", "")
    vals = {}
    for c in r["cells"]:
        if c["tag"] == "td" and c["item"].endswith("Y"):
            s = c["text"].replace(",", "").strip()
            vals[int(c["item"][:-1])] = None if s in ("-", "", "–") else float(s)
    parsed[rid] = vals
ck("A2_cells_280", sum(len(v) for v in parsed.values()) == 280, sum(len(v) for v in parsed.values()))

panel = read_csv("kr_annual_1998_2025_panel.csv")
ck("A3_panel_rows_280", len(panel) == 280, len(panel))
by_code = {}
for row in panel:
    by_code.setdefault(row["series_code"], {})[int(row["year"])] = row
CODE_RID = {"RATE": "1", "RATE_YOY": "2", "LT300_RATE": "3", "LT300_YOY": "4", "FATAL_RATE_10K": "5",
            "FATAL_RATE_YOY": "6", "DEATHS": "7", "DEATHS_YOY": "8", "DISEASE": "9", "DISEASE_YOY": "10"}
mismatch_cells = []
for code, rid in CODE_RID.items():
    for y in range(1998, 2026):
        exp = parsed[rid][y]
        got_raw = by_code[code][y]["value"]
        got = None if got_raw == "" else float(got_raw)
        if exp != got:
            mismatch_cells.append((code, y, exp, got))
ck("A4_panel_values_equal_html", len(mismatch_cells) == 0, mismatch_cells[:5])
for code, rid in CODE_RID.items():
    if not code.endswith("_YOY"):
        continue
    base = {"RATE_YOY": "RATE", "LT300_YOY": "LT300_RATE", "FATAL_RATE_YOY": "FATAL_RATE_10K",
            "DEATHS_YOY": "DEATHS", "DISEASE_YOY": "DISEASE"}[code]
    rows = by_code[code]
    base_rows = by_code[base]
    for y in range(1998, 2026):
        r = rows[y]
        pr = None if r["yoy_printed"] == "" else float(r["yoy_printed"])
        exp = parsed[rid][y]
        ck(f"A5_printed_{code}_{y}", pr == exp, (pr, exp))
        if r["yoy_recomputed_from_levels"] != "":
            prev = float(base_rows[y - 1]["value"]); cur = float(base_rows[y]["value"])
            comp = round((cur - prev) / prev * 100, 2)
            ck(f"A6_comp_{code}_{y}", abs(float(r["yoy_recomputed_from_levels"]) - comp) < 1e-9, (r["yoy_recomputed_from_levels"], comp))
        if r["yoy_flag"] == "ok":
            ck(f"A7_flag_ok_{code}_{y}", abs(pr - round((float(base_rows[y]["value"]) - float(base_rows[y - 1]["value"])) / float(base_rows[y - 1]["value"]) * 100, 2)) <= 0.2)

# missing cells exactly 2
missing = [(row["series_code"], int(row["year"])) for row in panel if row["value"] == ""]
ck("A8_missing_exactly_2_2002", sorted(missing) == [("DEATHS_YOY", 2002), ("FATAL_RATE_YOY", 2002)], missing)
yoy_flags = {}
for row in panel:
    if row["series_code"].endswith("_YOY"):
        yoy_flags[row["yoy_flag"]] = yoy_flags.get(row["yoy_flag"], 0) + 1
ck("A9_yoy_flag_counts", yoy_flags == {"ok": 132, "mismatch_gt_0.2pp": 1, "missing_printed": 2, "no_base_year": 5}, yoy_flags)

# ------------------------------------------------------------ B. annual HWP text independent checks
ann_txt = open(os.path.join(CACHE, "kr_att_2025_annual_text.txt"), encoding="utf-8").read()
res = json.load(open(os.path.join(STAGE2, "stage2_kr_results.json"), encoding="utf-8"))
V = res["annual2025"]["selected_values"]
def num(x): return float(str(x).replace(",", ""))

ind = read_csv("kr_industry_2025_2024_panel.csv")
sz = read_csv("kr_size_2025_2024_panel.csv")
ck("B1_industry_11_rows", len(ind) == 11, len(ind))
ck("B2_size_7_rows", len(sz) == 7, len(sz))
# independent row presence in annual raw text: label followed by 6 numbers (insured, victims, rate x2)
def label_pat(s):
    return r"\s*".join(re.escape(ch) for ch in s if not ch.isspace())
for r in ind:
    pat = label_pat(r["industry_ko"]) + r"\s+" + re.escape(f"{int(r['insured_2025']):,}") + r"\s+" + re.escape(f"{int(r['victims_2025']):,}")
    found = re.search(pat, ann_txt) is not None
    if r["industry_ko"] in ("전체", "광업", "제조업", "건설업", "전기·가스·증기·수도사업", "운수창고통신업", "임업", "어업", "농업", "금융및보험업", "기타의사업"):
        ck("B3_industry_in_text_" + r["industry_ko"], found, pat[:80])
for r in sz:
    label = r["size_ko"]
    pat = label_pat(label) + r"\s+" + re.escape(f"{int(r['insured_2025']):,}") + r"\s+" + re.escape(f"{int(r['victims_2025']):,}")
    if r["size_ko"] != "전체":
        ck("B4_size_in_text_" + r["size_ko"], re.search(pat, ann_txt) is not None, pat[:80])

# recomputed rates from panel columns equal printed and equals raw arithmetic
for r in ind:
    ck("B5_ind_rate_2025_" + r["industry_ko"], abs(float(r["rate_recomputed_2025"]) - round(int(r["victims_2025"]) / int(r["insured_2025"]) * 100, 4)) < 1e-9)
for r in sz:
    ck("B6_size_rate_2025_" + r["size_ko"], abs(float(r["rate_recomputed_2025"]) - round(int(r["victims_2025"]) / int(r["insured_2025"]) * 100, 4)) < 1e-9)

# ------------------------------------------------------------ C. quarterly panel vs raw text
q2 = open(os.path.join(CACHE, "kr_att_2026Q2_text.txt"), encoding="utf-8").read()
q3 = open(os.path.join(CACHE, "kr_att_2026Q3_text.txt"), encoding="utf-8").read()
qrows = read_csv("kr_quarterly_2026_panel.csv")
ck("C1_q_rows_24", len(qrows) == 24, len(qrows))
for qtext, qcode in [(q2, "Q2"), (q3, "Q3")]:
    for r in [x for x in qrows if x["period_code"] == qcode]:
        m = re.search(re.escape(r["metric_ko"]) + r"\s*:\s*([\d.,]+)", qtext)
        ck(f"C2_{qcode}_{r['metric_code']}", m is not None and abs(num(m.group(1)) - float(r["value"])) < 1e-9, (m.group(1) if m else None, r["value"]))

# ------------------------------------------------------------ D. derived checks recomputed independently from panels
R = {y: float(by_code["RATE"][y]["value"]) for y in range(1998, 2026)}
F = {y: float(by_code["FATAL_RATE_10K"][y]["value"]) for y in range(1998, 2026)}
D = {y: float(by_code["DEATHS"][y]["value"]) for y in range(1998, 2026)}
Q = {y: float(by_code["DISEASE"][y]["value"]) for y in range(1998, 2026)}
L3 = {y: float(by_code["LT300_RATE"][y]["value"]) for y in range(1998, 2026)}
def pct(a, b): return round((b - a) / a * 100, 2)
s = res["summary"]
ck("D1_rate_1998_2025", s["rate_endpoints_pct"]["1998-2025"] == pct(R[1998], R[2025]))
ck("D2_rate_2003_2017", s["rate_endpoints_pct"]["2003-2017"] == pct(R[2003], R[2017]))
ck("D3_rate_2017_2025", s["rate_endpoints_pct"]["2017-2025"] == pct(R[2017], R[2025]))
ck("D4_fatal_1998_2025", s["fatal_endpoints_pct"]["1998-2025"] == pct(F[1998], F[2025]))
ck("D5_disease_1998_2025", s["disease_endpoints_pct"]["1998-2025"] == pct(Q[1998], Q[2025]))
ck("D6_deaths_2024_2025", s["deaths_endpoints_pct"]["2024-2025"] == pct(D[2024], D[2025]))
ck("D7_disease_share_2025", s["disease_share_2025_pct"] == round(Q[2025] / 147130 * 100, 2))

total_ind = [r for r in ind if r["industry_ko"] == "전체"][0]
total_sz = [r for r in sz if r["size_ko"] == "전체"][0]
ins25, ins24 = int(total_ind["insured_2025"]), int(total_ind["insured_2024"])
vic25, vic24 = int(total_ind["victims_2025"]), int(total_ind["victims_2024"])
ck("D8_rate_recalc_2025", abs(round(vic25 / ins25 * 100, 4) - 0.6466) < 0.0002)
ck("D9_rate_recalc_2024", abs(round(vic24 / ins24 * 100, 4) - 0.6665) < 0.0002)
cf = vic25 / ins24 * 100
ck("D10_counterfactual_0.6869", abs(round(cf, 4) - 0.6869) < 0.0002)
ck("D11_counterfactual_pct_precise_3.05", abs(round((vic25 / vic24 - 1) * 100, 2) - 3.05) < 0.01,
   round((vic25 / vic24 - 1) * 100, 2))
ck("D11b_counterfactual_pct_rounded_repr_3.06",
   res["annual2025"]["rate_2025_if_denominator_2024_pct_vs_2024_rounded_repr"] == 3.06)
ck("D12_victims_effect_3.05", res["annual2025"]["victims_effect_pct"] == 3.05)
ck("D13_denom_effect_-5.86", res["annual2025"]["denominator_effect_pct"] == -5.86)
ck("D14_net_-2.99", res["annual2025"]["net_rate_change_pct"] == -2.99)

ind_sub = [r for r in ind if r["industry_ko"] != "전체"]
sz_sub = [r for r in sz if r["size_ko"] != "전체"]
lt_keys = ["5인미만", "5인~49인", "50인~99인", "100인~299인"]
ge_keys = ["300인~999인", "1,000인이상"]
def ssum(rows, key, col): return sum(int(r[col]) for r in rows if r[key] in lt_keys)
lt_v25 = ssum(sz_sub, "size_ko", "victims_2025"); lt_w25 = ssum(sz_sub, "size_ko", "insured_2025")
lt_v24 = ssum(sz_sub, "size_ko", "victims_2024"); lt_w24 = ssum(sz_sub, "size_ko", "insured_2024")
ck("D15_lt300_2025_0.7009", abs(round(lt_v25 / lt_w25 * 100, 4) - 0.7009) < 0.0002, round(lt_v25 / lt_w25 * 100, 4))
ck("D16_lt300_2024_0.7030", abs(round(lt_v24 / lt_w24 * 100, 4) - 0.7030) < 0.0002)
ge_v25 = sum(int(r["victims_2025"]) for r in sz_sub if r["size_ko"] in ge_keys)
ge_w25 = sum(int(r["insured_2025"]) for r in sz_sub if r["size_ko"] in ge_keys)
ge_v24 = sum(int(r["victims_2024"]) for r in sz_sub if r["size_ko"] in ge_keys)
ge_w24 = sum(int(r["insured_2024"]) for r in sz_sub if r["size_ko"] in ge_keys)
ck("D17_ge300_2025_0.4389", abs(round(ge_v25 / ge_w25 * 100, 4) - 0.4389) < 0.0002)
ck("D18_ge300_2024_0.4989", abs(round(ge_v24 / ge_w24 * 100, 4) - 0.4989) < 0.0002)

w25 = sum(int(r["insured_2025"]) for r in ind_sub)
w24 = sum(int(r["insured_2024"]) for r in ind_sub)
w25s = sum(int(r["insured_2025"]) for r in sz_sub)
v25 = sum(int(r["victims_2025"]) for r in ind_sub)
v24 = sum(int(r["victims_2024"]) for r in ind_sub)
d25 = sum(int(r["deaths_2025"]) for r in ind_sub)
d24 = sum(int(r["deaths_2024"]) for r in ind_sub)
v25s = sum(int(r["victims_2025"]) for r in sz_sub)
d25s = sum(int(r["deaths_2025"]) for r in sz_sub)
ck("D19_workers_gap_2025_156660", ins25 - w25 == 156660 and ins25 - w25s == 156660, (ins25 - w25, ins25 - w25s))
ck("D20_workers_gap_2024_0", ins24 - w24 == 0)
ck("D21_closure_victims_deaths", v25 == 147130 and v24 == 142771 and d25 == 2248 and d24 == 2098 and v25s == 147130 and d25s == 2248)
ck("D22_gap_share_0.69", abs(round((ins25 - w25) / ins25 * 100, 2) - 0.69) < 0.01)

# robustness window values from panels
rb = res["robustness"]
for w in rb["R2_window_sensitivity"]:
    a, b = map(int, w["window"].split("-"))
    ck("D23_window_rate_" + w["window"], w["rate_pct"] == pct(R[a], R[b]) if R[a] != R[b] else w["rate_pct"] == 0.0, (w["rate_pct"], pct(R[a], R[b])))
ck("D24_cagr_present", rb["R1_pandemic_exclusion"]["cagr_1998_2025_pct"] == -1.21 and rb["R1_pandemic_exclusion"]["cagr_1998_2025_excl_2020_2021_pct"] == -1.24)
ck("D25_rate_2019_2022_12.07", rb["R1_pandemic_exclusion"]["rate_2019_2022_pct"] == 12.07)
r4 = rb["R4_external_comparators"]
ck("D26_8102_ratio_2.6", r4["ratio_allcause_to_accident_printed"] == 2.6 and r4["ratio_allcause_to_accident_recomputed"] == 2.58)
ck("D27_8102_anchors_all_present", all(r4["8102_narrative_present"].values()))
ck("D28_quarterly_page_matches_q2", r4["quarterly_2026"]["page_narrative_matches_q2"] is True)
ck("D29_indicator_annual_consistency", all(r4["indicator_vs_annual_consistency"].values()))
ck("D30_q3_minus_q2", r4["quarterly_2026"]["q3_minus_q2"] == {"rate_pp": 0.18, "victims_added": 42156, "deaths_added": 515})

# ------------------------------------------------------------ E. attachments and breaks
att = read_csv("kr_attachments_62.csv")
ck("E1_attachments_62", len(att) == 62, len(att))
ck("E2_att_top_q3", att[-1]["title"].startswith("2026.3분기") and att[-1]["date"] == "2026-12-09" and att[-1]["seq"] == "17920")
ck("E3_att_2025_annual_present", any("2025년 산업재해현황" in r["title"] for r in att))
brk = read_csv("kr_break_register.csv")
ck("E4_breaks_6", len(brk) == 6 and [r["break_id"] for r in brk] == ["1", "2", "3", "4", "5", "6"])
b12 = res["break_register_count"] == 6

# ------------------------------------------------------------ F. manifest / 8102 text
man = json.load(open(os.path.join(STAGE2, "stage2_kr_source_manifest.json"), encoding="utf-8"))
ck("F1_manifest_6", len(man["files"]) == 6 and all(x["matches_stage1"] for x in man["files"]))
for x in man["files"]:
    b = open(os.path.join(CACHE, x["name"]), "rb").read()
    ck("F2_sha_" + x["name"], hashlib.sha256(b).hexdigest() == x["sha256"] and len(b) == x["bytes"])
raw8102 = open(os.path.join(CACHE, "kr_idx8102.html"), encoding="utf-8", errors="ignore").read()
t8102 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw8102)))
ck("F3_8102_definition", "산재 적용대상 근로자 1만명당 산재 사망자수" in t8102)
for k in ["2001년 2.6명", "2010년 1.36명", "2021년 1.07명", "2022년에 1.10명", "2023년에 0.98명", "2,248명", "2,098명"]:
    ck("F4_8102_" + k, k in t8102)
raw1514 = open(os.path.join(CACHE, "kr_idx1514.html"), encoding="utf-8", errors="ignore").read()
t1514 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw1514)))
for k in ["1998~2001년 자료와 2002년 이후 자료의 산출기준이 서로 달라 자료 비교 불가",
          "1998~2010년 연도자료와 2011년 이후 자료의 산출기준이 서로 달라",
          "'14.7.1.부터 발생한 재해", "2015년 이후 산업재해현황 연도자료",
          "18.1.1.부터 확대 적용", "2026-12-08"]:
    ck("F5_1514_" + k[:24], k in t1514)

res_out = {"generated_at": "2026-12-29", "total": len(OUT),
           "passed": sum(1 for x in OUT if x["ok"]), "failed": sum(1 for x in OUT if not x["ok"]),
           "checks": OUT}
json.dump(res_out, open(os.path.join(STAGE2, "stage2_kr_verify_result.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("verify checks:", res_out["total"], "passed:", res_out["passed"], "failed:", res_out["failed"])
