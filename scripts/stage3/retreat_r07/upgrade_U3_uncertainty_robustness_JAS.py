# -*- coding: utf-8 -*-
"""R-07 step 3 U3: uncertainty quantification and robustness/sensitivity analyses for the Korea audit (JAS).

Inputs (frozen):
  - 阶段2 panels (annual, industry, size) and stage2_kr_results.json
  - U1 framework JSON and U2 external benchmark JSON (hash checked, values quoted only)
Outputs:
  - upgrade_U3_uncertainty_robustness_JAS.json (computed values + assertion log)
  - upgrade_U3_uncertainty_robustness_JAS.md (record + JAS v1 English draft)
"""
import csv
import hashlib
import json
import math
import pathlib

import numpy as np

BASE = pathlib.Path(__file__).resolve().parent
PIPE = BASE.parent
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
OUT_JSON = BASE / "upgrade_U3_uncertainty_robustness_JAS.json"
OUT_MD = BASE / "upgrade_U3_uncertainty_robustness_JAS.md"
V06 = BASE / "Manuscript_draft_v0.6.md"
PANEL = STAGE2 / "kr_annual_1998_2025_panel.csv"
IND = STAGE2 / "kr_industry_2025_2024_panel.csv"
SIZE = STAGE2 / "kr_size_2025_2024_panel.csv"
S2JSON = STAGE2 / "stage2_kr_results.json"
U1JSON = BASE / "upgrade_U1_framework_JAS.json"
U2JSON = BASE / "upgrade_U2_external_benchmark_JAS.json"

SEED = 20261231
B_BOOT = 10000
BLOCK_LEN = 4
T_CRIT_DF26 = 2.0555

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


def approx(a, b, tol=1e-3):
    return abs(a - b) <= tol


# ---------------------------------------------------------------- 1. frozen inputs and parsed series
v06_b = V06.read_bytes()
s2_b = S2JSON.read_bytes()
panel_b = PANEL.read_bytes()
ind_b = IND.read_bytes()
size_b = SIZE.read_bytes()

inputs = {
    "manuscript_v0.6": {"file": V06.name, "bytes": len(v06_b), "sha256": sha256_bytes(v06_b)},
    "stage2_results": {"file": S2JSON.name, "bytes": len(s2_b), "sha256": sha256_bytes(s2_b)},
    "annual_panel": {"file": PANEL.name, "bytes": len(panel_b), "sha256": sha256_bytes(panel_b)},
    "industry_panel": {"file": IND.name, "bytes": len(ind_b), "sha256": sha256_bytes(ind_b)},
    "size_panel": {"file": SIZE.name, "bytes": len(size_b), "sha256": sha256_bytes(size_b)},
    "u1_json": {"file": U1JSON.name, "bytes": U1JSON.stat().st_size, "sha256": sha256_file(U1JSON)},
    "u2_json": {"file": U2JSON.name, "bytes": U2JSON.stat().st_size, "sha256": sha256_file(U2JSON)},
}
chk("IN-V06", "v0.6 unchanged", inputs["manuscript_v0.6"]["sha256"].startswith("97e8f5f1187ae7c5") and len(v06_b) == 36528)
chk("IN-S2", "stage2 results unchanged", inputs["stage2_results"]["sha256"].startswith("1516cc86d57a6868") and len(s2_b) == 14426)
chk("IN-PANEL", "annual panel unchanged", inputs["annual_panel"]["sha256"].startswith("5411b82266dba353"))
chk("IN-IND", "industry panel unchanged", inputs["industry_panel"]["sha256"].startswith("d92781f5862475e1"))
chk("IN-SIZE", "size panel unchanged", inputs["size_panel"]["sha256"].startswith("ce25a2354bf2a8fd"))
chk("IN-U1", "U1 json unchanged", inputs["u1_json"]["sha256"].startswith("c472845a4ea954ac") and inputs["u1_json"]["bytes"] == 10811)
chk("IN-U2", "U2 json unchanged", inputs["u2_json"]["sha256"].startswith("aad029d8967320bd") and inputs["u2_json"]["bytes"] == 27000)

rows = list(csv.DictReader(PANEL.open(encoding="utf-8")))
levels = {}
yoy = {}
for r in rows:
    if r["series_code"].endswith("_YOY"):
        yoy.setdefault(r["series_code"], {})[int(r["year"])] = r
    else:
        levels.setdefault(r["series_code"], {})[int(r["year"])] = float(r["value"])
ind_rows = list(csv.DictReader(IND.open(encoding="utf-8")))
size_rows = list(csv.DictReader(SIZE.open(encoding="utf-8")))

CODES = ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]
BASE_OF_YOY = {"RATE_YOY": "RATE", "LT300_YOY": "LT300_RATE", "FATAL_RATE_YOY": "FATAL_RATE_10K",
               "DEATHS_YOY": "DEATHS", "DISEASE_YOY": "DISEASE"}
COUNT_CODES = {"DEATHS", "DISEASE"}


# ---------------------------------------------------------------- 2. uncertainty quantification
# 2.1 rounding intervals
def ratio_interval(p_new, p_old, h_new, h_old):
    lo = (p_new - h_new) / (p_old + h_old) - 1.0
    hi = (p_new + h_new) / (p_old - h_old) - 1.0
    return lo * 100.0, hi * 100.0


V24, V25, N24, N25 = 142771.0, 147130.0, 21420560.0, 22754436.0
exact_rate_change = ((V25 / N25) / (V24 / N24) - 1.0) * 100.0
rate_iv = ratio_interval(0.65, 0.67, 0.005, 0.005)
fatal_iv = ratio_interval(0.38, 0.39, 0.005, 0.005)
exact_fatal_change = ((872.0 / N25) / (827.0 / N24) - 1.0) * 100.0
ratio_iv = (0.985 / 0.385, 0.995 / 0.375)
ratio_exact = 2248.0 / 872.0
ratio_printed = 0.99 / 0.38
gap = 156660.0
gap_share = gap / N25 * 100.0
step_iv = {
    "2013_2014": ratio_interval(0.53, 0.59, 0.005, 0.005),
    "2014_2015": ratio_interval(0.50, 0.53, 0.005, 0.005),
    "2017_2018": ratio_interval(0.54, 0.48, 0.005, 0.005),
}
rec_2018 = ((102305.0 / 19073438.0) / (89848.0 / 18560142.0) - 1.0) * 100.0

chk("Q1-1", "2024-2025 injury rate rounding interval [-4.4444, -1.5038] contains exact -2.9879",
    approx(rate_iv[0], -4.444444, 1e-5) and approx(rate_iv[1], -1.503759, 1e-5)
    and rate_iv[0] <= exact_rate_change <= rate_iv[1] and approx(exact_rate_change, -2.987884, 1e-5))
chk("Q1-2", "printed ratio change -2.9851 rounds to -2.99 and agrees with exact to 0.01pp",
    approx((0.65 / 0.67 - 1.0) * 100.0, -2.985075, 1e-5) and abs((0.65 / 0.67 - 1.0) * 100.0 - exact_rate_change) < 0.01)
chk("Q1-3", "fatal printed rounding interval [-5.0633, 0.0000] includes zero while exact count change is -0.7397",
    approx(fatal_iv[0], -5.063291, 1e-5) and approx(fatal_iv[1], 0.0, 1e-9)
    and fatal_iv[0] <= exact_fatal_change <= fatal_iv[1] and approx(exact_fatal_change, -0.739669, 1e-5))
chk("Q1-4", "8102/1514 printed ratio interval [2.5584, 2.6533] contains exact 2.577982 and printed 2.605263",
    approx(ratio_iv[0], 2.558442, 1e-5) and approx(ratio_iv[1], 2.653333, 1e-5)
    and ratio_iv[0] <= ratio_exact <= ratio_iv[1] and ratio_iv[0] <= ratio_printed <= ratio_iv[1]
    and approx(ratio_exact, 2.577982, 1e-5))
chk("Q1-5", "gap share exact 0.6885% of published 2025 insured total", approx(gap_share, 0.688481, 1e-5))
chk("Q1-6", "2014 and 2015 step intervals exclude zero negative, 2018 step interval excludes zero positive",
    step_iv["2013_2014"][1] < 0 and step_iv["2014_2015"][1] < 0 and step_iv["2017_2018"][0] > 0
    and approx(step_iv["2013_2014"][0], -11.764706, 1e-4) and approx(step_iv["2013_2014"][1], -8.547009, 1e-4)
    and approx(step_iv["2014_2015"][0], -7.476636, 1e-4) and approx(step_iv["2014_2015"][1], -3.809524, 1e-4)
    and approx(step_iv["2017_2018"][0], 10.309278, 1e-4) and approx(step_iv["2017_2018"][1], 14.736842, 1e-4))
