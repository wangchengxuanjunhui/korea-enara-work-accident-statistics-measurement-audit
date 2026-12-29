# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: independent re-parse + assertion checks -> stage1_kr_check.json."""
import os, re, json, html, hashlib, zipfile, struct, zlib
from html.parser import HTMLParser

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")
OUT = []
def ck(name, cond, detail=""):
    OUT.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        print("FAIL", name, detail)

# --- independent HTML table parser ---
class TParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.in_tr = False
        self.in_td = False
        self.cur_row = None
        self.cur_cell = None
        self.buf = ""
        self.headers = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "tr" and (a.get("id", "").startswith("tr_151401_")):
            self.in_tr = True; self.cur_row = []
        elif tag in ("th", "td") and self.in_tr:
            self.in_td = True; self.buf = ""
            cur = {"item": a.get("item-id", ""), "tag": tag}
            if tag == "td":
                cur["y"] = a.get("item-id", "")
            self.cur_cell = cur
    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.in_td:
            self.cur_cell["text"] = self.buf.strip()
            self.cur_row.append(self.cur_cell)
            self.in_td = False
        elif tag == "tr" and self.in_tr:
            self.rows.append(self.cur_row); self.in_tr = False
    def handle_data(self, data):
        if self.in_td:
            self.buf += data

raw = open(os.path.join(CACHE, "kr_idx1514_stat_full.html"), encoding="utf-8", errors="ignore").read()
p = TParser(); p.feed(raw)
ck("html_table_10_rows", len(p.rows) == 10, len(p.rows))
data = {}
label_map = {}
for r in p.rows:
    head = r[0]["text"].replace("\xa0", " ").strip()
    vals = {}
    for c in r[1:]:
        if c.get("tag") == "td" and c.get("y", "").endswith("Y"):
            y = int(c["y"][:-1]); t = c["text"].replace(",", "").strip()
            vals[y] = None if t in ("-", "") else float(t)
    data[head] = vals
ck("html_table_cells_280", sum(len(v) for v in data.values()) == 280)
years = sorted(data["전체 재해율"].keys())
ck("years_1998_2025", years == list(range(1998, 2026)))
# missing cells
miss = [(k, y) for k, v in data.items() for y, val in v.items() if val is None]
ck("missing_exactly_two_2002", sorted(miss) == [("전년대비 사고사망만인율 증감율", 2002), ("전년대비 사망자수 증감율", 2002)], miss)

R = data["전체 재해율"]; L = data["300인 미만 사업장 재해율"]; F = data["사고성 사망만인율"]
D = data["사망자수"]; Q = data["업무상 질병자수"]
anch = [
    ("rate_1998", R[1998], 0.68), ("rate_2003", R[2003], 0.90), ("rate_2017", R[2017], 0.48), ("rate_2024", R[2024], 0.67), ("rate_2025", R[2025], 0.65),
    ("lt300_1998", L[1998], 0.87), ("lt300_1999", L[1999], 0.99), ("lt300_2017", L[2017], 0.55), ("lt300_2024", L[2024], 0.70), ("lt300_2025", L[2025], 0.70),
    ("fatal_1998", F[1998], 2.19), ("fatal_2002", F[2002], 1.14), ("fatal_2010", F[2010], 0.78), ("fatal_2024", F[2024], 0.39), ("fatal_2025", F[2025], 0.38),
    ("deaths_1998", D[1998], 2212), ("deaths_2001", D[2001], 2748), ("deaths_2016", D[2016], 1777), ("deaths_2024", D[2024], 2098), ("deaths_2025", D[2025], 2248),
    ("disease_1998", Q[1998], 1838), ("disease_2017", Q[2017], 9183), ("disease_2024", Q[2024], 26998), ("disease_2025", Q[2025], 33825),
]
for n, got, exp in anch:
    ck(n, abs(got - exp) < 1e-9, f"{got} vs {exp}")

