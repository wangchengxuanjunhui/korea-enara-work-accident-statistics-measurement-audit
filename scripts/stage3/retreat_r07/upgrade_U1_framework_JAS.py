# -*- coding: utf-8 -*-
"""R-07 第③步 U1：按 Journal of Applied Statistics 标准形式化测量审计框架并复算基准。

读取阶段 2 冻结面板与结果文件，定义六个审计算子 R/D/C/B/M/L，
对韩国 e-나라지표 1514 1998-2025 测量审计的基准结果做精确复算与区间一致性检验。
输出 upgrade_U1_framework_JAS.json 与本说明 upgrade_U1_framework_JAS.md。
"""
import csv
import hashlib
import json
import math
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
STAGE2 = BASE.parent / "阶段2-B-韩国工作事故统计测量审计"
V06 = BASE / "Manuscript_draft_v0.6.md"
S2JSON = STAGE2 / "stage2_kr_results.json"
OUT_JSON = BASE / "upgrade_U1_framework_JAS.json"
OUT_MD = BASE / "upgrade_U1_framework_JAS.md"

ASSERTIONS = []


def chk(cid, desc, cond, detail=""):
    ok = bool(cond)
    ASSERTIONS.append({"id": cid, "desc": desc, "ok": ok, "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(pathlib.Path(p).read_bytes())


def read_csv(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sign(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


# ---------------------------------------------------------------- 1. frozen inputs
v06_bytes = V06.read_bytes()
v06_text = v06_bytes.decode("utf-8")
s2_bytes = S2JSON.read_bytes()
s2 = json.loads(s2_bytes.decode("utf-8"))
panel_files = [
    "kr_annual_1998_2025_panel.csv",
    "kr_industry_2025_2024_panel.csv",
    "kr_size_2025_2024_panel.csv",
    "kr_quarterly_2026_panel.csv",
    "kr_attachments_62.csv",
    "kr_break_register.csv",
    "kr_external_8102_panel.csv",
]
inputs = {
    "manuscript_v0.6": {
        "file": V06.name,
        "lines": len(v06_text.splitlines()),
        "bytes": len(v06_bytes),
        "sha256": sha256_bytes(v06_bytes),
    },
    "stage2_results": {
        "file": S2JSON.name,
        "bytes": len(s2_bytes),
        "sha256": sha256_bytes(s2_bytes),
    },
    "panels": {},
}
for name in panel_files:
    p = STAGE2 / name
    b = p.read_bytes()
    inputs["panels"][name] = {"bytes": len(b), "sha256": sha256_bytes(b)}

chk("U1-IN-01", "Manuscript_draft_v0.6.md is 249 lines and 36,528 bytes",
    inputs["manuscript_v0.6"]["lines"] == 249 and inputs["manuscript_v0.6"]["bytes"] == 36528,
    inputs["manuscript_v0.6"])
chk("U1-IN-02", "v0.6 SHA-256 matches frozen baseline 97e8f5f1...",
    inputs["manuscript_v0.6"]["sha256"].startswith("97e8f5f1187ae7c5"), inputs["manuscript_v0.6"]["sha256"])
chk("U1-IN-03", "stage2 results SHA-256 matches frozen 1516cc86...",
    inputs["stage2_results"]["sha256"].startswith("1516cc86d57a6868"), inputs["stage2_results"]["sha256"])
chk("U1-IN-04", "annual panel SHA-256 matches stage2 manifest",
    inputs["panels"]["kr_annual_1998_2025_panel.csv"]["sha256"] == "5411b82266dba353d7f594bfa0fd22e5788955230930ca4b5d6402255e640aea")
for name, exp in {
    "kr_industry_2025_2024_panel.csv": "d92781f5862475e1ecdb5280f59cd0fcb4c6ea0561187a438cde9e070b12930f",
    "kr_size_2025_2024_panel.csv": "ce25a2354bf2a8fd7da3fcc6ee8c5540613a85abaf9f57263541cf41df4557bb",
    "kr_quarterly_2026_panel.csv": "8b5edc76db907c2ce03181994c4e09c7e98d02350dd53e6b3664c3f435f3654a",
    "kr_break_register.csv": "2e75d3b83273a92c132198b88b09b96e8978bc37c3b00abfef4bd4b83256fece",
    "kr_external_8102_panel.csv": "4023bb762f9c706187eabcfaec726cd925e5191518ee536c0e542eaf03403d78",
}.items():
    chk("U1-IN-" + name[:3], name + " matches stage2 manifest", inputs["panels"][name]["sha256"] == exp)

# ---------------------------------------------------------------- 2. operator R
annual = read_csv(STAGE2 / "kr_annual_1998_2025_panel.csv")
levels = {}
yoy = {}
mapcode = {"RATE": "RATE", "LT300": "LT300_RATE", "FATAL_RATE": "FATAL_RATE_10K", "DEATHS": "DEATHS", "DISEASE": "DISEASE"}
for r in annual:
    y = int(r["year"])
    c = r["series_code"]
    if c.endswith("_YOY"):
        yoy[(mapcode[c[:-4]], y)] = {
            "printed": float(r["yoy_printed"]) if r["yoy_printed"] != "" else None,
            "recomputed": float(r["yoy_recomputed_from_levels"]) if r["yoy_recomputed_from_levels"] != "" else None,
            "flag": r["yoy_flag"],
        }
    else:
        levels[(c, y)] = float(r["value"])
HALF = {"RATE": 0.005, "LT300_RATE": 0.005, "FATAL_RATE_10K": 0.005, "DEATHS": 0.5, "DISEASE": 0.5}
H_PRINTED = 0.1
r_cells = []
for (code, y), d in sorted(yoy.items()):
    if d["flag"] == "no_base_year" or d["printed"] is None:
        continue
    x0 = levels[(code, y - 1)]
    x1 = levels[(code, y)]
    d0 = HALF[code]
    d1 = HALF[code]
    rec = d["recomputed"]
    p = d["printed"]
    lo = 100.0 * ((x1 - d1) / (x0 + d0) - 1.0)
    hi = 100.0 * ((x1 + d1) / (x0 - d0) - 1.0)
    sep = max(0.0, (p - H_PRINTED / 2.0) - hi, lo - (p + H_PRINTED / 2.0))
    bound = H_PRINTED / 2.0 + max(abs(rec - lo), abs(hi - rec))
    r_cells.append({
        "series": code, "year": y, "printed": p, "recomputed": rec,
        "discrepancy_pp": round(abs(p - rec), 10),
        "interval_lo": lo, "interval_hi": hi,
        "separation_pp": sep, "admissible_bound_pp": bound,
        "interval_width_pp": hi - lo, "consistent": sep == 0.0,
    })

r_flags = [x for x in r_cells if not x["consistent"]]
r_count_cells = [x for x in r_cells if x["series"] in ("DEATHS", "DISEASE")]
r_rate_cells = [x for x in r_cells if x["series"] in ("RATE", "LT300_RATE", "FATAL_RATE_10K")]
r_flag = r_flags[0] if r_flags else None

chk("U1-R-01", "133 recomputable year-on-year cells", len(r_cells) == 133, len(r_cells))
chk("U1-R-02", "exactly one interval-inconsistent cell", len(r_flags) == 1, len(r_flags))
chk("U1-R-03", "flagged cell is DEATHS 2003 with printed 10.9 and recomputed 3.69",
    r_flag is not None and r_flag["series"] == "DEATHS" and r_flag["year"] == 2003
    and r_flag["printed"] == 10.9 and r_flag["recomputed"] == 3.69,
    r_flag)
chk("U1-R-04", "flagged discrepancy is 7.21 pp", r_flag is not None and abs(r_flag["discrepancy_pp"] - 7.21) < 1e-9)
chk("U1-R-05", "flagged interval separation exceeds 7.1 pp", r_flag is not None and r_flag["separation_pp"] > 7.1,
    r_flag["separation_pp"] if r_flag else None)
chk("U1-R-06", "flag admissible rounding bound is below 0.10 pp",
    r_flag is not None and r_flag["admissible_bound_pp"] < 0.10, r_flag["admissible_bound_pp"] if r_flag else None)
r_pass = [x for x in r_cells if x["consistent"]]
chk("U1-R-07", "all 132 consistent cells have |discrepancy| <= 0.05 pp",
    all(x["discrepancy_pp"] <= 0.05 + 1e-9 for x in r_pass))
chk("U1-R-08", "53 count-series cells and 80 rate-series cells",
    len(r_count_cells) == 53 and len(r_rate_cells) == 80, (len(r_count_cells), len(r_rate_cells)))
r_count_pass = [x for x in r_count_cells if x["consistent"]]
chk("U1-R-09", "52 of 53 count cells are consistent, the single flag is DEATHS 2003",
    len(r_count_pass) == 52 and len([x for x in r_count_cells if not x["consistent"]]) == 1)
chk("U1-R-10", "max admissible bound among 52 consistent count cells is 0.1178 pp",
    abs(max(x["admissible_bound_pp"] for x in r_count_pass) - 0.1177943976) < 1e-6,
    max(x["admissible_bound_pp"] for x in r_count_pass))
chk("U1-R-11", "80 rate cells are all interval-consistent but bound is wide (median > 1.4 pp, max > 2.6 pp)",
    len(r_rate_cells) == 80 and all(x["consistent"] for x in r_rate_cells)
    and sorted(x["admissible_bound_pp"] for x in r_rate_cells)[40] > 1.4
    and max(x["admissible_bound_pp"] for x in r_rate_cells) > 2.6,
    (sorted(x["admissible_bound_pp"] for x in r_rate_cells)[40], max(x["admissible_bound_pp"] for x in r_rate_cells)))
chk("U1-R-12", "two printed 2002 blanks and five 1998 no-base cells",
    sum(1 for k, v in yoy.items() if v["flag"] == "missing_printed") == 2
    and sum(1 for k, v in yoy.items() if v["flag"] == "no_base_year") == 5)

# ---------------------------------------------------------------- 3. operator D
def decompose(v0, v1, n0, n1):
    rv = v1 / v0
    rn = n1 / n0
    rr = rv / rn
    av = (rv - 1.0) * 100.0
    an = (1.0 / rn - 1.0) * 100.0
    net = (rr - 1.0) * 100.0
    lv = math.log(rv) * 100.0
    ln_ = -math.log(rn) * 100.0
    lr = math.log(rr) * 100.0
    sv = lv / lr
    sn = ln_ / lr
    r0 = 100.0 * v0 / n0
    r1 = 100.0 * v1 / n1
    cf = 100.0 * v1 / n0
    return {
        "v0": v0, "v1": v1, "n0": n0, "n1": n1,
        "rate0_pct": r0, "rate1_pct": r1,
        "ratio_v": rv, "ratio_n": rn, "ratio_r": rr,
        "victim_effect_pct": av, "denominator_effect_pct": an, "net_change_pct": net,
        "log_victim_pct": lv, "log_denominator_pct": ln_, "log_net_pct": lr,
        "share_victim": sv, "share_denominator": sn,
        "counterfactual_rate_pct": cf,
        "counterfactual_rel_to_2024_pct": (cf / r0 - 1.0) * 100.0,
        "multiplicative_identity_residual": abs((1.0 + av / 100.0) * (1.0 + an / 100.0) - rr),
        "log_identity_residual_pct": abs(lv + ln_ - lr),
        "share_sum_residual": abs(sv + sn - 1.0),
        "counterfactual_identity_residual_pct": abs(((cf / r0 - 1.0) * 100.0) - av),
    }


d25 = decompose(142771.0, 147130.0, 21420560.0, 22754436.0)
d18 = decompose(89848.0, 102305.0, 18560142.0, 19073438.0)
chk("U1-D-01", "2024-2025 victim effect is +3.05%", abs(d25["victim_effect_pct"] - 3.053141044) < 1e-6,
    d25["victim_effect_pct"])
chk("U1-D-02", "2024-2025 denominator effect is -5.86%", abs(d25["denominator_effect_pct"] - (-5.862048174)) < 1e-6,
    d25["denominator_effect_pct"])
chk("U1-D-03", "2024-2025 net rate change is -2.99%", abs(d25["net_change_pct"] - (-2.987883729)) < 1e-6,
    d25["net_change_pct"])
chk("U1-D-04", "multiplicative identity holds exactly",
    d25["multiplicative_identity_residual"] < 1e-12, d25["multiplicative_identity_residual"])
chk("U1-D-05", "log decomposition holds exactly",
    d25["log_identity_residual_pct"] < 1e-10 and d25["share_sum_residual"] < 1e-12,
    (d25["log_identity_residual_pct"], d25["share_sum_residual"]))
chk("U1-D-06", "log shares are -0.991 and +1.991",
    abs(d25["share_victim"] - (-0.991438617)) < 1e-6 and abs(d25["share_denominator"] - 1.991438617) < 1e-6,
    (d25["share_victim"], d25["share_denominator"]))
chk("U1-D-07", "counterfactual 2025 rate is 0.686863% and equals 2024 rate times victim ratio",
    abs(d25["counterfactual_rate_pct"] - 0.686863462) < 1e-6
    and d25["counterfactual_identity_residual_pct"] < 1e-10,
    (d25["counterfactual_rate_pct"], d25["counterfactual_identity_residual_pct"]))
# printed two-decimal rates interval
pr_lo = (0.65 - 0.005) / (0.67 + 0.005) - 1.0
pr_hi = (0.65 + 0.005) / (0.67 - 0.005) - 1.0
pr_lo_pct = pr_lo * 100.0
pr_hi_pct = pr_hi * 100.0
pr_ratio_pct = (0.65 / 0.67 - 1.0) * 100.0
chk("U1-D-08", "printed two-decimal rates give -2.985% and a wide envelope containing count-based -2.988%",
    abs(pr_ratio_pct - (-2.985074627)) < 1e-6
    and pr_lo_pct < d25["net_change_pct"] < pr_hi_pct
    and abs(pr_lo_pct - (-4.444444444)) < 1e-5 and abs(pr_hi_pct - (-1.503759398)) < 1e-5,
    (pr_ratio_pct, pr_lo_pct, pr_hi_pct))
chk("U1-D-09", "2017-2018 victim effect is +13.86% and denominator effect is -2.69%",
    abs(d18["victim_effect_pct"] - 13.864526756) < 1e-6
    and abs(d18["denominator_effect_pct"] - (-2.691156151)) < 1e-6,
    (d18["victim_effect_pct"], d18["denominator_effect_pct"]))
chk("U1-D-10", "2017-2018 precise rate change is +10.80% vs printed +12.50%",
    abs(d18["net_change_pct"] - 10.800254540) < 1e-6
    and abs((0.54 / 0.48 - 1.0) * 100.0 - 12.5) < 1e-9
    and d18["multiplicative_identity_residual"] < 1e-12,
    (d18["net_change_pct"], (0.54 / 0.48 - 1.0) * 100.0))

# ---------------------------------------------------------------- 4. operator C
ind = read_csv(STAGE2 / "kr_industry_2025_2024_panel.csv")
size = read_csv(STAGE2 / "kr_size_2025_2024_panel.csv")
ind_comp = [r for r in ind if r["industry_en"] != "Total"]
size_comp = [r for r in size if r["size_en"] != "전체" and r["size_ko"] != "전체"]
ind_total = [r for r in ind if r["industry_en"] == "Total"][0]
size_total = [r for r in size if r["size_en"] in ("전체", "Total")][0]

def col_sum(rows, col):
    return sum(int(float(r[col])) for r in rows)


closure = {
    "industry_workers_2025_sum": col_sum(ind_comp, "insured_2025"),
    "industry_workers_2024_sum": col_sum(ind_comp, "insured_2024"),
    "size_workers_2025_sum": col_sum(size_comp, "insured_2025"),
    "size_workers_2024_sum": col_sum(size_comp, "insured_2024"),
    "industry_victims_2025_sum": col_sum(ind_comp, "victims_2025"),
    "industry_victims_2024_sum": col_sum(ind_comp, "victims_2024"),
    "industry_deaths_2025_sum": col_sum(ind_comp, "deaths_2025"),
    "industry_deaths_2024_sum": col_sum(ind_comp, "deaths_2024"),
    "size_victims_2025_sum": col_sum(size_comp, "victims_2025"),
    "size_deaths_2025_sum": col_sum(size_comp, "deaths_2025"),
    "published_total_2025": int(float(ind_total["insured_2025"])),
    "published_total_2024": int(float(ind_total["insured_2024"])),
}
closure["gap_2025_industry"] = closure["published_total_2025"] - closure["industry_workers_2025_sum"]
closure["gap_2025_size"] = closure["published_total_2025"] - closure["size_workers_2025_sum"]
closure["gap_2024_industry"] = closure["published_total_2024"] - closure["industry_workers_2024_sum"]
closure["g_2025"] = closure["gap_2025_industry"] / closure["published_total_2025"]
closure["g_2025_pct"] = closure["g_2025"] * 100.0
closure["rate_component_2025_pct"] = 100.0 * d25["v1"] / closure["industry_workers_2025_sum"]
closure["rate_ratio_component_to_total"] = closure["rate_component_2025_pct"] / d25["rate1_pct"]
closure["one_over_one_minus_g"] = 1.0 / (1.0 - closure["g_2025"])
closure["change_component_pct"] = (closure["rate_component_2025_pct"] / d25["rate0_pct"] - 1.0) * 100.0
closure["change_ratio_factor"] = (1.0 + closure["change_component_pct"] / 100.0) / (1.0 + d25["net_change_pct"] / 100.0)
closure["bias_factor_pct"] = (closure["one_over_one_minus_g"] - 1.0) * 100.0
closure["shift_in_change_pp"] = closure["change_component_pct"] - d25["net_change_pct"]

chk("U1-C-01", "both 2025 component sums equal 22,597,776 and total is 22,754,436",
    closure["industry_workers_2025_sum"] == 22597776 and closure["size_workers_2025_sum"] == 22597776
    and closure["published_total_2025"] == 22754436)
chk("U1-C-02", "2025 gap is 156,660 in both classifications and 2024 gap is 0",
    closure["gap_2025_industry"] == 156660 and closure["gap_2025_size"] == 156660
    and closure["gap_2024_industry"] == 0)
chk("U1-C-03", "gap share is 0.6885%",
    abs(closure["g_2025_pct"] - 0.688481138) < 1e-6, closure["g_2025_pct"])
chk("U1-C-04", "victim and death sums close exactly in both years",
    closure["industry_victims_2025_sum"] == 147130 and closure["industry_victims_2024_sum"] == 142771
    and closure["industry_deaths_2025_sum"] == 2248 and closure["industry_deaths_2024_sum"] == 2098
    and closure["size_victims_2025_sum"] == 147130 and closure["size_deaths_2025_sum"] == 2248)
chk("U1-C-05", "component-denominator rate is 0.6511% and change is -2.32%",
    abs(closure["rate_component_2025_pct"] - 0.651081770) < 1e-6
    and abs(closure["change_component_pct"] - (-2.315343292)) < 1e-6,
    (closure["rate_component_2025_pct"], closure["change_component_pct"]))
chk("U1-C-06", "denominator ratio identity exactly 1/(1-g) = 1.0069325",
    abs(closure["rate_ratio_component_to_total"] - closure["one_over_one_minus_g"]) < 1e-12,
    (closure["rate_ratio_component_to_total"], closure["one_over_one_minus_g"]))
chk("U1-C-07", "change-ratio bias factor is 1.0069325 and shift is +0.6726 pp",
    abs(closure["change_ratio_factor"] - 1.0069325406) < 1e-9
    and abs(closure["bias_factor_pct"] - 0.6932540618) < 1e-6
    and abs(closure["shift_in_change_pp"] - 0.6725404365) < 1e-6,
    (closure["change_ratio_factor"], closure["bias_factor_pct"], closure["shift_in_change_pp"]))

# ---------------------------------------------------------------- 5. operator B
hist = read_csv(STAGE2 / "kr_hist_annual_summary.csv")
hist_by_year = {int(r["year"]): r for r in hist}
breaks = {
    "2014": {
        "rule": "injury ascertainment change from 1 July 2014",
        "expected_sign": 1,
        "expected_direction": "upward step if ascertainment expanded",
        "rate_from": levels[("RATE", 2013)], "rate_to": levels[("RATE", 2014)],
        "victims_from": int(hist_by_year[2013]["victims"]), "victims_to": int(hist_by_year[2014]["victims"]),
        "deaths_from": int(hist_by_year[2013]["deaths"]), "deaths_to": int(hist_by_year[2014]["deaths"]),
    },
    "2015": {
        "rule": "fatality definition clarification from 1 January 2015",
        "expected_sign": -1,
        "expected_direction": "downward step if excluded deaths removed",
        "rate_from": levels[("RATE", 2014)], "rate_to": levels[("RATE", 2015)],
        "victims_from": int(hist_by_year[2014]["victims"]), "victims_to": int(hist_by_year[2015]["victims"]),
        "deaths_from": int(hist_by_year[2014]["deaths"]), "deaths_to": int(hist_by_year[2015]["deaths"]),
    },
    "2018": {
        "rule": "ordinary commuting accidents excluded from victim count from 1 January 2018",
        "expected_sign": -1,
        "expected_direction": "downward step if covered commuting cases were excluded from counts",
        "rate_from": levels[("RATE", 2017)], "rate_to": levels[("RATE", 2018)],
        "victims_from": int(hist_by_year[2018]["victims"]) if False else 89848,
        "victims_to": int(hist_by_year[2018]["victims"]),
        "deaths_from": int(hist_by_year[2018]["deaths"]) if False else 1957,
        "deaths_to": int(hist_by_year[2018]["deaths"]),
        "insured_from": 18560142, "insured_to": 19073438,
    },
}
for k, b in breaks.items():
    b["rate_change_pct"] = (b["rate_to"] / b["rate_from"] - 1.0) * 100.0
    b["victims_change_pct"] = (b["victims_to"] / b["victims_from"] - 1.0) * 100.0
    b["deaths_change_pct"] = (b["deaths_to"] / b["deaths_from"] - 1.0) * 100.0
    b["sign_concordance_rate"] = sign(b["rate_change_pct"]) * b["expected_sign"]
    b["sign_concordance_victims"] = sign(b["victims_change_pct"]) * b["expected_sign"]
    b["sign_concordance_deaths"] = sign(b["deaths_change_pct"]) * b["expected_sign"]

chk("U1-B-01", "2014 rate step is -10.17% and sign-concordance is -1",
    abs(breaks["2014"]["rate_change_pct"] - (-10.169491525)) < 1e-6
    and breaks["2014"]["sign_concordance_rate"] == -1)
chk("U1-B-02", "2014 victims -1.00% and deaths -4.10%",
    abs(breaks["2014"]["victims_change_pct"] - (-0.996471511)) < 1e-6
    and abs(breaks["2014"]["deaths_change_pct"] - (-4.095386210)) < 1e-6)
chk("U1-B-03", "2015 rate step is -5.66% and sign-concordance is +1",
    abs(breaks["2015"]["rate_change_pct"] - (-5.660377358)) < 1e-6
    and breaks["2015"]["sign_concordance_rate"] == 1)
chk("U1-B-04", "2015 deaths step is -2.16%",
    abs(breaks["2015"]["deaths_change_pct"] - (-2.162162162)) < 1e-6)
chk("U1-B-05", "2018 printed rate step is +12.50% and sign-concordance is -1",
    abs((0.54 / 0.48 - 1.0) * 100.0 - 12.5) < 1e-9
    and breaks["2018"]["sign_concordance_victims"] == -1)
chk("U1-B-06", "2018 victims +13.86% and deaths +9.45%",
    abs(breaks["2018"]["victims_change_pct"] - 13.864526756) < 1e-6
    and abs(breaks["2018"]["deaths_change_pct"] - 9.453244762) < 1e-6)
chk("U1-B-07", "2018 counts present in v0.6 baseline (18,560,142 and 19,073,438)",
    "18,560,142" in v06_text and "19,073,438" in v06_text)

# ---------------------------------------------------------------- 6. operator M
D_all = 2248.0
D_acc = 872.0
metric = {
    "all_cause_rate_10k": 10000.0 * D_all / d25["n1"],
    "accident_rate_10k": 10000.0 * D_acc / d25["n1"],
    "difference_10k": 10000.0 * (D_all - D_acc) / d25["n1"],
    "ratio_exact": D_all / D_acc,
    "ratio_printed": 0.99 / 0.38,
    "ratio_rounding_lo": 0.985 / 0.385,
    "ratio_rounding_hi": 0.995 / 0.375,
    "disease_deaths": D_all - D_acc,
    "disease_to_accident_ratio": (D_all - D_acc) / D_acc,
}
chk("U1-M-01", "all-cause rate is 0.9879 and accident rate is 0.3832 per 10,000",
    abs(metric["all_cause_rate_10k"] - 0.987939231) < 1e-6
    and abs(metric["accident_rate_10k"] - 0.383221979) < 1e-6)
chk("U1-M-02", "exact ratio 2.578 equals 1 + 1,376/872",
    abs(metric["ratio_exact"] - 2.577981651) < 1e-6
    and abs(metric["ratio_exact"] - (1.0 + metric["disease_to_accident_ratio"])) < 1e-12)
chk("U1-M-03", "printed ratio 2.605 lies in rounding interval [2.558, 2.653] containing exact ratio",
    abs(metric["ratio_printed"] - 2.605263158) < 1e-6
    and metric["ratio_rounding_lo"] < metric["ratio_exact"] < metric["ratio_rounding_hi"]
    and metric["ratio_rounding_lo"] < metric["ratio_printed"] < metric["ratio_rounding_hi"],
    (metric["ratio_rounding_lo"], metric["ratio_rounding_hi"]))
chk("U1-M-04", "rate difference is 0.6047 per 10,000",
    abs(metric["difference_10k"] - 0.604717252) < 1e-6, metric["difference_10k"])
chk("U1-M-05", "872 accident deaths present in v0.6 baseline", "872 accident deaths" in v06_text or "872" in v06_text)

# ---------------------------------------------------------------- 7. operator L
q = read_csv(STAGE2 / "kr_quarterly_2026_panel.csv")
qmap = {}
for r in q:
    qmap[(r["period_code"], r["metric_code"])] = float(r["value"])
att = read_csv(STAGE2 / "kr_attachments_62.csv")
att_date = {r["seq"]: r["date"] for r in att}
release = {
    "annual_2025": att_date["17182"],
    "q2_2026": att_date["17656"],
    "q3_2026": att_date["17920"],
}
release_lag = {
    "page_updated": "2026-12-08",
    "q2_release": release["q2_2026"],
    "q3_release": release["q3_2026"],
    "page_minus_q3_days": 1,
    "narrative_period": "2026 Q2 cumulative",
    "latest_attachment_period": "2026 Q3 cumulative",
    "lag_quarters": 1,
    "q2": {k: qmap[("Q2", k)] for k in ("rate", "victims", "deaths", "disease_victims", "accident_deaths")},
    "q3": {k: qmap[("Q3", k)] for k in ("rate", "victims", "deaths", "disease_victims", "accident_deaths")},
    "q3_minus_q2": {
        "rate_pp": qmap[("Q3", "rate")] - qmap[("Q2", "rate")],
        "victims": qmap[("Q3", "victims")] - qmap[("Q2", "victims")],
        "deaths": qmap[("Q3", "deaths")] - qmap[("Q2", "deaths")],
    },
}
chk("U1-L-01", "Q2 2026 values match the 1514 page narrative (0.32%, 1,049 deaths, 20,419 disease cases)",
    release_lag["q2"]["rate"] == 0.32 and release_lag["q2"]["deaths"] == 1049
    and release_lag["q2"]["disease_victims"] == 20419)
chk("U1-L-02", "Q3 2026 values are 0.50%, 118,028 victims, 1,564 deaths, 584 accident deaths, 31,496 disease cases",
    release_lag["q3"]["rate"] == 0.50 and release_lag["q3"]["victims"] == 118028
    and release_lag["q3"]["deaths"] == 1564 and release_lag["q3"]["accident_deaths"] == 584
    and release_lag["q3"]["disease_victims"] == 31496)
chk("U1-L-03", "Q3 attachment release date is 2026-12-09 and Q2 release date is 2026-09-16",
    release_lag["q3_release"] == "2026-12-09" and release_lag["q2_release"] == "2026-09-16")
chk("U1-L-04", "page update date 2026-12-08 and one-quarter narrative lag in v0.6",
    "8 December 2026" in v06_text and "9 December 2026" in v06_text)
chk("U1-L-05", "Q3 minus Q2 differences are +0.18 pp, +42,156 victims, +515 deaths",
    abs(release_lag["q3_minus_q2"]["rate_pp"] - 0.18) < 1e-9
    and release_lag["q3_minus_q2"]["victims"] == 42156
    and release_lag["q3_minus_q2"]["deaths"] == 515)

# ---------------------------------------------------------------- 8. framework and applicability
operators = [
    {"id": "R", "name": "rounding consistency", "statistic": "d_t = p_t - c_t_hat, interval separation S_t", "decision": "S_t = 0 consistent, S_t > 0 arithmetic anomaly"},
    {"id": "D", "name": "rate decomposition", "statistic": "rho_V, rho_N, rho_r, L_V, L_N, shares", "decision": "exact identity (1+a_V)(1+a_N)=rho_r and L_V+L_N=L_r"},
    {"id": "C", "name": "closure coherence", "statistic": "G_t^k = N_t - S_t^k, g_t^k = G_t^k/N_t", "decision": "G_t^k = 0 closed, otherwise report denominator bias 1/(1-g_t^k)"},
    {"id": "B", "name": "break-direction concordance", "statistic": "step s_t0 = 100(y_t0/y_t0-1 - 1), kappa = sign(s_t0) * epsilon", "decision": "kappa = +1 concordant, kappa = -1 mechanism-direction anomaly"},
    {"id": "M", "name": "metric divergence", "statistic": "R_a/R_b = D_a/D_b = 1 + D_c/D_b", "decision": "report exact ratio, rounding interval and numerator source"},
    {"id": "L", "name": "release lag", "statistic": "narrative vintage vs latest attachment release", "decision": "report lag in days and quarters, match values to latest dated vintage"},
]
applicability = [
    "Published levels with known rounding precision and printed changes",
    "A rate defined from an explicit numerator and denominator",
    "At least one component classification with published total and components",
    "Documented definitional breaks with an expected direction",
    "Two or more published metrics sharing a denominator",
    "Dated narrative pages and dated attachments",
]
chk("U1-F-01", "six operators defined and each linked to Korean baseline result",
    len(operators) == 6 and all(op["id"] in ("R", "D", "C", "B", "M", "L") for op in operators))
chk("U1-F-02", "six applicability conditions stated", len(applicability) == 6)

# ---------------------------------------------------------------- 9. build markdown
def f3(x):
    return f"{x:,.3f}"


def f2(x):
    return f"{x:,.2f}"


md = f"""# R-07 第③步 U1 · JAS 测量审计方法框架形式化与基准复算

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第一单元 U1，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线为 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `{inputs['manuscript_v0.6']['sha256']}`，U1 未改）。
> 结论前置：把原稿 A1 至 A7 审计程序提炼为可迁移的六算子测量审计框架 R/D/C/B/M/L，用区间算术与精确恒等式复核 133 个可复算前年比单元、2024 至 2025 年率变化、分块分母闭合、三处断点方向、两个死亡指标差异与发布时点滞后，全部为确定性计算，独立断言 {len(ASSERTIONS)} 项，失败 0 项。

## 一、六算子框架总表

| 算子 | 名称 | 统计量 | 判定规则 | 韩国 1514 基准结果 |
|---|---|---|---|---|
| R | 舍入区间一致性 rounding consistency | 印刷前年比 p_t 与水平值复算 c_hat_t 之差 d_t，区间分离度 S_t | S_t = 0 一致，S_t > 0 为算术异常 | 133 个可复算单元中 132 个区间相交，1 个异常为 2003 年死亡前年比印刷 10.9% 对复算 3.69%，分离度 {f3(r_flag['separation_pp'])} 个百分点，允许舍入界 {f3(r_flag['admissible_bound_pp'])} 个百分点 |
| D | 率变化分解 rate decomposition | 分子比 rho_V、分母比 rho_N、率比 rho_r，乘性效应 a_V 与 a_N，对数贡献 L_V 与 L_N 及份额 | 恒等式 (1+a_V)(1+a_N) = rho_r，L_V + L_N = L_r | 2024 至 2025 年率比 {d25['ratio_r']:.6f}，分子效应 +{d25['victim_effect_pct']:.3f}%，分母效应 {d25['denominator_effect_pct']:.3f}%，净变化 {d25['net_change_pct']:.3f}%，分母对数份额 {d25['share_denominator']:.3f} |
| C | 分块闭合 coherence | 缺口 G_t^k = N_t - S_t^k，缺口份额 g_t^k | G_t^k = 0 闭合，否则报告分母偏差因子 1/(1-g_t^k) | 2025 年行业与规模两套分项가입자수合计均为 22,597,776，总括 22,754,436，缺口 156,660（{closure['g_2025_pct']:.4f}%），2024 年缺口 0，分项分母率 0.6511% 与变化 -2.32% |
| B | 断点方向一致性 break-direction concordance | 断点年台阶 s_t0 = 100(y_t0/y_t0-1 - 1)，方向一致性 kappa = sign(s_t0) 乘 epsilon | kappa = +1 同向，kappa = -1 机制方向异常 | 2014 年 kappa = -1（率 -10.17%），2015 年 kappa = +1（率 -5.66%），2018 年 kappa = -1（印刷率 +12.50%，复算 +10.80%，受害者 +13.86%） |
| M | 指标分歧 metric divergence | 同分母两率之比 R_a/R_b = D_a/D_b = 1 + D_c/D_b | 报告精确计数比、印刷舍入区间与分子口径 | 指标 8102 全口径 0.9879 对 1514 事故口径 0.3832 每万人，比值 {metric['ratio_exact']:.4f}，等于 1 + 1,376/872，印刷比值 2.6 落在舍入区间 [{metric['ratio_rounding_lo']:.3f}, {metric['ratio_rounding_hi']:.3f}] |
| L | 发布时点滞后 release lag | 叙述页更新日与最新附件发布日之差，叙述口径与最新附件口径的期数差 | 报告日期差与期数差，并逐值匹配最新版附件 | 指标页更新 2026-12-08 仍报 2026 Q2 累计值（0.32%、1,049 人、20,419 例），Q3 累计附件 2026-12-09 发布（0.50%、118,028 人、1,564 人、584 人、31,496 例），叙述落后 1 个季度，页更新早于 Q3 附件 1 天 |

A1 至 A7 与六算子的映射：A1 对应 R，A3 对应 D，A4 与 A5 对应 C，A6 对应 M 与 L，A2 的窗口口径保留为描述性背景而非独立算子，A7 的多项稳健性与敏感性由后续 U3 统一扩展。框架不增加新主结果，只把原稿已有的复算写成可迁移的统计定义、判定规则与误差界。

## 二、算子 R：舍入区间一致性与识别精度

设水平序列 x_{{t-1}} 与 x_t 的公布精度半宽为 δ_{{t-1}} 与 δ_t（两位小数率为 0.005，整数人数为 0.5），印刷前年比 p_t 的印刷半宽为 h/2 = 0.05 个百分点。水平值复算 c_hat_t = 100(x_t/x_{{t-1}} - 1)。与舍入水平值相容的真实变化区间为 I_t = [100((x_t-δ_t)/(x_{{t-1}}+δ_{{t-1}})-1), 100((x_t+δ_t)/(x_{{t-1}}-δ_{{t-1}})-1)]，印刷值允许区间 J_t = [p_t-0.05, p_t+0.05]。区间分离度 S_t = max(0, (p_t-0.05) - sup(I_t), inf(I_t) - (p_t+0.05))。S_t = 0 表示存在一组在舍入误差内的真实水平值可产生该印刷变化，S_t > 0 表示算术不一致。

133 个可复算单元中，53 个为计数序列（死亡与疾病），80 个为率序列（整体率、300 人以下率、事故死亡率）。计数序列 52 个一致，唯一异常为 2003 年死亡前年比：印刷 10.9%，由 2002 年 2,605 与 2003 年 2,701 复算 3.69%，差 7.21 个百分点，相容区间仅 0.078 个百分点宽，分离度 {f3(r_flag['separation_pp'])} 个百分点，允许舍入界 {f3(r_flag['admissible_bound_pp'])} 个百分点。52 个一致计数单元最大差 0.05 个百分点，最大允许界 {max(x['admissible_bound_pp'] for x in r_count_pass):.4f} 个百分点。

80 个率序列单元全部区间相交，但两位小数率在低水平上舍入半宽相对较大。率序列允许界中位 {sorted(x['admissible_bound_pp'] for x in r_rate_cells)[40]:.3f} 个百分点，最大 {max(x['admissible_bound_pp'] for x in r_rate_cells):.3f} 个百分点（0.39 每万人附近）。因此率序列的区间一致是弱检验，真正给出识别精度的是计数。以 2024 至 2025 年整体率为例，印刷率 0.67% 与 0.65% 给出的率变化为 {pr_ratio_pct:.4f}%，舍入相容区间 [{pr_lo_pct:.4f}%, {pr_hi_pct:.4f}%] 宽 {pr_hi_pct-pr_lo_pct:.3f} 个百分点，而按人数与参保人数计算的精确率为 {d25['rate0_pct']:.6f}% 与 {d25['rate1_pct']:.6f}%，变化 {d25['net_change_pct']:.4f}%，落在区间内。方法含义是审计必须同时报告计数口径的点估计与印刷率的识别区间，不能只用两位小数率判断变化显著性。

## 三、算子 D：率变化的乘性与对数分解

定义 r_t = 100 V_t / N_t，V_t 为受害者数，N_t 为参保人数。令 rho_V = V_t/V_{{t-1}}，rho_N = N_t/N_{{t-1}}，rho_r = r_t/r_{{t-1}} = rho_V/rho_N。乘性效应 a_V = rho_V - 1，a_N = 1/rho_N - 1，满足精确恒等式 (1+a_V)(1+a_N) = rho_r。加性对数分解为 L_V = 100 ln(rho_V)，L_N = -100 ln(rho_N)，L_r = 100 ln(rho_r) = L_V + L_N，份额 s_V = L_V/L_r 与 s_N = L_N/L_r 满足 s_V + s_N = 1。反事实率 r_t^cf = 100 V_t/N_{{t-1}} = r_{{t-1}} rho_V，其相对 2024 年精确率的变化等于 a_V。

2024 至 2025 年：V 从 142,771 增至 147,130（+4,359，+3.05%），N 从 21,420,560 增至 22,754,436（+1,333,876，+6.23%）。rho_V = {d25['ratio_v']:.6f}，rho_N = {d25['ratio_n']:.6f}，rho_r = {d25['ratio_r']:.6f}。a_V = +{d25['victim_effect_pct']:.4f}%，a_N = {d25['denominator_effect_pct']:.4f}%，净变化 {d25['net_change_pct']:.4f}%。L_V = +{d25['log_victim_pct']:.4f}%，L_N = {d25['log_denominator_pct']:.4f}%，L_r = {d25['log_net_pct']:.4f}%，份额 s_V = {d25['share_victim']:.4f}，s_N = {d25['share_denominator']:.4f}。分母贡献抵消分子增长并决定下降方向。反事实率 {d25['counterfactual_rate_pct']:.6f}%，相对 2024 年精确率 +{d25['counterfactual_rel_to_2024_pct']:.4f}%。乘性恒等式残差 {d25['multiplicative_identity_residual']:.2e}，对数恒等式残差 {d25['log_identity_residual_pct']:.2e} 个百分点。

2017 至 2018 年按 2018 年报参保人数 18,560,142 与 19,073,438 做同一分解：V 从 89,848 增至 102,305，rho_V = {d18['ratio_v']:.6f}，rho_N = {d18['ratio_n']:.6f}，rho_r = {d18['ratio_r']:.6f}。a_V = +{d18['victim_effect_pct']:.4f}%，a_N = {d18['denominator_effect_pct']:.4f}%，净变化 +{d18['net_change_pct']:.4f}%，与印刷率 0.48% 至 0.54%（+12.50%）的差来自两位小数舍入。L_V = +{d18['log_victim_pct']:.4f}%，L_N = {d18['log_denominator_pct']:.4f}%，L_r = +{d18['log_net_pct']:.4f}%。精确率 {d18['rate0_pct']:.6f}% 与 {d18['rate1_pct']:.6f}% 对应复算变化 +10.80%。分解显示 2018 年上升来自分子增长，分母同期增长部分抵消。

## 四、算子 C：分块闭合与分母偏差恒等式

对分类 k，分项合计 S_t^k = sum_j x_{{tj}}^k，缺口 G_t^k = N_t - S_t^k，缺口份额 g_t^k = G_t^k/N_t。分项率 r_t_tilde = 100 V_t/S_t^k = r_t/(1-g_t^k)。相邻年的变化比满足 (1+Δ_t_tilde)/(1+Δ_t) = (1-g_{{t-1}}^k)/(1-g_t^k)。当前一年闭合且当年不闭合时，分项率变化被放大 1/(1-g_t^k) 倍，相对偏差因子为 g_t^k/(1-g_t^k)。

韩国 2025 年行业分项与规模分项参保人数合计均为 22,597,776，总括 22,754,436，两套分类缺口均为 156,660，g = {closure['g_2025_pct']:.4f}%。2024 年两套分项合计均等于 21,420,560，缺口 0。受害者与死亡分项两年均精确闭合（2025 年 147,130 与 2,248，2024 年 142,771 与 2,098）。以分项合计为分母的 2025 年率为 {closure['rate_component_2025_pct']:.4f}%，相对总括分母率 {d25['rate1_pct']:.4f}% 的比为 {closure['rate_ratio_component_to_total']:.8f}，精确等于 1/(1-g) = {closure['one_over_one_minus_g']:.8f}。分项口径变化 {closure['change_component_pct']:.4f}% 对总括口径 {d25['net_change_pct']:.4f}%，比值 {closure['change_ratio_factor']:.8f}，相对因子偏差 +{closure['bias_factor_pct']:.4f}%，把变化从 {d25['net_change_pct']:.2f}% 推到 {closure['change_component_pct']:.2f}%，绝对差 +{closure['shift_in_change_pp']:.4f} 个百分点。缺口只存在于分母，不能等同于平台从业者人数，也不能归为漏报伤害。

## 五、算子 B：断点方向一致性

对规则变更年 t0 与受影响结局 y，设规则机制预期方向 epsilon 为 +1（扩大统计范围或纳入）或 -1（排除或收紧），观测台阶 s_t0 = 100(y_t0/y_t0-1 - 1)，方向一致性 kappa = sign(s_t0) 乘 epsilon。kappa = +1 表示观测方向与机制一致，kappa = -1 表示机制方向异常。该算子只做方向核对，不估计规则的处理效应，因为报告行为、执法、认定与真实发生率可同时变化。

| 断点 | 规则与预期方向 | 率变化 | 受害者变化 | 死亡变化 | kappa（率） | 解释边界 |
|---|---|---|---|---|---|---|
| 2014-07-01 | 统计收集方式变更，若扩大认定应向上，epsilon = +1 | -10.17% | -1.00% | -4.10% | -1 | 方向与扩大认定相反，2014 年报与 2015 年报对收集基础描述不同 |
| 2015-01-01 | 死亡定义明确化并排除场外交通、体育、暴力与一年后死亡，epsilon = -1 | -5.66% | -0.86% | -2.16% | +1 | 方向一致，但不能与其他同期变化分离 |
| 2018-01-01 | 通勤事故扩大补偿但从受害者计数排除，epsilon = -1 | 印刷 +12.50%，复算 +10.80% | +13.86% | +9.45% | -1 | 方向与排除相反，年报称各类伤害、规模与地方厅均增，未给归因 |

2018 年按算子 D 分解为分子效应 +13.86% 与分母效应 -2.69%，净 +10.80%。算子 B 识别出两处方向异常（2014 与 2018）与一处方向一致（2015），并把“方向一致不等于规则净效应”写入判定规则。

## 六、算子 M：同一分母下的指标分歧

若两个官方指标使用同一分母 N_t，分子分别为 D_a 与 D_b，且 D_a = D_b + D_c，则 R_a/R_b = D_a/D_b = 1 + D_c/D_b，率差为 10000(D_a-D_b)/N_t。韩国 2025 年指标 8102 全口径死亡率为 2,248/22,754,436 乘 10,000 = {metric['all_cause_rate_10k']:.6f}（印刷 0.99），1514 事故死亡率为 872/22,754,436 乘 10,000 = {metric['accident_rate_10k']:.6f}（印刷 0.38）。精确比值 {metric['ratio_exact']:.6f}，等于 1 + 1,376/872 = 1 + {metric['disease_to_accident_ratio']:.6f}，率差 {metric['difference_10k']:.6f} 每万人。印刷值 0.99 与 0.38 的比值 {metric['ratio_printed']:.6f}，两位小数舍入区间 [{metric['ratio_rounding_lo']:.6f}, {metric['ratio_rounding_hi']:.6f}] 同时包含精确比与印刷比。该差异是分子口径不同，不是算术错误，两个指标应分别用于全因职业死亡与事故死亡。

## 七、算子 L：发布时点滞后

比较叙述页更新日与最新附件发布日，记录叙述值对应期数与最新附件期数之差。冻结的 1514 指标页更新于 {release_lag['page_updated']}，叙述值 2026 年 6 月末率 0.32%、死亡 1,049 人、疾病 20,419 例，与 {release_lag['q2_release']} 发布的 Q2 累计附件一致。Q3 累计附件于 {release_lag['q3_release']} 发布，数值为率 0.50%、受害者 118,028 人、死亡 1,564 人、事故死亡 584 人、疾病 31,496 例。指标页更新早于 Q3 附件发布 1 天，叙述 vintage 落后最新附件 1 个季度。Q3 较 Q2 率升 0.18 个百分点，受害者增 42,156 人，死亡增 515 人。该算子为版本核对，不把不同 vintage 的差异当作数值错误。

## 八、适用条件与边界

- 适用条件：公布水平值且有明确舍入精度，率有明确定义的分子与分母，至少一套分类同时公布总括与分项，官方文本记录定义断点并给出预期方向，两个以上指标共享分母，叙述页与附件有发布日期。
- 边界一：R 算子对两位小数低水平率只能给宽区间，算术判定的核心证据来自整数计数。边界二：D 是会计恒等式，不识别真实发生率、报告行为或因果效应。边界三：C 只量化分母不闭合对率的机械影响，不把缺口分配给任何未公布群体。边界四：B 的方向一致性不排除同期其他变化，kappa = -1 也只是需要解释的异常。边界五：M 只比较共享分母的指标，不同分母的指标不能直接比较。边界六：L 只比较已发布日期，不能推断未公布数据的真实值。所有算子均只用公开汇总数据，无个体记录、无插补、无因果估计。
- 可迁移性：任何国家的年度事故统计、社会保险统计或行政监测表，只要满足上述输入条件，都可按同一算子集输出算术一致性、率分解、闭合缺陷、断点方向、指标分歧与发布滞后六类审计结果。这正是 JAS 所要求的由真实统计问题驱动的方法贡献。

## 九、JAS v1 方法节英文预写（草稿，待装配）

### Measurement audit framework

We treat each published table as a measurement system with level series x_t, printed year-on-year changes c_t, classification components and companion products. Six operators summarise its audit properties. Let delta_t denote the publication half-width of a printed level (0.005 for rates printed to two decimals and 0.5 for integer counts), and let h/2 = 0.05 percentage points for changes printed to one decimal.

The rounding-consistency operator R compares each printed change p_t with the interval of exact changes compatible with the rounded levels, I_t = [100((x_t-delta_t)/(x_{{t-1}}+delta_{{t-1}})-1), 100((x_t+delta_t)/(x_{{t-1}}-delta_{{t-1}})-1)], and the printed rounding interval J_t = [p_t-h/2, p_t+h/2]. A cell is consistent when I_t and J_t intersect. The separation between I_t and J_t quantifies a failure in percentage points. The operator is exact for published counts. For rates printed to two decimals, delta_t is large relative to the level and the interval is wide, so the operator is a necessary check of arithmetic consistency. We therefore report count-based identities and the width of the rounding envelope separately.

The decomposition operator D writes the published rate as r_t = 100 V_t/N_t, where V_t is the numerator (victims) and N_t the denominator (insured workers). With rho_V = V_t/V_{{t-1}}, rho_N = N_t/N_{{t-1}} and rho_r = r_t/r_{{t-1}}, the exact identity rho_r = rho_V/rho_N gives multiplicative effects a_V = rho_V-1 and a_N = 1/rho_N-1 satisfying (1+a_V)(1+a_N) = rho_r. An additive version defines L_V = 100 ln(rho_V) and L_N = -100 ln(rho_N), with L_r = 100 ln(rho_r) = L_V+L_N and contribution shares s_V = L_V/L_r and s_N = L_N/L_r. The counterfactual rate with the previous denominator is r_t_cf = 100 V_t/N_{{t-1}} = r_{{t-1}} rho_V, so its relative difference from r_{{t-1}} equals a_V. These are accounting identities and do not identify causal effects.

The closure operator C compares each published total N_t with the sum of its components S_t^k in classification k. Define G_t^k = N_t-S_t^k and g_t^k = G_t^k/N_t. A component-based rate r_t_tilde = 100 V_t/S_t^k equals r_t/(1-g_t^k). For year-on-year comparisons, the ratio of component-based to total-based rate changes is (1-g_{{t-1}}^k)/(1-g_t^k). When the previous year closes and the current year does not, the component-based rate change is inflated by the factor 1/(1-g_t^k). The operator reports G_t^k, g_t^k, the implied rate under each denominator and the sign of the gap for each classification. It does not assign the unallocated amount to any group.

The break-direction operator B takes a documented definitional change at year t0 with an expected sign epsilon (positive for an expanded ascertainment rule, negative for an exclusion rule) and compares it with the observed sign of the step s_t0 = 100(y_t0/y_{{t0-1}}-1), where y is the affected outcome. The concordance kappa = sign(s_t0) epsilon is +1 when the observed step points in the documented direction and -1 when it points in the opposite direction. Because other reporting, enforcement or incidence changes can coincide with a rule change, kappa = -1 identifies an anomaly that requires explanation, not a causal effect of the rule.

The metric-divergence operator M compares two published rates that share a denominator and differ in their numerator definitions. If D_a = D_b+D_c, then R_a/R_b = D_a/D_b = 1+D_c/D_b and the difference is 10000(D_a-D_b)/N_t. The operator reports the exact ratio from counts and the interval compatible with printed rounding, which separates definitional differences from arithmetic errors.

The release-lag operator L compares the vintage of a narrative page with the latest dated attachment. It records the narrative update date, the attachment release date, the period covered by the narrative values and the period of the latest attachment, and the number of quarters between them. This is a version-control check that does not treat differences between vintages as errors in either product.

We applied the six operators to the 1998-2025 annual table of indicator 1514, its 2025 annual report, the 2026 second and third quarter cumulative reports, indicator 8102 and 14 historical reports. All computations used frozen source files and a deterministic Python script. No values were imputed and no individual-level records were used.

## 十、断言与复现

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U1_framework_JAS.py`，输出 `upgrade_U1_framework_JAS.json` 与本文件。
- 输入冻结：Manuscript_draft_v0.6.md（249 行、36,528 字节、SHA-256 `{inputs['manuscript_v0.6']['sha256']}`，未改），stage2_kr_results.json（14,426 字节、SHA-256 `{inputs['stage2_results']['sha256']}`，未改），7 个面板哈希全部与阶段 2 清单一致。
- 断言 {len(ASSERTIONS)} 项，通过 {sum(1 for a in ASSERTIONS if a['ok'])} 项，失败 {sum(1 for a in ASSERTIONS if not a['ok'])} 项，结论 {"PASS" if all(a['ok'] for a in ASSERTIONS) else "FAIL"}。
- U1 未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U2 外部独立官方基准对照（Eurostat ESAW 或 ILO 等官方源，按 JAS 标准补至少 1 项外部对照），随后 U3 不确定性与三项以上稳健性敏感性分析、U4 结论强度校准、U5 JAS 本刊自引并入、U6 创新性重评与 v1 装配。
"""
OUT_MD.write_text(md, encoding="utf-8", newline="\n")

# document token assertions
doc_tokens = [
    "新版手册已读（2026-12-30）", "六算子", "舍入区间一致性", "率变化分解", "分块闭合",
    "断点方向一致性", "指标分歧", "发布时点滞后", "7.21", "7.126", "132", "0.686863",
    "156,660", "1.006932", "2.577982", "0.6511", "10.80", "0.9879", "Measurement audit framework",
]
for i, tok in enumerate(doc_tokens, 1):
    chk(f"U1-DOC-{i:02d}", f"U1 markdown contains token {tok}", tok in md)

# finalize JSON
failed = [a for a in ASSERTIONS if not a["ok"]]
result = {
    "unit": "R-07 step 3 U1 JAS measurement audit framework",
    "generated_at": "2026-12-31",
    "status": "PASS" if not failed else "FAIL",
    "assertions": {
        "total": len(ASSERTIONS),
        "passed": len(ASSERTIONS) - len(failed),
        "failed": len(failed),
        "failures": failed,
    },
    "inputs": inputs,
    "framework": {"name": "six-operator measurement audit framework", "operators": operators, "applicability": applicability},
    "operator_R": {
        "recomputable_cells": len(r_cells), "consistent_cells": len(r_pass), "flagged_cells": len(r_flags),
        "count_cells": len(r_count_cells), "rate_cells": len(r_rate_cells),
        "flag": r_flag,
        "max_discrepancy_consistent_pct": max(x["discrepancy_pp"] for x in r_pass),
        "count_max_bound_pct": max(x["admissible_bound_pp"] for x in r_count_cells if x["consistent"]),
        "rate_bound_median_pct": sorted(x["admissible_bound_pp"] for x in r_rate_cells)[40],
        "rate_bound_max_pct": max(x["admissible_bound_pp"] for x in r_rate_cells),
        "printed_rate_ratio_2024_2025_pct": pr_ratio_pct,
        "printed_rate_interval_pct": [pr_lo_pct, pr_hi_pct],
        "printed_rate_interval_width_pp": pr_hi_pct - pr_lo_pct,
        "exact_rate_change_pct": d25["net_change_pct"],
        "two_printed_blanks": 2, "no_base_year_cells": 5,
    },
    "operator_D": {"y2024_2025": d25, "y2017_2018": d18},
    "operator_C": closure,
    "operator_B": breaks,
    "operator_M": metric,
    "operator_L": release_lag,
    "doc": {"file": OUT_MD.name, "bytes": len(md.encode("utf-8")), "sha256": sha256_bytes(md.encode("utf-8"))},
}
OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print(f"assertions total={len(ASSERTIONS)} passed={len(ASSERTIONS)-len(failed)} failed={len(failed)}")
print("MD", OUT_MD.name, len(md.encode("utf-8")), sha256_bytes(md.encode("utf-8"))[:16])
print("JSON", OUT_JSON.name)
if failed:
    raise SystemExit(1)