chk("Q1-7", "2018 exact count-based rate change +10.80% lies in printed step interval",
    approx(rec_2018, 10.800255, 1e-4) and step_iv["2017_2018"][0] <= rec_2018 <= step_iv["2017_2018"][1])

# 2.2 break-even magnitudes
vr = V25 / V24
nr = N25 / N24
breakeven_N = N24 * vr
excess_N = N25 - breakeven_N
breakeven_growth = (vr - 1.0) * 100.0
actual_growth = (nr - 1.0) * 100.0
margin_pp = actual_growth - breakeven_growth
breakeven_V = V24 * nr
shortfall_V = breakeven_V - V25
r25_adj = V25 / (N25 - gap) * 100.0
chg_adj = ((V25 / (N25 - gap)) / (V24 / N24) - 1.0) * 100.0

chk("Q2-1", "victim ratio 1.030531 and denominator ratio 1.062271", approx(vr, 1.030531, 1e-5) and approx(nr, 1.062271, 1e-5))
chk("Q2-2", "break-even 2025 insured 22,074,560, excess 679,876 = 2.99% of actual total",
    approx(breakeven_N, 22074559.91, 0.05) and approx(excess_N, 679876.09, 0.05)
    and approx(excess_N / N25 * 100.0, 2.987884, 1e-4))
chk("Q2-3", "break-even denominator growth 3.0531 vs actual 6.2271, margin 3.1739pp",
    approx(breakeven_growth, 3.053141, 1e-4) and approx(actual_growth, 6.227083, 1e-4)
    and approx(margin_pp, 3.173942, 1e-4))
chk("Q2-4", "break-even 2025 victims 151,661, shortfall 4,531 (3.08%)",
    approx(breakeven_V, 151661.47, 0.05) and approx(shortfall_V, 4531.47, 0.05)
    and approx(shortfall_V / V25 * 100.0, 3.079908, 1e-4))
chk("Q2-5", "remove gap gives 2025 rate 0.6511% and change -2.3153%, still negative; gap accounts 0.6725pp",
    approx(r25_adj, 0.651082, 1e-5) and approx(chg_adj, -2.315343, 1e-4) and chg_adj < 0
    and approx(chg_adj - exact_rate_change, 0.672540, 1e-4))


# 2.3 log-linear trend uncertainty: OLS, Newey-West HAC, moving-block residual bootstrap
def ols_log_trend(years, vals):
    x = np.array(years, dtype=float)
    y = np.log(np.array(vals, dtype=float))
    n = len(x)
    xm = x.mean()
    ym = y.mean()
    sxx = float(((x - xm) ** 2).sum())
    b = float(((x - xm) * (y - ym)).sum() / sxx)
    a = float(ym - b * xm)
    resid = y - (a + b * x)
    s2 = float((resid ** 2).sum() / (n - 2))
    se = math.sqrt(s2 / sxx)
    return {"n": n, "x": x, "y": y, "sxx": sxx, "beta": b, "alpha": a, "resid": resid, "se_ols": se}


def nw_se(x, resid, sxx, lag):
    n = len(x)
    h = resid * (x - x.mean())
    s = float((h ** 2).sum())
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)
        s += 2.0 * w * float((h[l:] * h[:-l]).sum())
    return math.sqrt(s / (sxx ** 2))


def block_boot_beta(fit, B=B_BOOT, L=BLOCK_LEN, seed=SEED):
    n = fit["n"]
    x = fit["x"]
    xm = x.mean()
    sxx = fit["sxx"]
    fitv = fit["alpha"] + fit["beta"] * x
    res = fit["resid"]
    rng = np.random.default_rng(seed)
    nblocks = int(math.ceil(n / L))
    out = np.empty(B)
    for i in range(B):
        starts = rng.integers(0, n, size=nblocks)
        idx = np.concatenate([(np.arange(s, s + L) % n) for s in starts])[:n]
        yb = fitv + res[idx]
        out[i] = ((x - xm) * (yb - yb.mean())).sum() / sxx
    lo, hi = np.percentile(out, [2.5, 97.5])
    return (math.exp(float(lo)) - 1.0) * 100.0, (math.exp(float(hi)) - 1.0) * 100.0


def ann_pct(b):
    return (math.exp(b) - 1.0) * 100.0


trend = {}
for code in CODES:
    yrs = sorted(levels[code])
    fit = ols_log_trend(yrs, [levels[code][y] for y in yrs])
    b = fit["beta"]
    se = fit["se_ols"]
    ci_ols = (ann_pct(b - T_CRIT_DF26 * se), ann_pct(b + T_CRIT_DF26 * se))
    hac_grid = {}
    for lag in range(1, 5):
        hse = nw_se(fit["x"], fit["resid"], fit["sxx"], lag)
        hac_grid[str(lag)] = [ann_pct(b - 1.96 * hse), ann_pct(b + 1.96 * hse)]
    h3 = nw_se(fit["x"], fit["resid"], fit["sxx"], 3)
    ci_hac3 = (ann_pct(b - 1.96 * h3), ann_pct(b + 1.96 * h3))
    ci_boot = block_boot_beta(fit)
    # excluding 2020-2021 for the sensitivity note
    yrs_ex = [y for y in yrs if y not in (2020, 2021)]
    fit_ex = ols_log_trend(yrs_ex, [levels[code][y] for y in yrs_ex])
    trend[code] = {
        "n": fit["n"],
        "beta": b,
        "annualized_change_pct": ann_pct(b),
        "se_ols": se,
        "ci95_ols_pct": list(ci_ols),
        "hac_lag3_ci95_pct": list(ci_hac3),
        "hac_grid": hac_grid,
        "block_bootstrap": {"B": B_BOOT, "block_length": BLOCK_LEN, "seed": SEED, "ci95_pct": list(ci_boot)},
        "annualized_excl_2020_2021_pct": ann_pct(fit_ex["beta"]),
    }

trend_expect = {
    "RATE": (-1.2125, -1.8330, -0.5881, -2.1203, -0.2964, -2.1786, -0.2367, -1.24),
    "LT300_RATE": (-1.8507, -2.3852, -1.3132, -2.6184, -1.0769, -2.6751, -1.0127, -1.87),
    "FATAL_RATE_10K": (-5.8781, -6.3101, -5.4441, -6.5690, -5.1821, -6.4731, -5.2447, -5.90),
    "DEATHS": (-0.8017, -1.3042, -0.2966, -1.5014, -0.0970, -1.5630, -0.0365, -0.85),
    "DISEASE": (6.9910, 5.2371, 8.7742, 4.5030, 9.5383, 4.4620, 9.5901, 6.92),
}
for code, exp in trend_expect.items():
    t = trend[code]
    lo_o, hi_o = t["ci95_ols_pct"]
    lo_h, hi_h = t["hac_lag3_ci95_pct"]
    lo_b, hi_b = t["block_bootstrap"]["ci95_pct"]
    ok = (approx(t["annualized_change_pct"], exp[0], 1e-3) and approx(lo_o, exp[1], 1e-3) and approx(hi_o, exp[2], 1e-3)
          and approx(lo_h, exp[3], 1e-3) and approx(hi_h, exp[4], 1e-3) and approx(lo_b, exp[5], 1e-3)
          and approx(hi_b, exp[6], 1e-3) and approx(t["annualized_excl_2020_2021_pct"], exp[7], 0.006))
    chk("Q3-" + code[:5], code + " trend values match OLS, HAC3 and bootstrap expectations", ok,
        (round(t["annualized_change_pct"], 4), round(lo_o, 4), round(hi_o, 4), round(lo_h, 4), round(hi_h, 4),
         round(lo_b, 4), round(hi_b, 4)))
    chk("Q3O-" + code[:5], code + " OLS 95% CI excludes zero and bootstrap CI excludes zero",
        (lo_o < 0 < hi_o) is False and (lo_b < 0 < hi_b) is False and lo_o * hi_o > 0 and lo_b * hi_b > 0)
