# -*- coding: utf-8 -*-
import csv, json, math, pathlib
import numpy as np

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
STAGE2 = BASE.parent / "阶段2-B-韩国工作事故统计测量审计"
PANEL = STAGE2 / "kr_annual_1998_2025_panel.csv"
rows = list(csv.DictReader(PANEL.open(encoding="utf-8")))
levels = {}
for r in rows:
    if not r["series_code"].endswith("_YOY"):
        levels.setdefault(r["series_code"], {})[int(r["year"])] = float(r["value"])
CODES = ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]
T_CRIT_DF26 = 2.0555

def ols_log_trend(years, vals):
    x = np.array(years, dtype=float)
    y = np.log(np.array(vals, dtype=float))
    n = len(x)
    xm = x.mean(); ym = y.mean()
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
    S = float((h ** 2).sum())
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)
        S += 2.0 * w * float((h[l:] * h[:-l]).sum())
    return math.sqrt(S / (sxx ** 2))

def ann_pct(b):
    return (math.exp(b) - 1.0) * 100.0

out = {}
for code in CODES:
    yrs = sorted(levels[code])
    fit = ols_log_trend(yrs, [levels[code][y] for y in yrs])
    b = fit["beta"]; se = fit["se_ols"]
    ci_ols = (ann_pct(b - T_CRIT_DF26 * se), ann_pct(b + T_CRIT_DF26 * se))
    grid = {}
    for lag in range(1, 5):
        hse = nw_se(fit["x"], fit["resid"], fit["sxx"], lag)
        grid[str(lag)] = [ann_pct(b - 1.96 * hse), ann_pct(b + 1.96 * hse)]
    h3 = nw_se(fit["x"], fit["resid"], fit["sxx"], 3)
    ci_hac3 = [ann_pct(b - 1.96 * h3), ann_pct(b + 1.96 * h3)]
    width_ols = ci_ols[1] - ci_ols[0]
    width_hac3 = ci_hac3[1] - ci_hac3[0]
    out[code] = {
        "annualized": ann_pct(b),
        "se_ols": se,
        "ci95_ols": [ci_ols[0], ci_ols[1]],
        "hac_se3": h3,
        "hac_lag3_ci95": ci_hac3,
        "hac_grid": grid,
        "hac_over_ols": width_hac3 / width_ols,
        "hac_width": width_hac3,
        "ols_width": width_ols,
        "excl_zero_hac3": (ci_hac3[0] > 0 or ci_hac3[1] < 0),
    }
print(json.dumps(out, indent=2))
print("ratio_min", min(v["hac_over_ols"] for v in out.values()))
print("ratio_max", max(v["hac_over_ols"] for v in out.values()))
print("excl_count", sum(1 for v in out.values() if v["excl_zero_hac3"]))
for c in CODES:
    print(c, "hac3", [round(x, 2) for x in out[c]["hac_lag3_ci95"]],
          "grid", {k: [round(x, 2) for x in v] for k, v in out[c]["hac_grid"].items()},
          "ratio", round(out[c]["hac_over_ols"], 3))
try:
    import statsmodels.api as sm
    print("statsmodels available", sm.__version__)
except Exception as e:
    print("statsmodels na", e)