def pct(a, b): return round((b - a) / a * 100, 2)
der = [
    ("rate_1998_2025", pct(R[1998], R[2025]), -4.41), ("rate_2003_2017", pct(R[2003], R[2017]), -46.67),
    ("rate_2017_2025", pct(R[2017], R[2025]), 35.42),
    ("lt300_1998_2025", pct(L[1998], L[2025]), -19.54), ("fatal_1998_2025", pct(F[1998], F[2025]), -82.65),
    ("deaths_1998_2025", pct(D[1998], D[2025]), 1.63), ("deaths_2024_2025", pct(D[2024], D[2025]), 7.15),
    ("deaths_2001_2002", pct(D[2001], D[2002]), -5.2), ("disease_1998_2025", pct(Q[1998], Q[2025]), 1740.32),
    ("disease_2017_2025", pct(Q[2017], Q[2025]), 268.34), ("disease_2024_2025", pct(Q[2024], Q[2025]), 25.29),
]
for n, got, exp in der:
    ck(n, abs(got - exp) < 0.02, f"{got} vs {exp}")

# official printed yoy anchors
ck("yoy_2025_rate_-3.0", data["전년대비 재해율 증감율"][2025] == -3.0)
ck("yoy_2025_deaths_7.1", data["전년대비 사망자수 증감율"][2025] == 7.1)
ck("yoy_2025_disease_25.3", data["전년대비 질병자수 증감율"][2025] == 25.3)
ck("yoy_2024_rate_1.5", data["전년대비 재해율 증감율"][2024] == 1.5)

# --- indicator page text ---
raw1514 = open(os.path.join(CACHE, "kr_idx1514.html"), encoding="utf-8", errors="ignore").read()
txt1514 = html.unescape(re.sub(r"<[^>]+>", " ", raw1514))
txt1514 = re.sub(r"\s+", " ", txt1514)
for key in ["재해자수/산재보험적용근로자수×100", "업무상사고 사망자수/산재보험적용근로자수×10,000",
            "1998~2001년 자료와 2002년 이후 자료의 산출기준이 서로 달라 자료 비교 불가",
            "1998~2010년 연도자료와 2011년 이후 자료의 산출기준이 서로 달라",
            "'14.7.1.부터 발생한 재해", "2015년 이후 산업재해현황 연도자료",
            "18.1.1.부터 확대 적용", "자료 출처 : 『산업재해 현황분석』",
            "2003년부터 5인 미만 사업장 산업안전보건법 적용 확대", "2026-12-08", "2027-03-19"]:
    ck("text_1514_has:" + key[:24], key in txt1514, key)

# --- attachments ---
att = json.load(open(os.path.join(BASE, "stage1_kr_attachments.json"), encoding="utf-8"))
ck("attachments_62", att["count"] == 62, att["count"])
ck("attachment_top_2026Q3", att["items"][0]["title"].startswith("2026.3분기") and att["items"][0]["date"] == "2026-12-09", att["items"][0])
ck("attachment_2025_annual_present", any("2025년 산업재해현황" in x["title"] for x in att["items"]))

# --- HWP / HWPX independent re-extract ---
ann_txt = open(os.path.join(CACHE, "kr_att_2025_annual_text.txt"), encoding="utf-8").read()
for key in ["재해율: 0.65%", "재해자수: 147,130명", "사망자수: 2,248명", "사고사망자수: 872명",
            "질병재해자수: 33,825명", "ㅇ 가입자수(명) 22,754,436 21,420,560", "5인 미만", "재해율(%) 0.65 0.67 -0.02 -3.0"]:
    ck("annual2025_has:" + key[:20], key in ann_txt, key)
ck("annual2025_total_series_regex", re.search(r"22,754,436\s+147,130\s+0\.65\s+21,420,560\s+142,771\s+0\.67", ann_txt) is not None)

q2 = open(os.path.join(CACHE, "kr_att_2026Q2_text.txt"), encoding="utf-8").read()
q3 = open(os.path.join(CACHE, "kr_att_2026Q3_text.txt"), encoding="utf-8").read()
for key in ["2026. 2분기(누적)", "재해율: 0.32%", "재해자수: 75,872명", "사망자수: 1,049명", "사고사망자수: 409명", "질병재해자수: 20,419명"]:
    ck("q2_has:" + key[:18], key in q2, key)
