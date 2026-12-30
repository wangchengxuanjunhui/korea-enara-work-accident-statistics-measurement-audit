# -*- coding: utf-8 -*-
"""Exploratory recomputation for R-07 U9 numbers reconciliation."""
import csv, json, math, pathlib
import numpy as np
from scipy import stats

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
R07 = BASE / "_src" / "round027_korea" / "stage3" / "retreat_r07"

def load_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

rows = load_csv(S2 / "kr_annual_1998_2025_panel.csv")
print("rows", len(rows), "series", sorted(set(r["series_code"] for r in rows)))
levels, yoys = {}, {}
for r in rows:
    code, y = r["series_code"], int(r["year"])
    if code.endswith("_YOY"):
        yoys.setdefault(code, {})[y] = r
    else:
        levels.setdefault(code, {})[y] = float(r["value"])

# --- operator R ---
HALF = {"RATE": 0.005, "LT300_RATE": 0.005, "FATAL_RATE_10K": 0.005, "DEATHS": 0.5, "DISEASE": 0.5}
H_PRINTED = 0.1
cells = []
YMAP = {"RATE": "RATE_YOY", "LT300_RATE": "LT300_YOY", "FATAL_RATE_10K": "FATAL_RATE_YOY", "DEATHS": "DEATHS_YOY", "DISEASE": "DISEASE_YOY"}
for code in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]:
    ycode = YMAP[code]
    for y in sorted(yoys[ycode]):
        r = yoys[ycode][y]
        flag = r.get("yoy_flag", "")
        if flag == "no_base_year" or r.get("yoy_printed", "") in ("", None):
            continue
        x0, x1 = levels[code][y - 1], levels[code][y]
        d0 = d1 = HALF[code]
        rec = float(r["yoy_recomputed_from_levels"])
        p = float(r["yoy_printed"])
        lo = 100.0 * ((x1 - d1) / (x0 + d0) - 1.0)
        hi = 100.0 * ((x1 + d1) / (x0 - d0) - 1.0)
        sep = max(0.0, (p - H_PRINTED / 2.0) - hi, lo - (p + H_PRINTED / 2.0))
        bound = H_PRINTED / 2.0 + max(abs(rec - lo), abs(hi - rec))
        cells.append(dict(series=code, year=y, printed=p, rec=rec, lo=lo, hi=hi, sep=sep, bound=bound, ok=(sep == 0.0)))
print("operator R cells", len(cells), "consistent", sum(c["ok"] for c in cells))
flags = [c for c in cells if not c["ok"]]
print("flags", flags)
cc = [c for c in cells if c["series"] in ("DEATHS", "DISEASE")]
rc = [c for c in cells if c["series"] in ("RATE", "LT300_RATE", "FATAL_RATE_10K")]
print("count cells", len(cc), "consistent", sum(c["ok"] for c in cc), "max bound", max(c["bound"] for c in cc if c["ok"]))
print("rate cells", len(rc), "consistent", sum(c["ok"] for c in rc))
b = sorted(c["bound"] for c in rc)
print("rate bound median", b[len(b)//2], "max", max(b), "at", max(rc, key=lambda c: c["bound"]))

# --- operator D ---
V0, V1 = levels["RATE"][2024], levels["RATE"][2025]
for y in [2024, 2025]:
    pass
print("rate levels 2024,2025", V0, V1)

# counts from annual report panel: use industry Total row
ind = load_csv(S2 / "kr_industry_2025_2024_panel.csv")
total = [r for r in ind if r["industry_en"] == "Total"][0]
print("total row", {k: v for k, v in total.items() if k in ("industry_en", "insured_2025", "insured_2024", "victims_2025", "victims_2024", "deaths_2025", "deaths_2024")})
v0, v1 = float(total["victims_2024"]), float(total["victims_2025"])
n0, n1 = float(total["insured_2024"]), float(total["insured_2025"])
r0, r1 = 100 * v0 / n0, 100 * v1 / n1
print("recomputed rates", r0, r1)
print("ratios", v1/v0, n1/n0, r1/r0)
print("effects", (v1/v0-1)*100, (1/(n1/n0)-1)*100, (r1/r0-1)*100)
print("log", 100*math.log(v1/v0), -100*math.log(n1/n0), 100*math.log(r1/r0))
print("shares", 100*math.log(v1/v0)/(100*math.log(r1/r0)), -100*math.log(n1/n0)/(100*math.log(r1/r0)))
print("cf", 100*v1/n0, (100*v1/n0)/r0*100-100, (100*v1/n0)/0.67*100-100)

# --- endpoints ---
def ep(code, a, b):
    return (levels[code][b]/levels[code][a]-1)*100
for code, a, b in [("RATE",1998,2025),("RATE",2002,2025),("RATE",2011,2025),("RATE",2019,2022),("LT300_RATE",1998,2025),("FATAL_RATE_10K",1998,2025),("DEATHS",1998,2025),("DEATHS",2024,2025),("DISEASE",1998,2025)]:
    print(code, a, b, round(ep(code,a,b),2))

# --- OLS/HAC/jackknife ---
def ols_trend(years, vals):
    y = np.array(years, float); x = np.log(np.array(vals, float))
    X = np.column_stack([np.ones_like(y), y])
    beta, res, *_ = np.linalg.lstsq(X, x, rcond=None)
    n = len(y); k = 2
    e = x - X @ beta
    s2 = (e @ e) / (n - k)
    XtX_inv = np.linalg.inv(X.T @ X)
    se = math.sqrt(s2 * XtX_inv[1, 1])
    tcrit = stats.t.ppf(0.975, n - k)
    b = beta[1]
    return (math.exp(b)-1)*100, (math.exp(b - tcrit*se)-1)*100, (math.exp(b + tcrit*se)-1)*100, se, e, X, XtX_inv

for code in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]:
    ys = sorted(levels[code])
    vals = [levels[code][y] for y in ys]
    ann, lo, hi, se, e, X, XtX_inv = ols_trend(ys, vals)
    # HAC lag 3
    n = len(ys); b_hat = None
    x = np.log(np.array(vals)); yv = np.array(ys, float)
    beta = np.linalg.lstsq(X, x, rcond=None)[0]
    u = x - X @ beta
    S = np.zeros((2,2))
    for i in range(n):
        S += np.outer(X[i], X[i]) * u[i]**2
    L = 3
    for l in range(1, L+1):
        w = 1 - l/(L+1)
        G = np.zeros((2,2))
        for i in range(l, n):
            G += np.outer(X[i], X[i-l]) * u[i] * u[i-l]
        S += w * (G + G.T)
    V = XtX_inv @ S @ XtX_inv
    se_h = math.sqrt(V[1,1])
    tcrit = stats.t.ppf(0.975, n-2)
    bh = beta[1]
    hac = ((math.exp(bh - tcrit*se_h)-1)*100, (math.exp(bh + tcrit*se_h)-1)*100)
    # jackknife
    jk = []
    for j in range(n):
        ys2 = ys[:j] + ys[j+1:]; vs2 = vals[:j] + vals[j+1:]
        ann2, *_ = ols_trend(ys2, vs2)
        jk.append(ann2)
    print(code, "ann", round(ann,2), "OLS", round(lo,2), round(hi,2), "HAC", round(hac[0],2), round(hac[1],2), "ratio", round((hac[1]-hac[0])/(hi-lo),2), "JK", round(min(jk),2), round(max(jk),2), "maxdev", round(max(abs(j-ann) for j in jk),2))
