# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: parse the 1998-2025 indicator table, derive summary metrics,
cross-check against the 2025 annual report / 2026 Q2-Q3 HWPX, write stage1_kr_analysis.json."""
import os, re, json, html, statistics

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")

raw = open(os.path.join(CACHE, "kr_idx1514_stat_full.html"), encoding="utf-8", errors="ignore").read()
hdr = re.findall(r"<th[^>]*data-id='t151401_h_(\d+)'[^>]*item-id='(\d+)Y'[^>]*>([^<]+)</th>", raw)
years = [int(y) for _, y, _ in hdr]
rows = re.findall(r"<tr id='tr_151401_(\d+)'>([\s\S]*?)</tr>", raw)

table = {}
labels = {}
for rid, body in rows:
    lm = re.search(r"<th[^>]*>([\s\S]*?)</th>", body)
    lab = html.unescape(re.sub(r"<[^>]+>", "", lm.group(1))).replace("\xa0", " ").strip() if lm else ""
    vals = re.findall(r"<td[^>]*item-id='(\d+)Y'[^>]*>([^<]*)</td>", body)
    row = {}
    for y, v in vals:
        s = v.strip().replace(",", "")
        row[int(y)] = None if s in ("", "-", "–") else float(s)
    table[rid] = row
    labels[rid] = lab

def pct(a, b):
    return round((b - a) / a * 100.0, 2)

R, RY, L, LY, F, FY, D, DY, Q, QY = [table[str(i)] for i in range(1, 11)]

summary = {
    "rate_1998": R[1998], "rate_2003": R[2003], "rate_2004": R[2004], "rate_2017": R[2017],
    "rate_2019": R[2019], "rate_2020": R[2020], "rate_2021": R[2021], "rate_2024": R[2024], "rate_2025": R[2025],
    "rate_1998_2025_pct": pct(R[1998], R[2025]), "rate_2003_2025_pct": pct(R[2003], R[2025]),
    "rate_1998_2003_pct": pct(R[1998], R[2003]), "rate_2003_2017_pct": pct(R[2003], R[2017]),
    "rate_2017_2025_pct": pct(R[2017], R[2025]), "rate_2017_2024_pct": pct(R[2017], R[2024]),
    "rate_2024_2025_pct": pct(R[2024], R[2025]),
    "lt300_rate_1998": L[1998], "lt300_rate_1999": L[1999], "lt300_rate_2017": L[2017],
    "lt300_rate_2024": L[2024], "lt300_rate_2025": L[2025],
    "lt300_rate_1998_2025_pct": pct(L[1998], L[2025]), "lt300_rate_2017_2025_pct": pct(L[2017], L[2025]),
    "fatal_rate_1998": F[1998], "fatal_rate_2002": F[2002], "fatal_rate_2010": F[2010],
    "fatal_rate_2015": F[2015], "fatal_rate_2024": F[2024], "fatal_rate_2025": F[2025],
    "fatal_rate_1998_2025_pct": pct(F[1998], F[2025]), "fatal_rate_2002_2025_pct": pct(F[2002], F[2025]),
    "fatal_rate_2010_2025_pct": pct(F[2010], F[2025]), "fatal_rate_2015_2025_pct": pct(F[2015], F[2025]),
    "deaths_1998": int(D[1998]), "deaths_2001": int(D[2001]), "deaths_2002": int(D[2002]),
    "deaths_2016": int(D[2016]), "deaths_2017": int(D[2017]), "deaths_2018": int(D[2018]),
    "deaths_2024": int(D[2024]), "deaths_2025": int(D[2025]),
    "deaths_1998_2025_pct": pct(D[1998], D[2025]), "deaths_2024_2025_pct": pct(D[2024], D[2025]),
    "deaths_2016_2017_pct": pct(D[2016], D[2017]), "deaths_2017_2018_pct": pct(D[2017], D[2018]),
    "disease_1998": int(Q[1998]), "disease_2000": int(Q[2000]), "disease_2003": int(Q[2003]),
    "disease_2010": int(Q[2010]), "disease_2017": int(Q[2017]), "disease_2020": int(Q[2020]),
    "disease_2021": int(Q[2021]), "disease_2024": int(Q[2024]), "disease_2025": int(Q[2025]),
    "disease_1998_2025_pct": pct(Q[1998], Q[2025]), "disease_2017_2025_pct": pct(Q[2017], Q[2025]),
    "disease_2024_2025_pct": pct(Q[2024], Q[2025]), "disease_2020_2021_pct": pct(Q[2020], Q[2021]),
    "disease_1998_to_2000_x": round(Q[2000] / Q[1998], 2),
    "deaths_per_disease_1998": round(D[1998] / Q[1998], 3), "deaths_per_disease_2025": round(D[2025] / Q[2025], 4),
    "disease_share_2025": round(Q[2025] / 147130 * 100, 2),
    "disease_share_2024": round(Q[2024] / 142771 * 100, 2),
}

# 2002 break: official YoY cell is "-" for deaths / fatal rate despite levels existing
breaks = {
    "yoy_missing_cells": {labels[r]: [y for y in years if table[r][y] is None] for r in ["6", "8"]},
    "fatal_rate_2001_to_2002_pct": pct(F[2001], F[2002]),
    "deaths_2001_to_2002_pct": pct(D[2001], D[2002]),
}

# official printed YoY vs computed from rounded levels
mismatch = []
for row_vals, yoy_vals, rname in [(R, RY, "rate"), (L, LY, "lt300_rate"), (F, FY, "fatal_rate"), (D, DY, "deaths"), (Q, QY, "disease")]:
    for y in range(1999, 2026):
        printed = yoy_vals[y]
        if printed is None:
            mismatch.append({"series": rname, "year": y, "printed": None,
                             "computed": pct(row_vals[y - 1], row_vals[y]) if row_vals[y - 1] else None,
                             "note": "printed '-' (official break)"})
            continue
        comp = pct(row_vals[y - 1], row_vals[y])
        if abs(comp - printed) > 0.2:
            mismatch.append({"series": rname, "year": y, "printed": printed, "computed": comp})
print("yoy mismatches >0.2:", len(mismatch), mismatch[:12])
summary["yoy_printed_vs_computed_mismatch_gt_0.2"] = len(mismatch)
summary["yoy_mismatch_records"] = mismatch

# ---------------- 2025 annual report ----------------
ann = json.load(open(os.path.join(BASE, "stage1_kr_annual2025.json"), encoding="utf-8"))
V = ann["values"]
ind = ann["industry_rows"]
size = ann["size_rows"]
def f(x):
    return float(str(x).replace(",", ""))

a25 = {}
a25["v2025"] = {k: V[k] for k in V}
a25["rate_recomputed_2025"] = round(f(ind["전체"]["재해자수_2025"]) / f(ind["전체"]["가입자수_2025"]) * 100, 4)
a25["rate_recomputed_2024"] = round(f(ind["전체"]["재해자수_2024"]) / f(ind["전체"]["가입자수_2024"]) * 100, 4)
a25["fatal_rate_recomputed_2025"] = round(872 / 22754436 * 10000, 4)
a25["fatal_rate_recomputed_2024"] = round(827 / 21420560 * 10000, 4)
a25["accident_rate_recomputed_2025"] = round(113305 / 22754436 * 100, 4)
a25["accident_rate_recomputed_2024"] = round(115773 / 21420560 * 100, 4)
a25["disease_rate_recomputed_2025"] = round(33825 / 22754436 * 100, 4)
a25["disease_rate_recomputed_2024"] = round(26998 / 21420560 * 100, 4)

# counterfactual + decomposition
d_rate = (147130 / 21420560 * 100)
a25["rate_2025_if_denominator_2024"] = round(d_rate, 4)
a25["rate_2025_denominator_effect_pct_vs_2024"] = round((d_rate / 0.6665 - 1) * 100, 2)
a25["victims_ratio"] = 147130 / 142771
a25["denominator_ratio"] = 22754436 / 21420560
a25["rate_ratio"] = a25["victims_ratio"] / a25["denominator_ratio"]
a25["log_decomposition"] = {
    "victims_effect_pct": round((a25["victims_ratio"] - 1) * 100, 2),
    "denominator_effect_pct": round((1 / a25["denominator_ratio"] - 1) * 100, 2),
    "net_rate_change_pct": round((a25["rate_ratio"] - 1) * 100, 2),
}

# 300-person threshold recomputation from size table
lt300_2025_v = sum(f(size[k]["재해자수_2025"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt300_2025_w = sum(f(size[k]["가입자수_2025"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt300_2024_v = sum(f(size[k]["재해자수_2024"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
lt300_2024_w = sum(f(size[k]["가입자수_2024"]) for k in ["5인미만", "5인~49인", "50인~99인", "100인~299인"])
ge300_2025_v = f(size["300인~999인"]["재해자수_2025"]) + f(size["1,000인이상"]["재해자수_2025"])
ge300_2025_w = f(size["300인~999인"]["가입자수_2025"]) + f(size["1,000인이상"]["가입자수_2025"])
ge300_2024_v = f(size["300인~999인"]["재해자수_2024"]) + f(size["1,000인이상"]["재해자수_2024"])
ge300_2024_w = f(size["300인~999인"]["가입자수_2024"]) + f(size["1,000인이상"]["가입자수_2024"])
a25["lt300_recomputed"] = {
    "victims_2025": int(lt300_2025_v), "workers_2025": int(lt300_2025_w), "rate_2025": round(lt300_2025_v / lt300_2025_w * 100, 4),
    "victims_2024": int(lt300_2024_v), "workers_2024": int(lt300_2024_w), "rate_2024": round(lt300_2024_v / lt300_2024_w * 100, 4),
    "indicator_table_2025": L[2025], "indicator_table_2024": L[2024],
}
a25["ge300_recomputed"] = {
    "victims_2025": int(ge300_2025_v), "workers_2025": int(ge300_2025_w), "rate_2025": round(ge300_2025_v / ge300_2025_w * 100, 4),
    "victims_2024": int(ge300_2024_v), "workers_2024": int(ge300_2024_w), "rate_2024": round(ge300_2024_v / ge300_2024_w * 100, 4),
}
ind_sub = {k: v for k, v in ind.items() if k != "전체"}
size_sub = {k: v for k, v in size.items() if k != "전체"}
a25["size_sum_checks"] = {
    "victims_2025_sum": int(sum(f(v["재해자수_2025"]) for v in ind_sub.values())),
    "victims_2024_sum": int(sum(f(v["재해자수_2024"]) for v in ind_sub.values())),
    "deaths_2025_sum": int(sum(f(v["사망자수_2025"]) for v in ind_sub.values())),
    "deaths_2024_sum": int(sum(f(v["사망자수_2024"]) for v in ind_sub.values())),
    "workers_2025_industry_sum": int(sum(f(v["가입자수_2025"]) for v in ind_sub.values())),
    "workers_2025_size_sum": int(sum(f(v["가입자수_2025"]) for v in size_sub.values())),
    "workers_2025_total": int(f(ind["전체"]["가입자수_2025"])),
    "workers_2025_industry_gap": int(f(ind["전체"]["가입자수_2025"]) - sum(f(v["가입자수_2025"]) for v in ind_sub.values())),
    "workers_2025_size_gap": int(f(ind["전체"]["가입자수_2025"]) - sum(f(v["가입자수_2025"]) for v in size_sub.values())),
    "workers_gap_share_pct": round((f(ind["전체"]["가입자수_2025"]) - sum(f(v["가입자수_2025"]) for v in ind_sub.values())) / f(ind["전체"]["가입자수_2025"]) * 100, 2),
    "workers_2024_industry_sum": int(sum(f(v["가입자수_2024"]) for v in ind_sub.values())),
    "workers_2024_total": int(f(ind["전체"]["가입자수_2024"])),
    "workers_2024_gap": int(f(ind["전체"]["가입자수_2024"]) - sum(f(v["가입자수_2024"]) for v in ind_sub.values())),
    "victims_by_size_2025_sum": int(sum(f(v["재해자수_2025"]) for v in size_sub.values())),
    "victims_by_size_2024_sum": int(sum(f(v["재해자수_2024"]) for v in size_sub.values())),
    "deaths_by_size_2025_sum": int(sum(f(v.get("사망자수_2025", "0")) for v in size_sub.values())),
    "deaths_by_size_2024_sum": int(sum(f(v.get("사망자수_2024", "0")) for v in size_sub.values())),
    "deaths_total_2025": int(V["사망자수_2025"]),
    "deaths_total_2024": int(V["사망자수_2024"]),
}
a25["industry_key"] = {k: ind[k] for k in ["전체", "광업", "제조업", "건설업", "운수창고통신업", "기타의사업"]}
a25["size_rows_present"] = list(size)
a25["industry_rows_present"] = list(ind)

# ---------------- 2026 Q2/Q3 ----------------
q = json.load(open(os.path.join(BASE, "stage1_kr_quarterly2026.json"), encoding="utf-8"))
def n(x):
    return float(str(x).replace(",", ""))
q2, q3 = q["q2"], q["q3"]
a26 = {
    "q2": {k: q2[k] for k in q2 if k != "first_1200"},
    "q3": {k: q3[k] for k in q3 if k != "first_1200"},
    "q2_q3_change": {
        "rate_pp": round(n(q3["재해율"]) - n(q2["재해율"]), 2),
        "victims_added": int(n(q3["재해자수"]) - n(q2["재해자수"])),
        "deaths_added": int(n(q3["사망자수"]) - n(q2["사망자수"])),
        "accident_deaths_added": int(n(q3["사고사망자수"]) - n(q2["사고사망자수"])),
        "disease_added": int(n(q3["질병재해자수"]) - n(q2["질병재해자수"])),
    },
    "page_narrative": {
        "재해율": 0.32, "lt300재해율": 0.35, "사고사망만인율": 0.17,
        "사망자수": 1049, "사고사망자수": 409, "질병재해자수": 20419,
        "matches_q2": True, "matches_q3": False,
    },
}

analysis = {
    "generated_at": "2026-12-29",
    "candidate": "round-027 candidate 2 (P1): Korea e-나라지표 1514 산업재해 현황 1998-2025 measurement audit",
    "source_table": {"rows": len(rows), "years": [years[0], years[-1]], "year_count": len(years),
                     "labels": labels, "cells": sum(len(table[r]) for r in table)},
    "summary": summary,
    "breaks": breaks,
    "annual2025": a25,
    "quarterly2026": a26,
    "series": {"years": years, "rate": R, "rate_yoy": RY, "lt300_rate": L, "lt300_yoy": LY,
               "fatal_rate": F, "fatal_yoy": FY, "deaths": D, "deaths_yoy": DY, "disease": Q, "disease_yoy": QY},
    "industry_rows": ind,
    "size_rows": size,
}
out = os.path.join(BASE, "stage1_kr_analysis.json")
open(out, "w", encoding="utf-8").write(json.dumps(analysis, ensure_ascii=False, indent=2))
print(json.dumps({"summary_subset": {k: summary[k] for k in ["rate_1998_2025_pct", "lt300_rate_1998_2025_pct", "fatal_rate_1998_2025_pct", "deaths_1998_2025_pct", "disease_1998_2025_pct", "deaths_2024_2025_pct", "disease_2024_2025_pct", "disease_share_2025"]},
                  "breaks": breaks, "a25_rates": {k: a25[k] for k in ["rate_recomputed_2025", "rate_recomputed_2024", "fatal_rate_recomputed_2025", "fatal_rate_recomputed_2024", "rate_2025_if_denominator_2024", "log_decomposition", "lt300_recomputed", "ge300_recomputed", "size_sum_checks"]},
                  "q": a26}, ensure_ascii=False, indent=1))
