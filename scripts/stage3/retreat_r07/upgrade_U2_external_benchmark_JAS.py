# -*- coding: utf-8 -*-
"""R-07 step 3 U2: external official benchmark for the Korea work accident measurement audit (JAS).

Inputs (frozen):
  - 阶段2 面板 kr_annual_1998_2025_panel.csv and stage2_kr_results.json
  - ILOSTAT Korea filtered bulk files in ilostat/ (ADM-IR fatal series, LFS employment)
Outputs:
  - upgrade_U2_external_benchmark_JAS.json (computed values + assertion log)
  - upgrade_U2_external_benchmark_JAS.md (human-readable record, JAS English draft)
"""
import csv
import hashlib
import json
import math
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
PIPE = BASE.parent
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
ILO = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "ilostat"
OUT_JSON = BASE / "upgrade_U2_external_benchmark_JAS.json"
OUT_MD = BASE / "upgrade_U2_external_benchmark_JAS.md"
V06 = BASE / "Manuscript_draft_v0.6.md"
PANEL = STAGE2 / "kr_annual_1998_2025_panel.csv"
S2JSON = STAGE2 / "stage2_kr_results.json"
MANIFEST = ILO / "ilostat_r07_manifest.json"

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


def read_ilo(iid, sex="Total", c1="Migrant status: Total"):
    p = ILO / f"{iid}_KOR.csv"
    out = {}
    meta = {}
    with open(p, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("sex.label") != sex:
                continue
            if c1 is not None and row.get("classif1.label") != c1:
                continue
            t = row.get("time", "").strip()
            if not t.isdigit():
                continue
            out[int(t)] = float(row["obs_value"])
            meta[int(t)] = row
    return out, meta


def read_panel(code):
    out = {}
    with open(PANEL, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["series_code"] == code:
                out[int(row["year"])] = float(row["value"])
    return out


# ---------------------------------------------------------------- 1. frozen inputs
v06_b = V06.read_bytes()
s2_b = S2JSON.read_bytes()
panel_b = PANEL.read_bytes()
s2 = json.loads(s2_b.decode("utf-8"))
av = s2["annual2025"]
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

inputs = {
    "manuscript_v0.6": {"file": V06.name, "bytes": len(v06_b), "sha256": sha256_bytes(v06_b)},
    "stage2_results": {"file": S2JSON.name, "bytes": len(s2_b), "sha256": sha256_bytes(s2_b)},
    "annual_panel": {"file": PANEL.name, "bytes": len(panel_b), "sha256": sha256_bytes(panel_b)},
    "ilostat_manifest": {"file": MANIFEST.name, "bytes": MANIFEST.stat().st_size, "sha256": sha256_file(MANIFEST)},
    "ilostat_files": {},
}
for iid, rec in manifest["files"].items():
    p = ILO / rec["file"]
    h = sha256_file(p)
    inputs["ilostat_files"][iid] = {"file": rec["file"], "bytes": p.stat().st_size, "sha256": h, "url": rec["url"]}
    chk("IN-" + iid[:10], "ilostat " + iid + " frozen hash matches manifest", h == rec["sha256"] and p.stat().st_size == rec["bytes"])

chk("IN-V06", "v0.6 unchanged", inputs["manuscript_v0.6"]["sha256"].startswith("97e8f5f1187ae7c5") and len(v06_b) == 36528)
chk("IN-S2", "stage2 results unchanged", inputs["stage2_results"]["sha256"].startswith("1516cc86d57a6868") and len(s2_b) == 14426)
chk("IN-PANEL", "annual panel unchanged", inputs["annual_panel"]["sha256"].startswith("5411b82266dba353"))

# ---------------------------------------------------------------- 2. read series
rt, rt_meta = read_ilo("INJ_FATL_SEX_MIG_RT_A")
nb, nb_meta = read_ilo("INJ_FATL_SEX_MIG_NB_A")
wk, wk_meta = read_ilo("INJ_WORK_SEX_MIG_NB_A")
emp, emp_meta = read_ilo("EMP_TEMP_SEX_AGE_NB_A", c1="Age (Youth, adults): 15+")
nftl_rt, _ = read_ilo("INJ_NFTL_SEX_MIG_RT_A")
nftl_nb, _ = read_ilo("INJ_NFTL_SEX_MIG_NB_A")
fatal_10k = read_panel("FATAL_RATE_10K")
rate_panel = read_panel("RATE")

# sources and metadata
src_labels_fatal = sorted(set(m["source.label"] for m in rt_meta.values()))
src_labels_emp = sorted(set(m["source.label"] for m in emp_meta.values()))
chk("SRC-1", "ILOSTAT fatal series source is ADM-IR", src_labels_fatal == ["ADM-IR - Occupational Accidents and Injuries Records"], src_labels_fatal)
chk("SRC-2", "ILOSTAT employment source is LFS Economically Active Population Survey",
    src_labels_emp == ["LFS - Economically Active Population Survey"], src_labels_emp)
chk("SRC-3", "2025 ILOSTAT note states insured persons and end of year",
    "Reference group coverage: Insured persons" in rt_meta[2025]["note_source.label"]
    and "Data reference period: End of the year" in rt_meta[2025]["note_source.label"], rt_meta[2025]["note_source.label"])

# ---------------------------------------------------------------- 3. benchmark 1: ILOSTAT fatal series vs 1514 fatal rate row
TOL = 0.05
cmp_rows = []
consistent_years = []
mismatch_years = []
for y in range(1999, 2026):
    d = rt[y] - fatal_10k[y] * 10.0
    ok = abs(d) <= TOL + 1e-9
    cmp_rows.append({"year": y, "fatal_10k_1514": fatal_10k[y], "x10": round(fatal_10k[y] * 10, 2),
                     "ilostat_rate": rt[y], "diff_per_100k": round(d, 4), "within_rounding": ok})
    (consistent_years if ok else mismatch_years).append(y)

chk("B1-1", "1998 missing in ILOSTAT, comparison covers 1999-2025 27 years", 1998 not in rt and len(cmp_rows) == 27, len(cmp_rows))
chk("B1-2", "19 of 27 years within 0.05 per 100000 rounding tolerance", len(consistent_years) == 19, consistent_years)
chk("B1-3", "all consistent years are 2007-2025", consistent_years == list(range(2007, 2026)), consistent_years)
chk("B1-4", "all mismatching years are 1999-2006", mismatch_years == list(range(1999, 2007)), mismatch_years)
max_mis = max(cmp_rows, key=lambda r: abs(r["diff_per_100k"]) if not r["within_rounding"] else -1)
chk("B1-5", "largest mismatch is 2001 -2.43 per 100000",
    max_mis["year"] == 2001 and abs(abs(max_mis["diff_per_100k"]) - 2.43) < 1e-9, max_mis)
min_mis = min(abs(r["diff_per_100k"]) for r in cmp_rows if not r["within_rounding"])
chk("B1-6", "smallest mismatch exceeds 0.62 per 100000", min_mis > 0.62 - 1e-9, min_mis)

# anchors 2024/2025 and earlier worker/report matches
chk("B1-7", "2024 ILOSTAT 3.86 vs printed 3.90 and recomputed 3.861",
    rt[2024] == 3.86 and fatal_10k[2024] == 0.39 and abs(av["fatal_rate_recomputed_2024"] - 0.3861) < 1e-9)
chk("B1-8", "2025 ILOSTAT 3.83 vs printed 3.80 and recomputed 3.832",
    rt[2025] == 3.83 and fatal_10k[2025] == 0.38 and abs(av["fatal_rate_recomputed_2025"] - 0.3832) < 1e-9)
chk("B1-9", "ILOSTAT fatal cases 2024=827 and 2025=872 match 2025 annual report",
    nb[2024] == 827 and nb[2025] == 872 and av["selected_values"]["사고사망자수_2025"] == 872)
chk("B1-10", "ILOSTAT worker 2025 22,754.436 thousand equals published total 22,754,436",
    abs(wk[2025] * 1000 - av["selected_values"]["가입자수_2025"]) < 1e-6 and wk[2025] == 22754.436)
chk("B1-11", "ILOSTAT worker 2024 21,420.560 thousand equals published total 21,420,560",
    abs(wk[2024] * 1000 - av["selected_values"]["가입자수_2024"]) < 1e-6 and wk[2024] == 21420.56)
chk("B1-12", "ILOSTAT worker 2017 18,560.142 matches annual report 18,560,142", abs(wk[2017] * 1000 - 18560142) < 1e-6)
chk("B1-13", "ILOSTAT worker 2002 10,571.279 matches 2002 report 10,571,279", abs(wk[2002] * 1000 - 10571279) < 1e-6)

# published ILOSTAT rate vs cases/workers recomputation (24 years with worker data)
rate_resid = []
for y in sorted(set(rt) & set(wk) & set(nb)):
    if 1999 <= y <= 2025:
        calc = nb[y] / (wk[y] * 1000.0) * 100000.0
        rate_resid.append({"year": y, "printed": rt[y], "recomputed": round(calc, 6), "resid": round(rt[y] - calc, 6)})
max_res = max(abs(r["resid"]) for r in rate_resid)
chk("B1-14", "ILOSTAT rate equals cases/workers within 0.005 for all 24 worker years", len(rate_resid) == 24 and max_res <= 0.005 + 1e-9, max_res)
missing_wk = sorted(set(range(1999, 2026)) - set(wk))
chk("B1-15", "ILOSTAT worker series missing 2018-2020 three years", missing_wk == [2018, 2019, 2020], missing_wk)

# non-fatal availability
nftl_years = sorted(set(nftl_rt) | set(nftl_nb))
chk("B1-16", "non-fatal indicators have Korea data only 1977-1993", nftl_years == list(range(1977, 1994)), nftl_years)
chk("B1-17", "no non-fatal Korea observations 1998-2025", all(y not in nftl_rt and y not in nftl_nb for y in range(1998, 2026)))

# ---------------------------------------------------------------- 4. benchmark 2: LFS employment denominator coverage
coverage = {}
for y in sorted(set(wk) & set(emp)):
    if 1999 <= y <= 2025:
        coverage[y] = wk[y] / emp[y] * 100.0
chk("B2-1", "coverage computed for 24 years", len(coverage) == 24 and 2018 not in coverage and 2019 not in coverage and 2020 not in coverage, len(coverage))
chk("B2-2", "coverage 1999 36.67", abs(coverage[1999] - 36.6722) < 1e-4)
chk("B2-3", "coverage 2017 69.08", abs(coverage[2017] - 69.0794) < 1e-4)
chk("B2-4", "coverage 2024 74.65", abs(coverage[2024] - 74.6485) < 1e-4)
chk("B2-5", "coverage 2025 78.79", abs(coverage[2025] - 78.7869) < 1e-4)
chk("B2-6", "coverage rises 42.11 pp 1999-2025", abs((coverage[2025] - coverage[1999]) - 42.1147) < 1e-3)
chk("B2-7", "coverage rises 9.71 pp 2017-2025", abs((coverage[2025] - coverage[2017]) - 9.7075) < 1e-3)
chk("B2-8", "coverage rises 4.14 pp 2024-2025", abs((coverage[2025] - coverage[2024]) - 4.1384) < 1e-3)

ins_2425 = (wk[2025] / wk[2024] - 1) * 100.0
emp_2425 = (emp[2025] / emp[2024] - 1) * 100.0
cov_g_2425 = (coverage[2025] / coverage[2024] - 1) * 100.0
chk("B2-9", "insured growth 2024-2025 6.23%", abs(ins_2425 - 6.2271) < 1e-3, ins_2425)
chk("B2-10", "LFS employment growth 2024-2025 0.65%", abs(emp_2425 - 0.6474) < 1e-3, emp_2425)
chk("B2-11", "multiplicative identity (1+ins)=(1+emp)(1+cov) within 1e-12",
    abs((wk[2025] / wk[2024]) - (emp[2025] / emp[2024]) * (coverage[2025] / coverage[2024])) < 1e-12)
chk("B2-12", "coverage-ratio growth 5.54%", abs(cov_g_2425 - 5.5438) < 1e-3, cov_g_2425)

log_ins = math.log(wk[2025] / wk[2024]) * 100
log_emp = math.log(emp[2025] / emp[2024]) * 100
log_cov = math.log(coverage[2025] / coverage[2024]) * 100
chk("B2-13", "log decomposition residual < 1e-12", abs(log_ins - log_emp - log_cov) < 1e-12)
chk("B2-14", "log shares: employment 0.65 pp of 6.04 log growth, coverage 5.40 pp",
    abs(log_emp - 0.6453) < 1e-3 and abs(log_cov - 5.3956) < 1e-3, (log_emp, log_cov))

implied = emp[2025] * coverage[2024] / 100.0
excess = wk[2025] - implied
chk("B2-15", "implied 2025 insured at 2024 coverage 21,559.241 thousand", abs(implied - 21559.2406) < 1e-3, implied)
chk("B2-16", "excess insured 1,195.195 thousand (+5.54%)", abs(excess - 1195.1954) < 1e-3 and abs((wk[2025] / implied - 1) * 100 - 5.5438) < 1e-3)

# 1999-2025 and 2017-2025 growth splits
ins_9925 = (wk[2025] / wk[1999] - 1) * 100.0
emp_9925 = (emp[2025] / emp[1999] - 1) * 100.0
ins_1725 = (wk[2025] / wk[2017] - 1) * 100.0
emp_1725 = (emp[2025] / emp[2017] - 1) * 100.0
chk("B2-17", "1999-2025 insured +205.79% vs LFS employed +42.33%", abs(ins_9925 - 205.79) < 0.01 and abs(emp_9925 - 42.33) < 0.01, (ins_9925, emp_9925))
chk("B2-18", "2017-2025 insured +22.60% vs LFS employed +7.49%", abs(ins_1725 - 22.60) < 0.01 and abs(emp_1725 - 7.49) < 0.01, (ins_1725, emp_1725))

# ---------------------------------------------------------------- 5. alternative LFS-denominator rates
v24 = av["selected_values"]["재해자수_2024"]
v25 = av["selected_values"]["재해자수_2025"]
ins24 = av["selected_values"]["가입자수_2024"]
ins25 = av["selected_values"]["가입자수_2025"]
r_off_24 = v24 / ins24 * 100.0
r_off_25 = v25 / ins25 * 100.0
r_lfs_24 = v24 / (emp[2024] * 1000.0) * 100.0
r_lfs_25 = v25 / (emp[2025] * 1000.0) * 100.0
chg_off = (r_off_25 / r_off_24 - 1) * 100.0
chg_lfs = (r_lfs_25 / r_lfs_24 - 1) * 100.0
chk("B3-1", "official injury rate 2024 0.6665% and 2025 0.6466%", abs(r_off_24 - 0.6665) < 1e-4 and abs(r_off_25 - 0.6466) < 1e-4, (r_off_24, r_off_25))
chk("B3-2", "official change -2.99%", abs(chg_off + 2.9879) < 0.01, chg_off)
chk("B3-3", "LFS injury rate 2024 0.4975% and 2025 0.5094%", abs(r_lfs_24 - 0.497543) < 1e-5 and abs(r_lfs_25 - 0.509435) < 1e-5, (r_lfs_24, r_lfs_25))
chk("B3-4", "LFS injury rate change +2.39% and sign reversal vs official", abs(chg_lfs - 2.3902) < 0.01 and chg_lfs > 0 > chg_off, chg_lfs)
chk("B3-5", "gap between changes 5.38 pp", abs((chg_lfs - chg_off) - 5.3781) < 0.01, chg_lfs - chg_off)
chk("B3-6", "victims +3.05% equals LFS rate growth 2.39% times employment growth 0.65%",
    abs((r_lfs_25 / r_lfs_24) - (v25 / v24) / (emp[2025] / emp[2024])) < 1e-12)

f_off_24 = nb[2024] / (wk[2024] * 1000.0) * 100000.0
f_off_25 = nb[2025] / (wk[2025] * 1000.0) * 100000.0
f_lfs_24 = nb[2024] / (emp[2024] * 1000.0) * 100000.0
f_lfs_25 = nb[2025] / (emp[2025] * 1000.0) * 100000.0
fchg_printed = (rt[2025] / rt[2024] - 1) * 100.0
fchg_exact = (f_off_25 / f_off_24 - 1) * 100.0
fchg_lfs = (f_lfs_25 / f_lfs_24 - 1) * 100.0
chk("B3-7", "printed ILOSTAT fatal rate change -0.78%", abs(fchg_printed + 0.7772) < 1e-3, fchg_printed)
chk("B3-8", "exact fatal rate 2024 3.8608 and 2025 3.8322 per 100000", abs(f_off_24 - 3.86078) < 1e-4 and abs(f_off_25 - 3.83225) < 1e-4, (f_off_24, f_off_25))
chk("B3-9", "LFS fatal rate 2024 2.8820 and 2025 3.0193 per 100000", abs(f_lfs_24 - 2.882014) < 1e-5 and abs(f_lfs_25 - 3.019287) < 1e-5, (f_lfs_24, f_lfs_25))
chk("B3-10", "LFS fatal rate change +4.76% and sign reversal vs official -0.78%",
    abs(fchg_lfs - 4.7631) < 0.01 and fchg_lfs > 0 > fchg_printed, fchg_lfs)

# long-run and windows
def fatal_lfs(y):
    return nb[y] / (emp[y] * 1000.0) * 100000.0

lr_il = (rt[2025] / rt[1999] - 1) * 100.0
lr_lfs = (fatal_lfs(2025) / fatal_lfs(1999) - 1) * 100.0
w17_il = (rt[2025] / rt[2017] - 1) * 100.0
w17_lfs = (fatal_lfs(2025) / fatal_lfs(2017) - 1) * 100.0
w21_il = (rt[2025] / rt[2021] - 1) * 100.0
w21_lfs = (fatal_lfs(2025) / fatal_lfs(2021) - 1) * 100.0
chk("B4-1", "1999-2025 official -79.82% vs LFS -56.61%", abs(lr_il + 79.8209) < 0.01 and abs(lr_lfs + 56.6117) < 0.01, (lr_il, lr_lfs))
chk("B4-2", "1999-2025 gap 23.21 pp", abs((lr_lfs - lr_il) - 23.2092) < 0.01, lr_lfs - lr_il)
chk("B4-3", "2017-2025 official -26.20% vs LFS -15.85%", abs(w17_il + 26.2042) < 0.01 and abs(w17_lfs + 15.8488) < 0.01, (w17_il, w17_lfs))
chk("B4-4", "2017-2025 gap 10.36 pp", abs((w17_lfs - w17_il) - 10.3555) < 0.01, w17_lfs - w17_il)
chk("B4-5", "2021-2025 official -10.30% vs LFS -0.09%", abs(w21_il + 10.30) < 0.01 and abs(w21_lfs + 0.084) < 0.01, (w21_il, w21_lfs))

# identity: official / LFS rate = employed / insured
ident = []
for y in sorted(coverage):
    ratio_off_lfs = (nb[y] / (wk[y] * 1000.0)) / (nb[y] / (emp[y] * 1000.0))
    ratio_emp_ins = emp[y] / wk[y]
    ident.append({"year": y, "ratio_off_lfs": ratio_off_lfs, "emp_over_ins": ratio_emp_ins, "resid": abs(ratio_off_lfs - ratio_emp_ins)})
chk("B5-1", "identity official/LFS rate = employed/insured exact within 1e-12 for 24 years",
    len(ident) == 24 and max(r["resid"] for r in ident) < 1e-12)
chk("B5-2", "2025 rate ratio 1.269247 and 1/coverage 1.269247",
    abs(emp[2025] / wk[2025] - 1.2692466647) < 1e-9 and abs(100 / coverage[2025] - 1.2692466647) < 1e-9)
chk("B5-3", "2025 rate level ratio printed 3.83/3.0193=1.2685 vs exact 1.2692 within rounding",
    abs(rt[2025] / f_lfs_25 - 1.268511) < 1e-4)
chk("B6-1", "ILOSTAT 2025 worker uses total-table denominator 22,754,436 not component sum 22,597,776",
    abs(wk[2025] * 1000 - s2["annual2025"]["closure"]["workers_2025_total"]) < 1e-6
    and s2["annual2025"]["closure"]["workers_2025_gap_industry"] == 156660)

# ---------------------------------------------------------------- 6. build JSON
computed = {
    "unit": "R-07 step 3 U2 external official benchmark (JAS)",
    "generated_at": "2026-12-31",
    "status": "PASS" if all(a["ok"] for a in ASSERTIONS) else "FAIL",
    "assertions": {
        "total": len(ASSERTIONS),
        "passed": sum(1 for a in ASSERTIONS if a["ok"]),
        "failed": sum(1 for a in ASSERTIONS if not a["ok"]),
        "log": ASSERTIONS,
    },
    "inputs": inputs,
    "sources": {
        "ilostat_fatal": src_labels_fatal,
        "ilostat_employment": src_labels_emp,
        "ilostat_note_2025": rt_meta[2025]["note_source.label"],
        "ilostat_note_employment_2025": emp_meta[2025]["note_source.label"],
        "retrieved_date": "2026-12-31",
    },
    "benchmark1_ilostat_vs_1514": {
        "tolerance_per_100000": TOL,
        "comparison_years": len(cmp_rows),
        "consistent_years": consistent_years,
        "mismatch_years": mismatch_years,
        "max_abs_mismatch": max_mis,
        "rows": cmp_rows,
        "rate_vs_recomputed": {"years": len(rate_resid), "max_abs_resid": max_res, "rows": rate_resid},
        "missing_worker_years": missing_wk,
        "nonfatal_korea_years": nftl_years,
        "anchors": {
            "2024_2025_fatal_printed": [fatal_10k[2024], fatal_10k[2025]],
            "2024_2025_ilostat_rate": [rt[2024], rt[2025]],
            "2024_2025_ilostat_cases": [nb[2024], nb[2025]],
            "2024_2025_ilostat_workers_thousands": [wk[2024], wk[2025]],
            "2017_workers_thousands": wk[2017],
            "2002_workers_thousands": wk[2002],
        },
    },
    "benchmark2_lfs_denominator": {
        "coverage_pct": {str(y): round(v, 4) for y, v in coverage.items()},
        "growth": {
            "insured_2024_2025_pct": ins_2425,
            "employment_2024_2025_pct": emp_2425,
            "coverage_ratio_2024_2025_pct": cov_g_2425,
            "log_insured": log_ins,
            "log_employment": log_emp,
            "log_coverage": log_cov,
            "insured_1999_2025_pct": ins_9925,
            "employment_1999_2025_pct": emp_9925,
            "insured_2017_2025_pct": ins_1725,
            "employment_2017_2025_pct": emp_1725,
        },
        "implied_2025_insured_thousands": implied,
        "excess_insured_thousands": excess,
        "excess_pct": (wk[2025] / implied - 1) * 100.0,
    },
    "alternative_rates": {
        "injury_rate": {
            "official_2024": r_off_24, "official_2025": r_off_25, "official_change_pct": chg_off,
            "lfs_2024": r_lfs_24, "lfs_2025": r_lfs_25, "lfs_change_pct": chg_lfs,
            "change_gap_pp": chg_lfs - chg_off,
        },
        "fatal_rate_per_100000": {
            "ilostat_printed_2024": rt[2024], "ilostat_printed_2025": rt[2025], "ilostat_printed_change_pct": fchg_printed,
            "official_exact_2024": f_off_24, "official_exact_2025": f_off_25, "official_exact_change_pct": fchg_exact,
            "lfs_2024": f_lfs_24, "lfs_2025": f_lfs_25, "lfs_change_pct": fchg_lfs,
        },
        "long_run": {
            "ilostat_1999_2025_pct": lr_il, "lfs_1999_2025_pct": lr_lfs, "gap_pp": lr_lfs - lr_il,
            "ilostat_2017_2025_pct": w17_il, "lfs_2017_2025_pct": w17_lfs, "gap_pp_2017": w17_lfs - w17_il,
            "ilostat_2021_2025_pct": w21_il, "lfs_2021_2025_pct": w21_lfs,
        },
        "identity": {"ratio_2025": emp[2025] / wk[2025], "coverage_2025_pct": coverage[2025],
                     "max_abs_resid_24y": max(r["resid"] for r in ident)},
    },
    "files": {"json": OUT_JSON.name, "md": OUT_MD.name, "script": pathlib.Path(__file__).name},
}
OUT_JSON.write_text(json.dumps(computed, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- 7. build Markdown
def f2(x):
    return f"{x:.2f}"


def fs(x):
    return f"{x:+.2f}"


rows_tbl = []
for y in [1999, 2000, 2007, 2013, 2014, 2015, 2017, 2021, 2022, 2023, 2024, 2025]:
    rows_tbl.append(
        f"| {y} | {wk[y]:,.3f} | {emp[y]:,.3f} | {coverage[y]:.2f} | {rt[y]:.2f} | {fatal_lfs(y):.4f} |"
    )
rows_tbl = "\n".join(rows_tbl)

mis_tbl = []
for r in cmp_rows:
    if not r["within_rounding"]:
        mis_tbl.append(
            f"| {r['year']} | {r['fatal_10k_1514']:.2f} | {r['x10']:.2f} | {r['ilostat_rate']:.2f} | {r['diff_per_100k']:+.2f} |"
        )
mis_tbl = "\n".join(mis_tbl)

md = f"""# R-07 第③步 U2 · JAS 外部独立官方基准对照

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第二单元 U2，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U2 未改）。
> 结论前置：引入两个独立于韩国产业安全保健公团的官方产品做外部基准。一，ILOSTAT SDG 8.8.1 韩国致死事故率在 1999 至 2025 年 27 个可比年中，2007 至 2025 年 19 年全部与 1514 事故死亡率乘 10 在 0.05 每十万的舍入容差内一致，1999 至 2006 年 8 年全部超出，最大差 2.43 每十万（2001 年）。二，以韩国经济活动人口调查 LFS 就业人数为独立分母，参保覆盖由 1999 年 36.67% 升至 2025 年 78.79%，2024 至 2025 年升 4.14 个百分点，参保人数增 6.23% 而 LFS 就业仅增 0.65%。改用 LFS 就业分母后，2024 至 2025 年伤害率由官方 {fs(chg_off)}% 转为 {fs(chg_lfs)}%，事故死亡率由 ILOSTAT 印刷口径 {fs(fchg_printed)}% 转为 {fs(fchg_lfs)}%，方向反转。1999 至 2025 年事故死亡率官方口径降 {abs(lr_il):.2f}%，LFS 分母口径降 {abs(lr_lfs):.2f}%，差 {lr_lfs - lr_il:.2f} 个百分点对应覆盖扩张。

## 一、外部官方数据源与冻结

外部基准来自国际劳工组织 ILOSTAT 公开 API 2026-12-31 获取的 6 个韩国过滤文件，服务端过滤参数 `ref_area=KOR`，无需密钥，原始字节逐件冻结在 `_src/round027_korea/stage3/retreat_r07/ilostat/`，清单 `ilostat_r07_manifest.json`（{MANIFEST.stat().st_size:,} 字节，SHA-256 `{sha256_file(MANIFEST)[:12]}…`）。

| 指标 | 文件 | 字节 | SHA-256 前 12 位 | 韩国来源标注 |
|---|---|---:|---|---|
| INJ_FATL_SEX_MIG_RT_A | `INJ_FATL_SEX_MIG_RT_A_KOR.csv` | {inputs['ilostat_files']['INJ_FATL_SEX_MIG_RT_A']['bytes']:,} | `{inputs['ilostat_files']['INJ_FATL_SEX_MIG_RT_A']['sha256'][:12]}` | ADM-IR，参考人群为参保人员 |
| INJ_FATL_SEX_MIG_NB_A | `INJ_FATL_SEX_MIG_NB_A_KOR.csv` | {inputs['ilostat_files']['INJ_FATL_SEX_MIG_NB_A']['bytes']:,} | `{inputs['ilostat_files']['INJ_FATL_SEX_MIG_NB_A']['sha256'][:12]}` | ADM-IR，致死事故件数 |
| INJ_WORK_SEX_MIG_NB_A | `INJ_WORK_SEX_MIG_NB_A_KOR.csv` | {inputs['ilostat_files']['INJ_WORK_SEX_MIG_NB_A']['bytes']:,} | `{inputs['ilostat_files']['INJ_WORK_SEX_MIG_NB_A']['sha256'][:12]}` | ADM-IR，参考人群人数千 |
| EMP_TEMP_SEX_AGE_NB_A | `EMP_TEMP_SEX_AGE_NB_A_KOR.csv` | {inputs['ilostat_files']['EMP_TEMP_SEX_AGE_NB_A']['bytes']:,} | `{inputs['ilostat_files']['EMP_TEMP_SEX_AGE_NB_A']['sha256'][:12]}` | LFS 经济活动人口调查，就业人数千 |
| INJ_NFTL_SEX_MIG_RT_A | `INJ_NFTL_SEX_MIG_RT_A_KOR.csv` | {inputs['ilostat_files']['INJ_NFTL_SEX_MIG_RT_A']['bytes']:,} | `{inputs['ilostat_files']['INJ_NFTL_SEX_MIG_RT_A']['sha256'][:12]}` | 无 1998 至 2025 年韩国数据 |
| INJ_NFTL_SEX_MIG_NB_A | `INJ_NFTL_SEX_MIG_NB_A_KOR.csv` | {inputs['ilostat_files']['INJ_NFTL_SEX_MIG_NB_A']['bytes']:,} | `{inputs['ilostat_files']['INJ_NFTL_SEX_MIG_NB_A']['sha256'][:12]}` | 无 1998 至 2025 年韩国数据 |

两套来源与韩国 1514 统计的产品线相互独立：ILOSTAT 致死指标标注来源为 ADM-IR 行政伤害记录且参考人群为参保人员，LFS 就业人数标注来源为韩国经济活动人口调查，二者均不取自 1514 年表本身。2025 年 ILOSTAT 速率记录同时标注 `Data reference period: End of the year` 与 `Reference group coverage: Insured persons`。

## 二、基准一：ILOSTAT 致死事故率与 1514 事故死亡率逐项对照

ILOSTAT 韩国 `INJ_FATL_SEX_MIG_RT_A` 为每十万人率，1514 的 `사고사망만인율` 为每万人率，两者单位相差 10 倍。1998 年 ILOSTAT 无值，1999 至 2025 年共 27 个可比年。以 1514 印刷率半宽 0.005 每万人乘 10 得 0.05 每十万作为舍入容差，19 个年份一致且全部落在 2007 至 2025 年，8 个年份超出且全部落在 1999 至 2006 年，最大绝对差为 2001 年的 2.43 每十万，最小超差为 1999 年的 0.62 每十万。

| 年份 | 1514 事故死亡率（每万） | 乘 10（每十万） | ILOSTAT 率（每十万） | 差（每十万） |
|---:|---:|---:|---:|---:|
{mis_tbl}

2024 与 2025 年两个锚点与原文一致。ILOSTAT 2024 年 3.86、2025 年 3.83，对 1514 印刷值 3.90 与 3.80 的差为 -0.04 与 +0.03，对按计数复算值 3.861 与 3.832 的差在舍入内。ILOSTAT 致死件数 2024 年 827、2025 年 872，与 2025 年年报事故死亡 827 与 872 相同。ILOSTAT 参考人群人数 2025 年 22,754.436 千人、2024 年 21,420.560 千人、2017 年 18,560.142 千人、2002 年 10,571.279 千人，分别与总括参保人数 22,754,436、21,420,560、18,560,142、10,571,279 逐人相等，说明国际报送使用总括分母而非分项合计 22,597,776。24 个有人数年份中，ILOSTAT 印刷率与按件数除人数乘十万复算的最大绝对残差为 {max_res:.6f}，全部不超过 0.005 的印刷半宽。非致死两个指标在 ILOSTAT 中仅有韩国 1977 至 1993 年数据，1998 至 2025 年 0 条观测，因此国际数据库无法为非致死率提供基准，基准仅覆盖致死事件。

解读与边界：2007 至 2025 年 19 年一致表明 ILOSTAT SDG 8.8.1 韩国序列是 1514 事故死亡率的忠实换算，同时继承其分子口径（事故死亡）与分母口径（参保人员），并未提供独立的人群暴露分母。1999 至 2006 年 8 年系统性偏离无法从公开文件判定原因，可能来自国际数据库保留旧版序列或旧口径，应作为一项跨源版本断点处置，在国际比较中不与 2007 年后的序列直接拼接。该项是对两份已发布序列的一致性核验，不是对真实发生率的验证。

## 三、基准二：韩国 LFS 就业人数作为独立分母与覆盖缺口

ILOSTAT 参考人群参保人数序列缺 2018 至 2020 年三年，其余 24 年与 LFS 就业人数（15 岁及以上，千人）配对。参保覆盖等于参保人数除 LFS 就业人数。1999 年覆盖 36.67%，2000 年 44.37%，2007 年 52.80%，2013 年 60.67%，2014 年 65.39%，2015 年 68.20%，2017 年 69.08%，2021 年 70.72%，2022 年 71.46%，2023 年 72.29%，2024 年 74.65%，2025 年 78.79%。1999 至 2025 年覆盖升 {coverage[2025] - coverage[1999]:.2f} 个百分点，参保人数增 {ins_9925:.2f}%，LFS 就业增 {emp_9925:.2f}%。2017 至 2025 年覆盖升 {coverage[2025] - coverage[2017]:.2f} 个百分点，参保人数增 {ins_1725:.2f}%，LFS 就业增 {emp_1725:.2f}%。

| 年份 | 参保人数（千） | LFS 就业（千） | 覆盖（%） | ILOSTAT 致死率（每十万） | LFS 分母致死率（每十万） |
|---:|---:|---:|---:|---:|---:|
{rows_tbl}

2024 至 2025 年覆盖由 {coverage[2024]:.2f}% 升至 {coverage[2025]:.2f}%，升 {coverage[2025] - coverage[2024]:.2f} 个百分点。参保人数由 21,420.560 千升至 22,754.436 千，增 {ins_2425:.2f}%，LFS 就业由 28,695.214 千升至 28,880.992 千，增 {emp_2425:.2f}%。乘性恒等式 1.062271 等于 1.006474 乘 1.055438 精确成立，对数分解为参保对数增长 {log_ins:.2f} 个百分点等于就业增长 {log_emp:.2f} 个百分点加覆盖扩张 {log_cov:.2f} 个百分点。若覆盖维持 2024 年水平，按 LFS 就业增长推算的 2025 年参保人数为 {implied:,.3f} 千人，实际为 {wk[2025]:,.3f} 千人，超出 {excess:,.3f} 千人即 {(wk[2025] / implied - 1) * 100:.2f}%，对应新增覆盖部分。2014 年覆盖升 4.72 个百分点且参保增 10.44% 对 LFS 就业增 2.46%，与统计收集方式变更同一年，但外部数据不能把覆盖跳升归因于该规则。2025 年年报关于平台从业者按净额计入的脚注是一个可能来源，公开数据无法拆出其人数。

## 四、替代分母下的率水平、方向反转与恒等式

伤害率。以 2025 年年报冻结的受害者数 147,130 与 142,771 为分子，官方参保分母的精确率为 2024 年 {r_off_24:.4f}% 与 2025 年 {r_off_25:.4f}%，变化 {fs(chg_off)}%。改用 LFS 就业分母，率为 {r_lfs_24:.4f}% 与 {r_lfs_25:.4f}%，变化 {fs(chg_lfs)}%。同一分子下，分母选择把 2024 至 2025 年变化的方向由降转为升，两种口径变化相差 {chg_lfs - chg_off:.2f} 个百分点。原因可直接分解：受害者增 3.05% 高于 LFS 就业增 0.65%，受害者对就业人数之比必升 2.39%，而官方参保分母增 6.23% 高于受害者增 3.05%，官方率必降 2.99%。

事故死亡率。ILOSTAT 印刷率 2024 年 3.86 与 2025 年 3.83，变化 {fs(fchg_printed)}%，按件数与参保人数复算为 {f_off_24:.4f} 与 {f_off_25:.4f}，变化 {fs(fchg_exact)}%。改用 LFS 就业分母，事故死亡率为 {f_lfs_24:.4f} 与 {f_lfs_25:.4f} 每十万，变化 {fs(fchg_lfs)}%，方向同样反转。1999 至 2025 年，ILOSTAT 印刷率由 18.98 降至 3.83，降 {abs(lr_il):.2f}%，LFS 分母率由 {fatal_lfs(1999):.4f} 降至 {fatal_lfs(2025):.4f}，降 {abs(lr_lfs):.2f}%，两口径差 {lr_lfs - lr_il:.2f} 个百分点。2017 至 2025 年，官方口径降 {abs(w17_il):.2f}%，LFS 分母口径降 {abs(w17_lfs):.2f}%，差 {w17_lfs - w17_il:.2f} 个百分点。2021 至 2025 年，官方口径降 {abs(w21_il):.2f}%，LFS 分母口径降 {abs(w21_lfs):.2f}%。

恒等式。对 24 个配对年，官方复算率除 LFS 分母率的比值与就业人数除参保人数的比值逐年在 1e-12 内相等，2025 年两者同为 1.269247，且等于覆盖 78.7869% 的倒数。率的水平差完全是分母覆盖比，不是数据错误。替代分母率是一个覆盖基准，分子仍只计参保人员被认定的伤害，分母为全部就业人员，包含自雇与其他未参保群体，因此不能解读为真实发生率，也不能写成因果效应。它证明的是官方率及其趋势对参保覆盖的依赖程度。

## 五、对论文论证链与 JAS 标准的贡献

第一，为原稿主结论二提供独立外部证据。原稿只靠 2024 至 2025 年的参保人数与受害者数分解说明率降由分母扩张主导，U2 用不取自 1514 的 LFS 就业序列证明分母增长远超就业增长，覆盖扩张 4.14 个百分点，并把覆盖史前推到 1999 年的 36.67%。第二，为原稿的结构与可比性结论提供国际参照。ILOSTAT 复用同一事故死亡分子与参保分母，2007 年后与 1514 一致，1999 至 2006 年偏离，说明跨源断点既存在于国内年表内部，也存在于国际编译序列与国内现行版本之间。第三，补上至少一项外部对照或独立验证的硬门槛，并增加一个可复用的外部基准算子 E。第四，边界清晰：只验证发布序列之间的一致性与分母覆盖，不估计真实发生率，不作因果推断，非致死率无国际数据。

## 六、JAS v1 英文方法与结果草稿（待装配）

### External official benchmarks

We added two external official series that are not produced by the Korea Occupational Safety and Health Agency. The first is the ILOSTAT fatal occupational injury series for the Republic of Korea, indicators INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A, retrieved on 31 December 2026. ILOSTAT labels the Korean source as administrative occupational accident and injury records with insured persons as the reference group. The series reports fatal occupational injuries per 100,000 workers and fatal case counts for 1999 to 2025. We compared the published rate with ten times the accident fatality rate printed in indicator 1514. A printed rate of two decimals per 10,000 carries a half-width of 0.005 per 10,000, or 0.05 per 100,000. A year is consistent when the absolute difference is at most 0.05 per 100,000. We also recomputed the ILOSTAT rate as fatal cases divided by reference-group workers for the years in which workers are published, and compared ILOSTAT worker counts and fatal case counts with the corresponding published national values. The second external series is total employment at ages 15 and above from the Economically Active Population Survey (LFS), indicator EMP_TEMP_SEX_AGE_NB_A, in thousands. For each year in which ILOSTAT publishes the insured reference group, we defined coverage as insured workers divided by LFS employment. We formed an alternative rate by dividing the same national numerator by LFS employment instead of insured workers, and decomposed the growth of the insured denominator into employment growth and coverage growth. The LFS denominator includes all employed persons, whereas the numerator counts recognised injuries among insured workers, so the alternative rate is a coverage benchmark rather than an estimate of incidence.

### Results

ILOSTAT publishes the Korean fatal rate for 1999 to 2025 and fatal case counts for 1999 to 2025. Nineteen of the 27 comparison years, all from 2007 to 2025, agreed with the 1514 accident fatality rate within 0.05 per 100,000. The eight exceptions, all from 1999 to 2006, differed by 0.62 to 2.43 per 100,000, with the largest difference in 2001. In 2024 and 2025, ILOSTAT reported 3.86 and 3.83 per 100,000, within rounding of the 1514 values of 0.39 and 0.38 per 10,000, or 3.861 and 3.832 recomputed from counts. ILOSTAT fatal cases were 827 in 2024 and 872 in 2025, equal to the annual report counts, and ILOSTAT reference-group workers were 22,754,436 in 2025 and 21,420,560 in 2024, equal to the published totals. For all 24 years with published worker counts, the ILOSTAT rate matched fatal cases divided by workers within 0.0048 per 100,000. The two non-fatal injury indicators contain no Korean observations after 1993.

The insured denominator covered 36.67% of LFS employment in 1999, 69.08% in 2017, 74.65% in 2024 and 78.79% in 2025, a rise of 42.11 percentage points over 1999 to 2025. Between 2024 and 2025, insured workers grew 6.23% while LFS employment grew 0.65%, so coverage rose 4.14 percentage points. A log decomposition attributes 0.65 of the 6.04 log percentage points of insured growth to employment growth and 5.40 to coverage growth. If coverage had stayed at its 2024 level, insured workers would have been 21,559,241 rather than 22,754,436, an excess of 1,195,195 workers. Using LFS employment as the denominator, the injury rate was 0.4975% in 2024 and 0.5094% in 2025, a rise of 2.39%, whereas the official insured-denominator rate fell 2.99% from 0.6665% to 0.6466%. The fatal rate with the LFS denominator rose 4.76% from 2.882 to 3.019 per 100,000, whereas the published ILOSTAT rate fell 0.78% from 3.86 to 3.83. From 1999 to 2025 the published fatal rate fell 79.82% and the LFS-denominator rate fell 56.61%, a difference of 23.21 percentage points. Across the 24 paired years, the ratio of the official to the LFS-denominator rate equalled employment divided by insured workers, so the level difference is the coverage ratio itself.

## 七、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U2_external_benchmark_JAS.py`，输出 `upgrade_U2_external_benchmark_JAS.json` 与本文件 `upgrade_U2_external_benchmark_JAS.md`。取数脚本 `_src/round027_korea/stage3/retreat_r07/fetch_external_ilostat_r07.py`。
- 输入冻结：Manuscript_draft_v0.6.md（SHA-256 `97e8f5f1…` 未改）、stage2_kr_results.json（`1516cc86…` 未改）、kr_annual_1998_2025_panel.csv（`5411b822…` 未改）、6 个 ILOSTAT 韩国文件（清单 `ilostat_r07_manifest.json`，SHA-256 `{sha256_file(MANIFEST)[:12]}…`）。
- 断言 {len(ASSERTIONS)} 项，通过 {sum(1 for a in ASSERTIONS if a['ok'])} 项，失败 {sum(1 for a in ASSERTIONS if not a['ok'])} 项，结论 {"PASS" if all(a['ok'] for a in ASSERTIONS) else "FAIL"}。
- U2 未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U3 不确定性量化与至少三项稳健性敏感性分析，随后 U4 结论强度校准、U5 JAS 本刊自引并入、U6 创新性重评与 v1 装配。
"""
OUT_MD.write_text(md, encoding="utf-8", newline="\n")

status = "PASS" if all(a["ok"] for a in ASSERTIONS) else "FAIL"
print(f"assertions total={len(ASSERTIONS)} passed={sum(1 for a in ASSERTIONS if a['ok'])} failed={sum(1 for a in ASSERTIONS if not a['ok'])} status={status}")
print("json", OUT_JSON.stat().st_size, sha256_file(OUT_JSON)[:12])
print("md", OUT_MD.stat().st_size, sha256_file(OUT_MD)[:12])
if status != "PASS":
    raise SystemExit(1)