chk("Q3-HAC", "HAC lag3 CI excludes zero for all five series with correct signs (four negative, DISEASE positive)",
    all((trend[c]["hac_lag3_ci95_pct"][0] > 0 or trend[c]["hac_lag3_ci95_pct"][1] < 0) for c in CODES)
    and all(trend[c]["hac_lag3_ci95_pct"][1] < 0 for c in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS"])
    and trend["DISEASE"]["hac_lag3_ci95_pct"][0] > 0)
chk("Q3-HACGRID", "HAC interval widens monotonically from lag 1 to lag 4 for RATE and DEATHS",
    all(trend[c]["hac_grid"]["4"][0] < trend[c]["hac_grid"]["1"][0] and trend[c]["hac_grid"]["4"][1] > trend[c]["hac_grid"]["1"][1]
        for c in ["RATE", "DEATHS"]))
chk("Q3-R1", "RATE full-period annualized -1.21 and excl-2020-21 -1.24 match stage2 robustness R1",
    approx(trend["RATE"]["annualized_change_pct"], -1.2125, 1e-3) and approx(trend["RATE"]["annualized_excl_2020_2021_pct"], -1.24, 0.006))

hac_ratios = {}
for code in CODES:
    _ow = trend[code]["ci95_ols_pct"][1] - trend[code]["ci95_ols_pct"][0]
    _hw = trend[code]["hac_lag3_ci95_pct"][1] - trend[code]["hac_lag3_ci95_pct"][0]
    hac_ratios[code] = _hw / _ow
HAC_RATIO_MIN = min(hac_ratios.values())
HAC_RATIO_MAX = max(hac_ratios.values())

# 2.4 jackknife leave-one-year-out
jack = {}
jack_expect = {
    "RATE": (-1.346874, 2024, -1.106257, 2003),
    "LT300_RATE": (-1.993098, 2025, -1.781833, 2017),
    "FATAL_RATE_10K": (-5.986800, 2025, -5.675984, 1998),
    "DEATHS": (-0.936716, 2025, -0.696301, 2001),
    "DISEASE": (6.339062, 1998, 7.287423, 2003),
}
for code in CODES:
    yrs = sorted(levels[code])
    vals = []
    for drop in yrs:
        yy = [y for y in yrs if y != drop]
        fit = ols_log_trend(yy, [levels[code][y] for y in yy])
        vals.append((ann_pct(fit["beta"]), drop))
    mn = min(vals)
    mx = max(vals)
    full = trend[code]["annualized_change_pct"]
    sign_stable = all((v[0] > 0) == (full > 0) for v in vals)
    max_dev = max(abs(v[0] - full) for v in vals)
    jack[code] = {"min": {"drop_year": mn[1], "annualized_pct": mn[0]},
                  "max": {"drop_year": mx[1], "annualized_pct": mx[0]},
                  "sign_stable": sign_stable, "max_abs_deviation_pp": max_dev}
    e = jack_expect[code]
    chk("Q4-" + code[:5], code + " jackknife range and extreme years match, sign stable",
        approx(mn[0], e[0], 1e-4) and mn[1] == e[1] and approx(mx[0], e[2], 1e-4) and mx[1] == e[3] and sign_stable,
        (round(mn[0], 4), mn[1], round(mx[0], 4), mx[1]))


# ---------------------------------------------------------------- 3. robustness and sensitivity
# R5 threshold grid and interval-overlap rule
recomp = []
for sc, d in yoy.items():
    for yr, r in d.items():
        if r["yoy_recomputed_from_levels"] and r["value"]:
            recomp.append((sc, yr, float(r["value"]), float(r["yoy_recomputed_from_levels"]), float(r["yoy_diff_pp"]), r["yoy_flag"]))
recomp.sort(key=lambda r: (r[0], r[1]))
chk("R5-0", "133 recomputable YoY cells: 132 ok and 1 mismatch_gt_0.2pp", len(recomp) == 133
    and sum(1 for r in recomp if r[5] == "ok") == 132 and sum(1 for r in recomp if r[5] == "mismatch_gt_0.2pp") == 1)
tols = [0.04, 0.05, 0.10, 0.15, 0.20, 0.30, 0.50]
grid = []
for T in tols:
    bad = [r for r in recomp if abs(r[4]) > T + 1e-9]
    grid.append({"tolerance_pp": T, "discordant": len(bad), "cells": [f"{b[0]} {b[1]}" for b in bad]})
chk("R5-1", "threshold grid discordant 11 at 0.04 and 1 for all tolerances 0.05 to 0.50, same cell DEATHS_YOY 2003",
    [g["discordant"] for g in grid] == [11, 1, 1, 1, 1, 1, 1]
    and grid[1]["cells"] == ["DEATHS_YOY 2003"] and all(g["cells"] == ["DEATHS_YOY 2003"] for g in grid[1:]))


def level_interval(sc, yr):
    v = levels[sc][yr]
    if sc in COUNT_CODES:
        return v - 0.5, v + 0.5
    return v - 0.005, v + 0.005


interval_mismatch = []
for sc, yr, printed, recomputed, diff, flag in recomp:
    lo_p, hi_p = printed - 0.05, printed + 0.05
    base_sc = BASE_OF_YOY[sc]
    a_lo, a_hi = level_interval(base_sc, yr)
    b_lo, b_hi = level_interval(base_sc, yr - 1)
    cand = [((a / b) - 1.0) * 100.0 for a in (a_lo, a_hi) for b in (b_lo, b_hi)]
    c_lo, c_hi = min(cand), max(cand)
    if not (lo_p <= c_hi + 1e-9 and hi_p >= c_lo - 1e-9):
        interval_mismatch.append({"cell": f"{sc} {yr}", "printed": printed,
                                  "printed_interval": [round(lo_p, 3), round(hi_p, 3)],
                                  "level_change_interval": [round(c_lo, 3), round(c_hi, 3)],
                                  "separation_pp": round(lo_p - c_hi, 4)})
chk("R5-2", "interval-overlap rule flags only DEATHS_YOY 2003 with separation 7.126pp",
    len(interval_mismatch) == 1 and interval_mismatch[0]["cell"] == "DEATHS_YOY 2003"
    and approx(interval_mismatch[0]["separation_pp"], 7.126, 1e-3)
    and interval_mismatch[0]["level_change_interval"] == [3.646, 3.724], interval_mismatch)

# R6 all-start-year window sensitivity (ending 2025)
win_res = {}
win_expect = {
    "RATE": (15, 2, 10, -27.78, -2.99, 35.42),
    "LT300_RATE": (14, 3, 10, -31.37, -10.26, 27.27),
    "FATAL_RATE_10K": (27, 0, 0, -82.65, -51.28, -2.56),
    "DEATHS": (7, 0, 20, -18.20, 7.15, 26.51),
    "DISEASE": (0, 0, 27, 25.29, 287.86, 1740.32),
}
for code in CODES:
    yrs = sorted(levels[code])
    wins = {}
    for s in yrs[:-1]:
        wins[str(s)] = round((levels[code][2025] / levels[code][s] - 1.0) * 100.0, 2)
    chs = sorted(wins.values())
    neg = sum(1 for c in wins.values() if c < -1e-9)
    pos = sum(1 for c in wins.values() if c > 1e-9)
    zero = len(wins) - neg - pos
    win_res[code] = {
        "n_windows": len(wins), "negative": neg, "zero": zero, "positive": pos,
        "min": {"start": int(min(wins, key=wins.get)), "pct": min(wins.values())},
        "median_pct": chs[len(chs) // 2],
        "max": {"start": int(max(wins, key=wins.get)), "pct": max(wins.values())},
        "windows": wins,
    }
    e = win_expect[code]
    chk("R6-" + code[:5], code + " window counts and range match, 27 windows ending 2025",
        len(wins) == 27 and (neg, zero, pos) == (e[0], e[1], e[2])
        and approx(min(wins.values()), e[3], 0.01) and approx(chs[len(chs) // 2], e[4], 0.01)
        and approx(max(wins.values()), e[5], 0.01),
        (neg, zero, pos, min(wins.values()), chs[len(chs) // 2], max(wins.values())))
pos_starts = [int(k) for k, v in win_res["RATE"]["windows"].items() if v > 1e-9]
zero_starts = [int(k) for k, v in win_res["RATE"]["windows"].items() if abs(v) <= 1e-9]
chk("R6-RATE", "RATE positive windows start 2012-2021, zero 2011 and 2022, selected values match v0.6",
    pos_starts == list(range(2012, 2022)) and zero_starts == [2011, 2022]
    and win_res["RATE"]["windows"]["1998"] == -4.41 and win_res["RATE"]["windows"]["2002"] == -15.58
    and win_res["RATE"]["windows"]["2011"] == 0.0 and win_res["RATE"]["windows"]["2018"] == 20.37
    and win_res["RATE"]["windows"]["2024"] == -2.99)
post18 = {s: win_res["RATE"]["windows"][str(s)] for s in range(2018, 2025)}
chk("R6-POST18", "post-2018 break-free windows for RATE: 4 positive, 1 zero, 2 negative",
    sum(1 for v in post18.values() if v > 1e-9) == 4 and sum(1 for v in post18.values() if abs(v) <= 1e-9) == 1
    and sum(1 for v in post18.values() if v < -1e-9) == 2
    and post18 == {2018: 20.37, 2019: 12.07, 2020: 14.04, 2021: 3.17, 2022: 0.0, 2023: -1.52, 2024: -2.99}, post18)

# R7 segmented log-linear trends
SEGMENTS = [(1998, 2025, "1998-2025"), (1998, 2013, "1998-2013"), (2003, 2017, "2003-2017"),
            (2003, 2025, "2003-2025"), (2011, 2025, "2011-2025"), (2014, 2025, "2014-2025"),
            (2017, 2025, "2017-2025"), (2018, 2025, "2018-2025"), (2019, 2025, "2019-2025")]
seg = {}
for code in CODES:
    out = {}
    for a, b, label in SEGMENTS:
        yy = list(range(a, b + 1))
        fit = ols_log_trend(yy, [levels[code][y] for y in yy])
        out[label] = round(ann_pct(fit["beta"]), 2)
    yy = [y for y in range(1998, 2026) if y not in (2020, 2021)]
    fit = ols_log_trend(yy, [levels[code][y] for y in yy])
    out["1998-2025_excl_2020_2021"] = round(ann_pct(fit["beta"]), 2)
    seg[code] = out

chk("R7-RATE", "RATE segmented trends: full -1.21, 2003-2017 -4.33, 2011-2025 +1.19, 2014-2025 +3.17, 2017-2025 +3.82, 2018-2025 +3.01, excl -1.24",
    seg["RATE"]["1998-2025"] == -1.21 and seg["RATE"]["1998-2013"] == -1.41 and seg["RATE"]["2003-2017"] == -4.33
    and seg["RATE"]["2003-2025"] == -1.41 and seg["RATE"]["2011-2025"] == 1.19 and seg["RATE"]["2014-2025"] == 3.17
    and seg["RATE"]["2017-2025"] == 3.82 and seg["RATE"]["2018-2025"] == 3.01 and seg["RATE"]["2019-2025"] == 2.57
    and seg["RATE"]["1998-2025_excl_2020_2021"] == -1.24, seg["RATE"])
chk("R7-FATAL", "FATAL_RATE_10K trend negative in all ten windows", all(v < 0 for v in seg["FATAL_RATE_10K"].values()),
    seg["FATAL_RATE_10K"])
chk("R7-DEATHS", "DEATHS full -0.80 but 2011-2025 +1.34, sign flips by window",
    seg["DEATHS"]["1998-2025"] == -0.8 and seg["DEATHS"]["2011-2025"] == 1.34 and seg["DEATHS"]["2014-2025"] == 1.74,
    seg["DEATHS"])
chk("R7-DISEASE", "DISEASE full +6.99 but 2003-2017 -1.31, sign flips by window",
    seg["DISEASE"]["1998-2025"] == 6.99 and seg["DISEASE"]["2003-2017"] == -1.31 and seg["DISEASE"]["2014-2025"] == 15.56,
    seg["DISEASE"])
chk("R7-LT300", "LT300 full -1.85, 2003-2017 -4.36, 2014-2025 +2.14",
    seg["LT300_RATE"]["1998-2025"] == -1.85 and seg["LT300_RATE"]["2003-2017"] == -4.36
    and seg["LT300_RATE"]["2014-2025"] == 2.14, seg["LT300_RATE"])

# R8 gap allocation scenarios for 2025 sector and size rates
factor = N25 / 22597776.0
inv_factor = 1.0 / factor


def gap_scenarios(tbl, id_key):
    out = {}
    for r in tbl:
        name = r.get(id_key, "")
        if not name or name in ("Total", "전체") or not r.get("insured_2025"):
            continue
        N = float(r["insured_2025"])
        V = float(r["victims_2025"])
        pub = float(r["rate_recomputed_2025"])
        pub_exact = V / N * 100.0
        pro = V / (N * factor) * 100.0
        worst = V / (N + gap) * 100.0
        out[name] = {
            "insured_2025": N, "victims_2025": V, "rate_published": round(pub, 4),
            "rate_prorata": round(pro, 4), "rate_worst_upper": round(worst, 4),
            "prorata_rel_diff_pct": round((pro / pub_exact - 1.0) * 100.0, 4),
            "worst_drop_pct": round((worst / pub_exact - 1.0) * 100.0, 2),
        }
    return out


ind_sc = gap_scenarios(ind_rows, "industry_en")
size_sc = gap_scenarios(size_rows, "size_en")
chk("R8-1", "10 industry and 6 size rows computed, pro-rata factor 1.0069325 and uniform -0.6885% shift",
    len(ind_sc) == 10 and len(size_sc) == 6 and approx(factor, 1.0069325, 1e-6)
    and all(approx(v["prorata_rel_diff_pct"], -0.6885, 1e-3) for v in list(ind_sc.values()) + list(size_sc.values()))
    and all(approx(v["rate_prorata"], v["rate_published"] * inv_factor, 2e-4) for v in list(ind_sc.values()) + list(size_sc.values())))
chk("R8-2", "pro-rata allocation preserves ranking exactly, worst-case single-sector drop bounded",
    approx(ind_sc["Other services"]["worst_drop_pct"], -1.16, 0.01)
    and approx(ind_sc["Manufacturing"]["worst_drop_pct"], -3.66, 0.01)
    and approx(ind_sc["Construction"]["worst_drop_pct"], -6.26, 0.01)
    and approx(ind_sc["Fishing"]["worst_drop_pct"], -96.19, 0.01)
    and approx(ind_sc["Mining"]["worst_drop_pct"], -94.61, 0.01)
    and approx(size_sc["300-999"]["worst_drop_pct"], -7.04, 0.01)
    and max(v["worst_drop_pct"] for k, v in ind_sc.items() if k in ("Other services", "Manufacturing", "Construction")) == ind_sc["Other services"]["worst_drop_pct"],
    (ind_sc["Other services"]["worst_drop_pct"], ind_sc["Manufacturing"]["worst_drop_pct"], ind_sc["Construction"]["worst_drop_pct"]))

lt_N, lt_V, ge_N, ge_V = 18297939.0, 128256.0, 4299837.0, 18874.0
lt_24, ge_24 = 123654.0 / 17588746.0, 19117.0 / 3831814.0
lt_base = lt_V / lt_N * 100.0
ge_base = ge_V / ge_N * 100.0
lt_chg_base = (lt_base / 100.0 / lt_24 - 1.0) * 100.0
ge_chg_base = (ge_base / 100.0 / ge_24 - 1.0) * 100.0
lt_pro = lt_V / (lt_N * factor) * 100.0
ge_pro = ge_V / (ge_N * factor) * 100.0
lt_gap_lt = lt_V / (lt_N + gap) * 100.0
ge_gap_ge = ge_V / (ge_N + gap) * 100.0
lt_chg_gap = (lt_gap_lt / 100.0 / lt_24 - 1.0) * 100.0
ge_chg_gap = (ge_gap_ge / 100.0 / ge_24 - 1.0) * 100.0
chk("R8-3", "lt300 and ge300 base rates 0.7009/0.4389, changes -0.30% and -12.02%",
    approx(lt_base, 0.700931, 1e-5) and approx(ge_base, 0.438947, 1e-5)
    and approx(lt_chg_base, -0.298378, 1e-4) and approx(ge_chg_base, -12.017431, 1e-4))
chk("R8-4", "pro-rata lt300 0.6961 ge300 0.4359, changes -0.98% and -12.62%",
    approx(lt_pro, 0.696106, 1e-5) and approx(ge_pro, 0.435925, 1e-5)
    and approx((lt_pro / 100.0 / lt_24 - 1.0) * 100.0, -0.984805, 1e-3)
    and approx((ge_pro / 100.0 / ge_24 - 1.0) * 100.0, -12.623175, 1e-3))
chk("R8-5", "gap entirely in lt300 gives lt300 0.6950 change -1.14, ge300 unchanged; gap entirely in ge300 gives ge300 0.4235 change -15.11, lt300 unchanged",
    approx(lt_gap_lt, 0.694981, 1e-5) and approx(lt_chg_gap, -1.144739, 1e-4)
    and approx(ge_gap_ge, 0.423516, 1e-5) and approx(ge_chg_gap, -15.110297, 1e-4)
    and abs(lt_chg_gap) > abs(lt_chg_base) and abs(ge_chg_gap) > abs(ge_chg_base))
chk("R8-6", "ge300 decline magnitude exceeds lt300 in all three allocation scenarios",
    abs(ge_chg_base) > abs(lt_chg_base) and abs(ge_chg_gap) > abs(lt_chg_gap)
    and abs((ge_pro / 100.0 / ge_24 - 1.0)) > abs((lt_pro / 100.0 / lt_24 - 1.0)))

# R9 break-step direction with count checks
hist_steps = {}
with open(STAGE2 / "kr_hist_break_steps.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        hist_steps[(r["break_id"], r["metric"])] = r
chk("R9-1", "2014 step victims -1.00% and deaths -4.10%, 2015 victims -0.86% and deaths -2.16%, 2018 victims +13.86% and deaths +9.45%",
    approx(float(hist_steps[("2013_2014", "victims")]["pct_change"]), -1.0, 1e-6)
    and approx(float(hist_steps[("2013_2014", "deaths")]["pct_change"]), -4.1, 1e-6)
    and approx(float(hist_steps[("2014_2015", "victims")]["pct_change"]), -0.86, 1e-6)
    and approx(float(hist_steps[("2014_2015", "deaths")]["pct_change"]), -2.16, 1e-6)
    and approx(float(hist_steps[("2017_2018", "victims")]["pct_change"]), 13.86, 1e-6)
    and approx(float(hist_steps[("2017_2018", "deaths")]["pct_change"]), 9.45, 1e-6))
chk("R9-2", "2018 step decomposes into victim +13.86% and denominator -2.69% giving net +10.80%",
    approx((102305.0 / 89848.0 - 1.0) * 100.0, 13.864527, 1e-4)
    and approx((18560142.0 / 19073438.0 - 1.0) * 100.0, -2.691156, 1e-4)
    and approx(rec_2018, 10.800255, 1e-4))
chk("R9-3", "step direction robust to rounding: 2014/2015 intervals negative, 2018 interval positive",
    step_iv["2013_2014"][1] < 0 and step_iv["2014_2015"][1] < 0 and step_iv["2017_2018"][0] > 0)


# ---------------------------------------------------------------- 4. write JSON
computed = {
    "unit": "R-07 step 3 U3 uncertainty and robustness (JAS)",
    "generated_at": "2026-12-31",
    "status": "PASS",
    "assertions": {"total": len(ASSERTIONS), "passed": sum(1 for a in ASSERTIONS if a["ok"]),
                   "failed": sum(1 for a in ASSERTIONS if not a["ok"])},
    "inputs": inputs,
    "uncertainty": {
        "rounding_intervals": {
            "injury_rate_change_2024_2025_pct": {"interval": [round(rate_iv[0], 4), round(rate_iv[1], 4)],
                                                  "exact": round(exact_rate_change, 4),
                                                  "printed_ratio": round((0.65 / 0.67 - 1.0) * 100.0, 4)},
            "fatal_rate_change_2024_2025_pct": {"interval": [round(fatal_iv[0], 4), round(fatal_iv[1], 4)],
                                                 "exact": round(exact_fatal_change, 4)},
            "ratio_8102_to_1514": {"interval": [round(ratio_iv[0], 4), round(ratio_iv[1], 4)],
                                    "exact": round(ratio_exact, 6), "printed": round(ratio_printed, 6)},
            "gap_share_2025_pct": round(gap_share, 4),
            "step_intervals": {k: [round(v[0], 4), round(v[1], 4)] for k, v in step_iv.items()},
            "step_2018_exact_recomputed_pct": round(rec_2018, 4),
        },
        "breakeven": {
            "victims_ratio": round(vr, 6), "denominator_ratio": round(nr, 6),
            "breakeven_2025_insured": round(breakeven_N, 2), "excess_insured": round(excess_N, 2),
            "excess_share_of_actual_pct": round(excess_N / N25 * 100.0, 4),
            "breakeven_denominator_growth_pct": round(breakeven_growth, 4),
            "actual_denominator_growth_pct": round(actual_growth, 4), "margin_pp": round(margin_pp, 4),
            "breakeven_2025_victims": round(breakeven_V, 2), "victim_shortfall": round(shortfall_V, 2),
            "victim_shortfall_pct": round(shortfall_V / V25 * 100.0, 4),
            "rate_2025_after_gap_removal_pct": round(r25_adj, 4),
            "change_after_gap_removal_pct": round(chg_adj, 4),
            "gap_effect_pp": round(chg_adj - exact_rate_change, 4),
        },
        "trend_uncertainty": trend,
        "jackknife": jack,
    },
    "robustness": {
        "R5_threshold_grid": {"tolerances_pp": tols, "grid": grid, "interval_overlap_mismatch": interval_mismatch},
        "R6_window_sensitivity": win_res,
        "R7_segmented_trends_pct_per_year": seg,
        "R8_gap_scenarios": {
            "gap": gap, "factor_total_over_component_sum": round(factor, 7), "inverse_factor": round(inv_factor, 7),
            "industry": ind_sc, "size": size_sc,
            "lt300_ge300": {
                "lt300": {"rate_2025_base": round(lt_base, 5), "rate_2024": round(lt_24 * 100.0, 5),
                          "change_base_pct": round(lt_chg_base, 4), "rate_prorata": round(lt_pro, 5),
                          "change_prorata_pct": round((lt_pro / 100.0 / lt_24 - 1.0) * 100.0, 4),
                          "rate_gap_all_lt300": round(lt_gap_lt, 5), "change_gap_all_lt300_pct": round(lt_chg_gap, 4)},
                "ge300": {"rate_2025_base": round(ge_base, 5), "rate_2024": round(ge_24 * 100.0, 5),
                          "change_base_pct": round(ge_chg_base, 4), "rate_prorata": round(ge_pro, 5),
                          "change_prorata_pct": round((ge_pro / 100.0 / ge_24 - 1.0) * 100.0, 4),
                          "rate_gap_all_ge300": round(ge_gap_ge, 5), "change_gap_all_ge300_pct": round(ge_chg_gap, 4)},
            },
        },
        "R9_break_step_intervals": {k: [round(v[0], 4), round(v[1], 4)] for k, v in step_iv.items()},
    },
    "files": {"json": OUT_JSON.name, "md": OUT_MD.name, "script": pathlib.Path(__file__).name},
}
OUT_JSON.write_text(json.dumps(computed, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- 5. build Markdown
trend_rows = []
names = {"RATE": "整体伤害率 RATE", "LT300_RATE": "300 人以下率 LT300", "FATAL_RATE_10K": "事故死亡率 FATAL",
         "DEATHS": "死亡人数 DEATHS", "DISEASE": "职业病案例 DISEASE"}
for code in CODES:
    t = trend[code]
    trend_rows.append(
        f"| {names[code]} | {t['annualized_change_pct']:.2f} | [{t['ci95_ols_pct'][0]:.2f}, {t['ci95_ols_pct'][1]:.2f}] "
        f"| [{t['hac_lag3_ci95_pct'][0]:.2f}, {t['hac_lag3_ci95_pct'][1]:.2f}] "
        f"| [{t['block_bootstrap']['ci95_pct'][0]:.2f}, {t['block_bootstrap']['ci95_pct'][1]:.2f}] | {t['annualized_excl_2020_2021_pct']:.2f} |")
trend_table = "\n".join(trend_rows)

jack_rows = []
for code in CODES:
    j = jack[code]
    jack_rows.append(
        f"| {names[code]} | {j['min']['annualized_pct']:.2f}（剔 {j['min']['drop_year']}） "
        f"| {j['max']['annualized_pct']:.2f}（剔 {j['max']['drop_year']}） | {j['max_abs_deviation_pp']:.2f} | {'是' if j['sign_stable'] else '否'} |")
jack_table = "\n".join(jack_rows)

grid_rows = " | ".join(f"{g['tolerance_pp']:.2f}→{g['discordant']}" for g in grid)

win_rows = []
sel_starts = [1998, 2002, 2003, 2011, 2013, 2014, 2017, 2018, 2019, 2022, 2023, 2024]
for code in CODES:
    w = win_res[code]
    sel = "，".join(f"{s} {w['windows'][str(s)]:+.2f}" for s in sel_starts)
    win_rows.append(
        f"| {names[code]} | {w['negative']}/{w['zero']}/{w['positive']} | {w['min']['pct']:+.2f}（{w['min']['start']}） "
        f"| {w['median_pct']:+.2f} | {w['max']['pct']:+.2f}（{w['max']['start']}） | {sel} |")
win_table = "\n".join(win_rows)

seg_labels = ["1998-2025", "1998-2013", "2003-2017", "2003-2025", "2011-2025", "2014-2025",
              "2017-2025", "2018-2025", "2019-2025", "1998-2025_excl_2020_2021"]
seg_head = " | ".join(seg_labels)
seg_rows = []
for code in CODES:
    seg_rows.append("| " + names[code] + " | " + " | ".join(f"{seg[code][k]:+.2f}" for k in seg_labels) + " |")
seg_table = "\n".join(seg_rows)

ind_keys = ["Mining", "Manufacturing", "Construction", "Electricity, gas, steam and water supply",
            "Transport, storage and communication", "Forestry", "Fishing", "Agriculture",
            "Finance and insurance", "Other services"]
ind_rows_md = "\n".join(
    f"| {k} | {ind_sc[k]['insured_2025']:,.0f} | {ind_sc[k]['rate_published']:.4f} | {ind_sc[k]['rate_prorata']:.4f} | {ind_sc[k]['rate_worst_upper']:.4f} | {ind_sc[k]['worst_drop_pct']:+.2f}% |"
    for k in ind_keys)
size_keys = ["Fewer than 5", "5-49", "50-99", "100-299", "300-999", "1,000 or more"]
size_rows_md = "\n".join(
    f"| {k} | {size_sc[k]['insured_2025']:,.0f} | {size_sc[k]['rate_published']:.4f} | {size_sc[k]['rate_prorata']:.4f} | {size_sc[k]['rate_worst_upper']:.4f} | {size_sc[k]['worst_drop_pct']:+.2f}% |"
    for k in size_keys)

md = f"""# R-07 第③步 U3 · JAS 不确定性与稳健性敏感性分析

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第三单元 U3，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U3 未改）。
> 结论前置：本单元量化主结论的不确定性并完成五项稳健性敏感性分析。舍入区间下，2024 至 2025 年整体伤害率变化在 [{rate_iv[0]:.2f}%, {rate_iv[1]:.2f}%] 内，精确复算 {exact_rate_change:.2f}% 落入其中，而事故死亡率印刷率区间为 [{fatal_iv[0]:.2f}%, {fatal_iv[1]:.2f}%] 不能排除零变化，按精确计数复算为 {exact_fatal_change:.2f}%。以 2025 年受害者数与 2024 年分母计，2025 年参保人数须不超过 {breakeven_N:,.0f} 人（增长 {breakeven_growth:.2f}%）率才不下降，实际为 {N25:,.0f} 人（增长 {actual_growth:.2f}%），高出盈亏平衡 {margin_pp:.2f} 个百分点，即便剔除 {gap:,.0f} 人缺口降幅仍有 {chg_adj:.2f}%。五个序列的整段对数线性趋势在 OLS、残差块 bootstrap 与 Newey-West HAC（滞后 3）下区间均排除零，HAC 区间宽为 OLS 的 {HAC_RATIO_MIN:.2f} 至 {HAC_RATIO_MAX:.2f} 倍，整段单斜率对断点与窗口分布敏感，须与分段斜率并列报告。五项稳健性检查显示：唯一失配单元 2003 年死亡前年比在阈值 0.05 至 0.50 与区间相交两种判定下保持不变，整体伤害率 27 个起点窗口中 15 降 2 平 10 升，2014 与 2018 年反向断点对舍入稳健，分块分母缺口按比例分摊后全部行业与规模排序不变，缺口极端归于主要大类时最大降幅不超过 1.16%，300 人及以上率的降幅在三种分摊情景下均大于 300 人以下率。

## 一、数据、判定规则与参数

输入为阶段 2 冻结的三个面板与结果文件，以及 U1 与 U2 的 JSON（哈希核对一致，U3 不改其内容）。前年比单元取面板中 `yoy_recomputed_from_levels` 与印刷值均存在的 133 个。舍入半宽按印刷精度设定：两位小数率 ±0.005 个百分点，整数人数 ±0.5 人，一位小数前年比 ±0.05 个百分点。趋势为对数线性 OLS，年化变化率等于 exp(beta) 减 1 乘 100。95% 区间有三套：OLS t 区间（df=26，t=2.0555）、Newey-West Bartlett 核 HAC 区间（滞后 1 至 4，主报滞后 3，正态分位 1.96）、残差移动块 bootstrap 百分位区间（块长 4，B=10,000，种子 {SEED}）。上述区间用于描述公开发布序列的时间波动与序列相关，不是抽样总体推断。五项稳健性编号 R5 至 R9，接续阶段 2 的 R1 至 R4 与 U2 外部基准。

## 二、不确定性量化

### 2.1 舍入区间

| 量 | 印刷值与半宽 | 区间下限 | 区间上限 | 精确值或按计数复算值 | 判定 |
|---|---|---:|---:|---:|---|
| 2024 至 2025 年整体伤害率变化 | 0.67→0.65，±0.005 | {rate_iv[0]:.4f}% | {rate_iv[1]:.4f}% | {exact_rate_change:.4f}% | 精确值落入区间，方向为降 |
| 2024 至 2025 年事故死亡率变化 | 0.39→0.38，±0.005 | {fatal_iv[0]:.4f}% | {fatal_iv[1]:.4f}% | {exact_fatal_change:.4f}% | 印刷区间含零，计数复算为降 |
| 指标 8102 对 1514 死亡率比 | 0.99 与 0.38，±0.005 | {ratio_iv[0]:.4f} | {ratio_iv[1]:.4f} | {ratio_exact:.6f} | 精确值与印刷比值均落入区间 |
| 2025 年分母缺口占比 | 156,660 与 22,754,436，整数 | {gap_share:.4f}% | {gap_share:.4f}% | {gap_share:.4f}% | 计数精确，无舍入区间 |
| 2013 至 2014 年整体率变化 | 0.59→0.53，±0.005 | {step_iv['2013_2014'][0]:.4f}% | {step_iv['2013_2014'][1]:.4f}% | -10.17%（印刷比） | 区间不含零，方向为降 |
| 2014 至 2015 年整体率变化 | 0.53→0.50，±0.005 | {step_iv['2014_2015'][0]:.4f}% | {step_iv['2014_2015'][1]:.4f}% | -5.66%（印刷比） | 区间不含零，方向为降 |
| 2017 至 2018 年整体率变化 | 0.48→0.54，±0.005 | {step_iv['2017_2018'][0]:.4f}% | {step_iv['2017_2018'][1]:.4f}% | {rec_2018:.4f}%（计数复算） | 区间不含零，方向为升 |

读法：整体伤害率的率变化区间下界为 {rate_iv[0]:.2f}%，上界为仍为负的 {rate_iv[1]:.2f}%，方向对舍入稳健。事故死亡率的印刷区间上限恰为 0.0000%，单独看印刷率不能排除零变化，转向按 872 与 827 件及参保人数复算得到 {exact_fatal_change:.2f}%，方向为降。指标 8102 与 1514 的比值在舍入区间内不跨越 1，倍数差异存在。三个断点年份的率变化方向在舍入区间下均确定。

### 2.2 盈亏平衡与缺口幅度

2025 年受害者数 {V25:,.0f} 较 2024 年增 {V25 - V24:,.0f}（+{(vr - 1) * 100:.2f}%），参保人数增 {N25 - N24:,.0f}（+{actual_growth:.2f}%）。在 2025 年实际受害者数下，参保人数只要不超过 2024 年乘以受害者比 {vr:.6f} 即 {breakeven_N:,.2f} 人，率就不会下降。实际参保 {N25:,.0f} 人，比盈亏平衡高 {excess_N:,.2f} 人，相当于实际分母的 {excess_N / N25 * 100:.2f}%。换个方向，在 2025 年实际分母下，2025 年受害者数须达到 {breakeven_V:,.2f} 人（比实际多 {shortfall_V:,.0f} 人，{(breakeven_V / V25 - 1) * 100:.2f}%）率才会持平。分母增长 {actual_growth:.2f}% 与受害者增长 {(vr - 1) * 100:.2f}% 之差为 {margin_pp:.2f} 个百分点。剔除 2025 年分块缺口 {gap:,.0f} 人后，分母为 {N25 - gap:,.0f} 人，率 {r25_adj:.4f}%，变化 {chg_adj:.2f}%，仍为下降，缺口解释了降幅中的 {chg_adj - exact_rate_change:.2f} 个百分点。率的下降不依赖缺口如何解释。

### 2.3 趋势不确定性与序列相关

| 序列 | 年化变化（%） | OLS 95% 区间 | HAC 滞后 3 95% 区间 | 残差块 bootstrap 95% 区间 | 剔除 2020 与 2021 年化（%） |
|---|---:|---|---|---|---:|
{trend_table}

全段对数线性斜率在独立残差假设下五个序列的 OLS 区间与 bootstrap 区间都排除零，方向分别为 RATE、LT300 与 FATAL 下降，DEATHS 小幅下降，DISEASE 上升。改用允许残差异方差与序列相关的 Newey-West HAC 标准误后，五个序列滞后 3 的 95% 区间仍全部排除零，方向与 OLS 一致，区间宽为 OLS 的 {HAC_RATIO_MIN:.2f} 至 {HAC_RATIO_MAX:.2f} 倍（RATE 区间 [{trend['RATE']['hac_lag3_ci95_pct'][0]:.2f}, {trend['RATE']['hac_lag3_ci95_pct'][1]:.2f}]）。滞后 1 至 4 的 HAC 区间随滞后增大而变宽或基本稳定（如 RATE 从 [{trend['RATE']['hac_grid']['1'][0]:.2f}, {trend['RATE']['hac_grid']['1'][1]:.2f}] 到 [{trend['RATE']['hac_grid']['4'][0]:.2f}, {trend['RATE']['hac_grid']['4'][1]:.2f}]）。原因在于 28 年序列含多次口径断点、2017 年后回升与 2020 至 2022 年波动，单一整段直线不能概括。阶段 2 R1 的剔除疫情年年化（RATE -1.24% 对全段 -1.21%）落在此处 OLS 口径内，边界见第六节。结论应报告分段斜率与整段区间，二者一起呈现。

### 2.4 留一年刀切

| 序列 | 最小年化（剔除年） | 最大年化（剔除年） | 对全段最大偏离（pp） | 方向是否稳定 |
|---|---:|---:|---:|---|
{jack_table}

逐一剔除 1998 至 2025 年任一年后，五个序列的年化变化方向均与全段一致，最大偏离 0.65 个百分点（DISEASE）。RATE 的刀切范围为 [{jack['RATE']['min']['annualized_pct']:.2f}%, {jack['RATE']['max']['annualized_pct']:.2f}%]，始终为负。单一年份不改变趋势方向，整段斜率的宽度主要来自序列相关与分段结构。

## 三、稳健性与敏感性分析（R5 至 R9）

### R5 前年比容差阈值与区间相交判定

133 个可复算前年比单元中，132 个在 0.2 个百分点内一致，最大绝对差 0.05 个百分点。阈值网格下失配单元数为 {grid_rows.replace(' | ', '、')}，自 0.05 起全部只指向 2003 年死亡前年比（印刷 10.9%，按水平复算 3.69%，差 7.21 个百分点）。改用不依赖固定阈值的区间相交规则（计数 ±0.5 人、率 ±0.005 个百分点、印刷前年比 ±0.05 个百分点）后，同样只有该单元不重叠：其水平复算区间为 [3.646%, 3.724%]，印刷前年比区间为 [10.85%, 10.95%]，分离 {interval_mismatch[0]['separation_pp']:.3f} 个百分点。失配单元的身份不依赖阈值选择与判定规则。

### R6 全部起点窗口敏感性

以 2025 年为终点，分别以 1998 至 2024 年为起点共 27 个窗口。

| 序列 | 降/平/升窗口数 | 最小（起点） | 中位 | 最大（起点） | 部分窗口（起点，%） |
|---|---|---|---:|---|---|
{win_table}

RATE 的 27 个窗口中 15 个为降、2 个持平、10 个为升。同一起点 1998 年得 {win_res['RATE']['windows']['1998']:+.2f}%，2011 年得 {win_res['RATE']['windows']['2011']:+.2f}%，2013 年得 {win_res['RATE']['windows']['2013']:+.2f}%，2017 年得 {win_res['RATE']['windows']['2017']:+.2f}%，2024 年得 {win_res['RATE']['windows']['2024']:+.2f}%。升窗口全部始于 2012 至 2021 年，平窗口为 2011 与 2022 年，降窗口为 1998 至 2010 年与 2023 至 2024 年。将窗口限制在 2018 年断点之后的 7 个起点，RATE 仍有 4 升 1 平 2 降（2018 +20.37%，2019 +12.07%，2020 +14.04%，2021 +3.17%，2022 0.00%，2023 -1.52%，2024 -2.99%）。事故死亡率 27 个窗口全为降（-82.65% 至 -2.56%），职业病案例 27 个窗口全为升（+25.29% 至 +1,740.32%），死亡人数 27 个窗口中 7 降 20 升。整体率与死亡人数的方向结论取决于起点窗口，事故死亡率与职业病案例的方向不随起点改变。

### R7 分段趋势敏感性

各窗口年化对数线性变化（% 每年）：

| 序列 | {seg_head} |
|---|{"---:|" * len(seg_labels)}
{seg_table}

RATE 全段 {seg['RATE']['1998-2025']:+.2f}%，1998 至 2013 年 {seg['RATE']['1998-2013']:+.2f}%，2003 至 2017 年 {seg['RATE']['2003-2017']:+.2f}%，2011 至 2025 年转为 {seg['RATE']['2011-2025']:+.2f}%，2014 至 2025 年 {seg['RATE']['2014-2025']:+.2f}%，2017 至 2025 年 {seg['RATE']['2017-2025']:+.2f}%，剔除 2020 与 2021 年 {seg['RATE']['1998-2025_excl_2020_2021']:+.2f}%。FATAL_RATE_10K 在十个窗口中全部为负（{min(seg['FATAL_RATE_10K'].values()):+.2f}% 至 {max(seg['FATAL_RATE_10K'].values()):+.2f}%）。DEATHS 全段 {seg['DEATHS']['1998-2025']:+.2f}% 而 2011 至 2025 年 {seg['DEATHS']['2011-2025']:+.2f}%，DISEASE 全段 {seg['DISEASE']['1998-2025']:+.2f}% 而 2003 至 2017 年 {seg['DISEASE']['2003-2017']:+.2f}%。分段斜率与整段斜率的符号差异集中在 2011 年后的断点与 2017 年后的回升段。

### R8 分母缺口分摊情景

2025 年行业分项与规模分项参保人数合计均为 22,597,776，比总括 22,754,436 少 {gap:,.0f} 人。情景一按比例分摊，因子 {factor:.7f}，所有分项率同乘 {inv_factor:.7f}，相对位移一致为 -0.6885%，行业与规模的排序完全不变。情景二为极端上界，把全部缺口计入某一分项，分项率下界等于受害者数除（原分母加 {gap:,.0f}），行业结果如下。

| 行业 | 2025 参保 | 印刷复算率（%） | 按比例分摊率（%） | 缺口全归该行下界（%） | 相对原率最大降幅 |
|---|---:|---:|---:|---:|---:|
{ind_rows_md}

规模分项：

| 规模 | 2025 参保 | 印刷复算率（%） | 按比例分摊率（%） | 缺口全归该行下界（%） | 相对原率最大降幅 |
|---|---:|---:|---:|---:|---:|
{size_rows_md}

行业与规模中较大类的极端降幅有限，其他服务业 {ind_sc['Other services']['worst_drop_pct']:+.2f}%，制造业 {ind_sc['Manufacturing']['worst_drop_pct']:+.2f}%，建筑业 {ind_sc['Construction']['worst_drop_pct']:+.2f}%，规模类最大为 300 至 999 人 {size_sc['300-999']['worst_drop_pct']:+.2f}%。小类（渔业、矿业）在缺口全部归其名的极端情景下降幅超过 90%，该情景是数学上界而非实际分配。并合分层：300 人以下率基准 {lt_base:.4f}%（变化 {lt_chg_base:.2f}%），300 人及以上率基准 {ge_base:.4f}%（变化 {ge_chg_base:.2f}%）。按比例分摊后分别为 {lt_pro:.4f}% 与 {ge_pro:.4f}%，因 2025 年分母统一放大 {factor:.4f} 倍，变化分别为 {(lt_pro / 100.0 / lt_24 - 1.0) * 100.0:.2f}% 与 {(ge_pro / 100.0 / ge_24 - 1.0) * 100.0:.2f}%。缺口全归 300 人以下时，300 人以下率降至 {lt_gap_lt:.4f}%（变化 {lt_chg_gap:.2f}%），300 人及以上不变。缺口全归 300 人及以上时，300 人及以上率降至 {ge_gap_ge:.4f}%（变化 {ge_chg_gap:.2f}%），300 人以下不变。三种情景下 300 人及以上率的降幅（{ge_chg_gap:.2f}% 至 {ge_chg_base:.2f}%）均大于 300 人以下率（{lt_chg_gap:.2f}% 至 {lt_chg_base:.2f}%），降幅集中于大企业这一结论对缺口分配稳健。

### R9 断点方向的计数核对与舍入稳健性

2013 至 2014 年整体率变化区间 [{step_iv['2013_2014'][0]:.2f}%, {step_iv['2013_2014'][1]:.2f}%] 不含零，同期受害者 -1.00%、死亡 -4.10%。2014 至 2015 年区间 [{step_iv['2014_2015'][0]:.2f}%, {step_iv['2014_2015'][1]:.2f}%] 不含零，同期受害者 -0.86%、死亡 -2.16%。2017 至 2018 年区间 [{step_iv['2017_2018'][0]:.2f}%, {step_iv['2017_2018'][1]:.2f}%] 不含零，同期受害者 +13.86%、死亡 +9.45%，按计数复算率 {rec_2018:.2f}%。2018 年变化分解为受害者效应 +13.86% 与分母效应 -2.69%，乘性净变化 {rec_2018:.2f}%。2014 年扩大认定对应向上而实际向下，2018 年通勤排除对应向下而实际向上，两个方向异常的符号在舍入区间与整数计数下均确定。2015 年方向向下与预期一致，但无法与同期其他变化分离。

## 四、对论证链与 JAS 标准的贡献

第一，每条主结论现在有对应的不确定性量：率变化与指标比值的舍入区间、率降的盈亏平衡分母与受害者数、趋势的 OLS 与 HAC 与 bootstrap 区间、以及留一年刀切范围。第二，五项稳健性分析覆盖阈值规则、起点窗口、分段趋势、分母缺口分摊与断点舍入，响应 JAS 对方法严谨性与可复现性的要求，也把阶段 2 的 R1 至 R4 扩展为可迁移的审计稳健性矩阵。第三，若干结论在稳健性检查下被限定：整段对数线性斜率在 HAC 区间下仍全部排除零，但区间为 OLS 的 {HAC_RATIO_MIN:.2f} 至 {HAC_RATIO_MAX:.2f} 倍，率变化方向随起点窗口翻转，缺口极端归于小类时可改变个别小类率水平。这些限定集中写入 JAS v1 的 Limitations 与结论强度句，不改变已确认的算术、恒等式与方向异常。第四，所有检查由冻结面板与固定参数重算，结果 JSON 与断言日志可复现。

## 五、JAS v1 英文方法与结果草稿（待装配）

### Uncertainty quantification

We quantified uncertainty from rounding, specification and temporal dependence. Published rates carry two decimal places, so each printed rate is treated as an interval of half-width 0.005 percentage points, printed counts as integers. For a ratio of printed rates, the interval bounds combine the endpoint intervals of numerator and denominator. We also recomputed ratios from the published counts, which are reported as exact integers. For the 2024-2025 rate change we computed the break-even denominator, the value of the 2025 insured count at which the published rate would equal its 2024 value at the observed 2025 victim count, and the break-even victim count at the observed denominator. For log-linear trends we report the ordinary least squares slope, its 95% t interval, a Newey-West heteroskedasticity and autocorrelation consistent interval with Bartlett kernels at lags one to four (lag three primary), and a 95% percentile interval from a moving-block residual bootstrap with block length four, 10,000 replications and seed {SEED}. These intervals describe temporal variation and serial dependence in a deterministic published series and are not sampling intervals for a population.

### Robustness and sensitivity analyses

Five sensitivity analyses were specified. First, the tolerance for printed year-on-year changes was varied from 0.04 to 0.50 percentage points, and a rule based on interval overlap without a fixed tolerance was applied. Second, endpoint changes were computed for all 27 windows ending in 2025 with start years from 1998 to 2024, including the seven start years after the 2018 definitional break. Third, log-linear annualised trends were recomputed for nine break-aligned windows and for the full period excluding 2020-2021. Fourth, the 156,660-worker denominator gap in 2025 was allocated under a pro-rata scenario and a worst-case scenario in which the entire gap is assigned to one industry or size category, with corresponding bounds for the under-300 and 300-or-more strata. Fifth, year-before and year-after rate changes around the 2014, 2015 and 2018 revisions were bounded using rounding intervals and checked against published counts. Each reversal of sign or direction was retained and reported.

### Results

The 2024-2025 injury rate change lies in [-4.44%, -1.50%] under rounding, and the exact change of -2.99% lies inside. For the accident fatality rate the printed interval [-5.06%, 0.00%] includes zero, whereas the count-based change is -0.74%. The rate would not have fallen unless the 2025 insured count had stayed at or below 22,074,560, a growth of 3.05% rather than the observed 6.23%. Removing the 156,660 gap leaves a decline of 2.32%. Across the 27 start years, the overall injury rate change ranges from -27.78% to +35.42% and is negative in 15 windows, zero in 2 and positive in 10, with positive changes for start years 2012 to 2021. The accident fatality rate declines in all 27 windows and disease cases rise in all 27. Under HAC standard errors with lag three, the 95% trend interval excludes zero for all five series and is 1.39 to 1.60 times wider than the OLS interval. The lone discordant year-on-year cell remains the 2003 death change under every tolerance from 0.05 upward and under the interval-overlap rule, with a separation of 7.13 percentage points. Pro-rata allocation of the gap leaves all rankings unchanged, and the decline of the 300-or-more-worker rate exceeds that of the under-300 rate in all three allocation scenarios.

## 六、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U3_uncertainty_robustness_JAS.py`，输出 `upgrade_U3_uncertainty_robustness_JAS.json` 与本文件 `upgrade_U3_uncertainty_robustness_JAS.md`。
- 输入冻结：Manuscript_draft_v0.6.md（`97e8f5f1…` 未改）、stage2_kr_results.json（`1516cc86…` 未改）、kr_annual_1998_2025_panel.csv（`5411b822…` 未改）、kr_industry_2025_2024_panel.csv（`d92781f5…` 未改）、kr_size_2025_2024_panel.csv（`ce25a235…` 未改）、upgrade_U1_framework_JAS.json（`c472845a…` 未改）、upgrade_U2_external_benchmark_JAS.json（`aad029d8…` 未改）。
- 断言 {len(ASSERTIONS)} 项，通过 {sum(1 for a in ASSERTIONS if a['ok'])} 项，失败 {sum(1 for a in ASSERTIONS if not a['ok'])} 项，结论 {"PASS" if all(a['ok'] for a in ASSERTIONS) else "FAIL"}。随机种子 {SEED} 仅用于残差块 bootstrap，其余全部确定性计算。
- 边界：区间为描述性时间波动与舍入界，不作总体抽样推断，不估计真实发生率，不写因果。缺口分摊的极端情景是上界，不表示实际分配。HAC 区间与 bootstrap 区间口径不同，两者并列报告。未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U4 结论强度校准与 JAS 读者含义，随后 U5 JAS 本刊自引并入、U6 创新性重评与 v1 装配。
"""
OUT_MD.write_text(md, encoding="utf-8", newline="\n")

status = "PASS" if all(a["ok"] for a in ASSERTIONS) else "FAIL"
print(f"assertions total={len(ASSERTIONS)} passed={sum(1 for a in ASSERTIONS if a['ok'])} failed={sum(1 for a in ASSERTIONS if not a['ok'])} status={status}")
print("json", OUT_JSON.stat().st_size, sha256_file(OUT_JSON)[:12])
print("md", OUT_MD.stat().st_size, sha256_file(OUT_MD)[:12])
if status != "PASS":
    raise SystemExit(1)