for key in ["2026. 3분기(누적)", "재해율: 0.50%", "재해자수: 118,028명", "사망자수: 1,564명", "사고사망자수: 584명", "질병재해자수: 31,496명"]:
    ck("q3_has:" + key[:18], key in q3, key)

# --- derived from 2025 annual report ---
A = json.load(open(os.path.join(BASE, "stage1_kr_annual2025.json"), encoding="utf-8"))
V = A["values"]; ind = A["industry_rows"]; size = A["size_rows"]
def f(x): return float(str(x).replace(",", ""))
ck("rate_recalc_2025", abs(f(ind["전체"]["재해자수_2025"]) / f(ind["전체"]["가입자수_2025"]) * 100 - 0.6466) < 0.0002)
ck("rate_recalc_2024", abs(f(ind["전체"]["재해자수_2024"]) / f(ind["전체"]["가입자수_2024"]) * 100 - 0.6665) < 0.0002)
ck("fatal_rate_recalc_2025_0.383", abs(872 / 22754436 * 10000 - 0.3832) < 0.0002)
ck("fatal_rate_recalc_2024_0.386", abs(827 / 21420560 * 10000 - 0.3861) < 0.0002)
cf = 147130 / 21420560 * 100
ck("counterfactual_rate_0.6869", abs(cf - 0.6869) < 0.0002, round(cf, 4))
ck("log_decomp_net_-2.99", abs(((147130 / 142771) / (22754436 / 21420560) - 1) * 100 + 2.99) < 0.05)
lt_v = sum(f(size[k]["재해자수_2025"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt_w = sum(f(size[k]["가입자수_2025"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt_v4 = sum(f(size[k]["재해자수_2024"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt_w4 = sum(f(size[k]["가입자수_2024"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
ck("lt300_2025_0.7009", abs(lt_v / lt_w * 100 - 0.7009) < 0.0002)
ck("lt300_2024_0.7030", abs(lt_v4 / lt_w4 * 100 - 0.7030) < 0.0002)
ge_v = f(size["300인~999인"]["재해자수_2025"]) + f(size["1,000인이상"]["재해자수_2025"])
ge_w = f(size["300인~999인"]["가입자수_2025"]) + f(size["1,000인이상"]["가입자수_2025"])
ge_v4 = f(size["300인~999인"]["재해자수_2024"]) + f(size["1,000인이상"]["재해자수_2024"])
ge_w4 = f(size["300인~999인"]["가입자수_2024"]) + f(size["1,000인이상"]["가입자수_2024"])
ck("ge300_2025_0.4389", abs(ge_v / ge_w * 100 - 0.4389) < 0.0002)
ck("ge300_2024_0.4989", abs(ge_v4 / ge_w4 * 100 - 0.4989) < 0.0002)
ind_sub = {k: v for k, v in ind.items() if k != "전체"}
size_sub = {k: v for k, v in size.items() if k != "전체"}
ck("industry_victims_2025_sum_147130", int(sum(f(v["재해자수_2025"]) for v in ind_sub.values())) == 147130)
ck("industry_victims_2024_sum_142771", int(sum(f(v["재해자수_2024"]) for v in ind_sub.values())) == 142771)
ck("industry_deaths_2025_sum_2248", int(sum(f(v["사망자수_2025"]) for v in ind_sub.values())) == 2248)
ck("industry_deaths_2024_sum_2098", int(sum(f(v["사망자수_2024"]) for v in ind_sub.values())) == 2098)
ck("size_victims_2025_sum_147130", int(sum(f(v["재해자수_2025"]) for v in size_sub.values())) == 147130)
ck("size_deaths_2025_sum_2248", int(sum(f(v["사망자수_2025"]) for v in size_sub.values())) == 2248)
ws25 = sum(f(v["가입자수_2025"]) for v in ind_sub.values())
ws24 = sum(f(v["가입자수_2024"]) for v in ind_sub.values())
ck("workers_sum_2025_22597776", int(ws25) == 22597776, ws25)
ck("workers_gap_2025_156660", int(V["가입자수_2025"] - ws25) == 156660)
ck("workers_gap_share_0.69", abs((V["가입자수_2025"] - ws25) / V["가입자수_2025"] * 100 - 0.69) < 0.01)
ck("workers_gap_2024_0", int(V["가입자수_2024"] - ws24) == 0, V["가입자수_2024"] - ws24)

# consistency 2025 annual vs indicator table
ck("consistency_rate_2025", A["values"]["재해율_2025"] == R[2025] and A["values"]["재해율_2024"] == R[2024])
ck("consistency_deaths_2025", A["values"]["사망자수_2025"] == D[2025] and A["values"]["사망자수_2024"] == D[2024])
ck("consistency_disease_2025", A["values"]["질병재해자수_2025"] == Q[2025])
ck("consistency_fatal_2025", A["values"]["사고사망만인율_2025"] == F[2025])
ck("consistency_lt300_2025", abs(lt_v / lt_w * 100 - L[2025]) < 0.01)

# quarterly
q = json.load(open(os.path.join(BASE, "stage1_kr_quarterly2026.json"), encoding="utf-8"))
ck("q2_rec_rate_0.32", q["q2"]["재해율"] == "0.32" and q["q2"]["사망자수"] == "1,049" and q["q2"]["질병재해자수"] == "20,419")
ck("q3_rec_rate_0.50", q["q3"]["재해율"] == "0.50" and q["q3"]["사망자수"] == "1,564" and q["q3"]["질병재해자수"] == "31,496")
ck("page_narrative_matches_q2", "2026. 6월말 현재 재해율은 0.32%" in txt1514 and "1,049명" in txt1514 and "20,419명" in txt1514)

# 8102 page
raw8 = open(os.path.join(CACHE, "kr_idx8102.html"), encoding="utf-8", errors="ignore").read()
t8 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw8)))
for key in ["산재 적용대상 근로자 1만명당 산재 사망자수", "2021년 1.07명", "2022년에 1.10명", "2023년에 0.98명", "2,248명", "2,098명"]:
    ck("text_8102_has:" + key[:20], key in t8, key)

# manifest + locks + portal
man = json.load(open(os.path.join(BASE, "stage1_kr_source_manifest.json"), encoding="utf-8"))
ck("manifest_6_files", len(man["files"]) == 6)
for rec in man["files"]:
    b = open(os.path.join(CACHE, rec["name"]), "rb").read()
    ck("manifest_sha:" + rec["name"], hashlib.sha256(b).hexdigest() == rec["sha256"] and len(b) == rec["bytes"])
locks = json.load(open(os.path.join(BASE, "stage1_kr_journal_lock_scan.json"), encoding="utf-8"))
ck("locks_total_74", locks["locks_total"] == 74 and locks["locks_states"].get("locked") == 65 and locks["locks_states"].get("released") == 9)
ck("oem_available", locks["candidates"]["Occupational and Environmental Medicine"]["available"] is True)
ck("sjweh_available", locks["candidates"]["Scandinavian Journal of Work, Environment & Health"]["available"] is True)
ck("jpubh_available", locks["candidates"]["Journal of Public Health"]["available"] is True)
ck("bmjopen_locked", locks["candidates"]["BMJ Open"]["available"] is False)
portal = json.load(open(os.path.join(BASE, "portal_retest_stage1_kr_20261229.json"), encoding="utf-8"))
ck("springer_all_503", all(x["status"] == 503 for x in portal["springer"]))
ck("scholarone_all_200", all(x["status"] == 200 for x in portal["scholarone"]))

res = {"generated_at": "2026-12-29", "total": len(OUT), "passed": sum(1 for x in OUT if x["ok"]),
       "failed": sum(1 for x in OUT if not x["ok"]), "checks": OUT}
open(os.path.join(BASE, "stage1_kr_check.json"), "w", encoding="utf-8").write(json.dumps(res, ensure_ascii=False, indent=2))
print("checks:", res["total"], "passed:", res["passed"], "failed:", res["failed"])
