# -*- coding: utf-8 -*-
"""Generate the three 600-dpi manuscript figures for the round-027 Korea
work accident statistics measurement audit.

Inputs are the frozen Stage 2 panels and results JSON in
阶段2-B-韩国工作事故统计测量审计. Outputs go to
阶段3-B-韩国工作事故统计测量审计/figures/.
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import Patch
import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
FIG = S3 / "figures"
FIG.mkdir(parents=True, exist_ok=True)

W = 4016.0 / 600.0

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 8.0,
        "axes.titlesize": 8.8,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.2,
        "ytick.labelsize": 7.2,
        "legend.fontsize": 7.0,
        "axes.linewidth": 0.8,
        "savefig.dpi": 600,
        "figure.dpi": 600,
    }
)

C_RATE = "#0072B2"
C_LT = "#009E73"
C_FAT = "#7A3B2E"
C_DEATH = "#4C4C4C"
C_DIS = "#CC79A7"
C_BLUE = "#1F4E79"
C_ORANGE = "#D55E00"
C_GREEN = "#009E73"
C_GRAY = "#777777"
C_ZERO = "#999999"


def read_csv(name: str) -> list[dict[str, str]]:
    with open(S2 / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(fig: plt.Figure, stem: str) -> tuple[Path, Path]:
    png = FIG / f"{stem}.png"
    tif = FIG / f"{stem}.tif"
    tmp = FIG / f"_tmp_{stem}.png"
    fig.savefig(tmp, dpi=600, facecolor="white")
    im = Image.open(tmp).convert("RGB")
    im.save(png, dpi=(600, 600))
    im.save(tif, compression="tiff_lzw", dpi=(600, 600))
    tmp.unlink()
    return png, tif


def panel_label(ax: plt.Axes, letter: str, title: str) -> None:
    ax.set_title(f"{letter}  {title}", loc="left", fontweight="bold", pad=4)


def add_breaks(ax: plt.Axes, years: list[int], label: bool = False) -> None:
    for i, y in enumerate(years):
        ax.axvline(
            y,
            color=C_GRAY,
            lw=0.65,
            ls=(0, (2.2, 1.8)),
            zorder=1,
            label="Break marker" if (label and i == 0) else None,
        )


annual = read_csv("kr_annual_1998_2025_panel.csv")
res = json.loads((S2 / "stage2_kr_results.json").read_text(encoding="utf-8"))

series: dict[str, dict[int, float]] = {}
for row in annual:
    code = row["series_code"]
    if code in {"RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"}:
        series.setdefault(code, {})[int(row["year"])] = float(row["value"])

YEARS = list(range(1998, 2026))
for code in ("RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"):
    assert sorted(series[code]) == YEARS, code

rate = [series["RATE"][y] for y in YEARS]
lt300 = [series["LT300_RATE"][y] for y in YEARS]
fatal = [series["FATAL_RATE_10K"][y] for y in YEARS]
deaths = [series["DEATHS"][y] for y in YEARS]
disease = [series["DISEASE"][y] for y in YEARS]

assert rate[0] == 0.68 and rate[5] == 0.90 and rate[19] == 0.48 and rate[-1] == 0.65
assert fatal[0] == 2.19 and fatal[-1] == 0.38
assert deaths[0] == 2212 and max(deaths) == 2748 and deaths[18] == 1777 and deaths[-1] == 2248
assert disease[0] == 1838 and disease[-1] == 33825

BREAKS = [2002, 2011, 2014, 2015, 2018]

# ================================================================== Figure 1
fig, axes = plt.subplots(4, 1, figsize=(W, 10.4), sharex=True)
fig.subplots_adjust(left=0.105, right=0.965, top=0.952, bottom=0.060, hspace=0.40)

# Panel A
ax = axes[0]
add_breaks(ax, BREAKS, label=True)
ax.plot(YEARS, rate, color=C_RATE, lw=1.25, marker="o", ms=2.1, mfc="white", mew=0.55,
        zorder=3, label="Overall injury rate")
ax.plot(YEARS, lt300, color=C_LT, lw=1.25, marker="s", ms=2.0, mfc="white", mew=0.55,
        zorder=3, label="Rate, <300 workers")
ax.plot([2025], [rate[-1]], marker="o", ms=5.0, mfc="white", mec=C_RATE, mew=1.2, zorder=5)
ax.plot([2025], [lt300[-1]], marker="s", ms=4.6, mfc="white", mec=C_LT, mew=1.2, zorder=5)
ax.annotate("0.90 peak\n(2003)", xy=(2003, 0.90), xytext=(2004.2, 0.955), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("0.48 low\n(2017)", xy=(2017, 0.48), xytext=(2013.4, 0.405), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("0.65\n(2025)", xy=(2025, 0.65), xytext=(2025.35, 0.645), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.annotate("0.70\n(2025)", xy=(2025, 0.70), xytext=(2025.35, 0.755), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.set_ylim(0.34, 1.08)
ax.set_ylabel("Injury rate (%)")
ax.set_xlim(1997.45, 2027.0)
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "A", "Overall injury rate and rate for establishments with fewer than 300 workers")
ax.legend(loc="upper right", ncol=3, frameon=False, handlelength=1.7, columnspacing=1.0,
          bbox_to_anchor=(1.0, 0.98))

# Panel B
ax = axes[1]
add_breaks(ax, BREAKS)
ax.plot(YEARS, fatal, color=C_FAT, lw=1.25, marker="o", ms=2.1, mfc="white", mew=0.55, zorder=3)
ax.plot([2025], [fatal[-1]], marker="o", ms=5.0, mfc="white", mec=C_FAT, mew=1.2, zorder=5)
ax.annotate("2.19\n(1998)", xy=(1998, 2.19), xytext=(1998.35, 2.13), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.annotate("1.14\n(2002 basis break)", xy=(2002, 1.14), xytext=(2002.7, 1.50), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("0.38\n(2025)", xy=(2025, 0.38), xytext=(2025.35, 0.50), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.set_ylim(0, 2.45)
ax.set_ylabel("Accident fatalities\nper 10,000 insured")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "B", "Accident fatality rate")

# Panel C
ax = axes[2]
add_breaks(ax, BREAKS)
ax.plot(YEARS, deaths, color=C_DEATH, lw=1.25, marker="o", ms=2.1, mfc="white", mew=0.55, zorder=3)
ax.plot([2025], [deaths[-1]], marker="o", ms=5.0, mfc="white", mec=C_DEATH, mew=1.2, zorder=5)
ax.annotate("2,748 peak\n(2001)", xy=(2001, 2748), xytext=(2002.2, 2870), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("1,777 low\n(2016)", xy=(2016, 1777), xytext=(2012.7, 1635), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("2,248\n(2025)", xy=(2025, 2248), xytext=(2025.35, 2365), fontsize=6.4,
            ha="left", va="center", color="#222222")
ax.annotate("2018 +9.45%", xy=(2018, 2142), xytext=(2018.1, 2590), fontsize=6.2,
            ha="left", va="center", color="#222222")
ax.set_ylim(1500, 3050)
ax.set_ylabel("Deaths (n)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "C", "Deaths")

# Panel D
ax = axes[3]
add_breaks(ax, BREAKS)
ax.plot(YEARS, disease, color=C_DIS, lw=1.25, marker="o", ms=2.1, mfc="white", mew=0.55, zorder=3)
ax.plot([2025], [disease[-1]], marker="o", ms=5.0, mfc="white", mec=C_DIS, mew=1.2, zorder=5)
ax.annotate("1,838\n(1998)", xy=(1998, 1838), xytext=(1998.4, 5100), fontsize=6.4,
            ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.annotate("33,825\n(2025; +1,740.32% from 1998)", xy=(2025, 33825), xytext=(2016.0, 31500),
            fontsize=6.4, ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.set_ylim(0, 38500)
ax.set_ylabel("Occupational\ndisease cases (n)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.set_xlabel("Year")
ax.set_xticks([1998, 2002, 2006, 2010, 2014, 2018, 2022, 2025])
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "D", "Occupational disease cases")

f1_stem = "Figure1_Korea_annual_series_breaks"
save(fig, f1_stem)
plt.close(fig)

src1 = FIG / "Figure1_source.csv"
with open(src1, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "year", "series", "value", "flag"])
    for r in annual:
        code = r["series_code"]
        y = int(r["year"])
        if code == "RATE":
            w.writerow(["A", y, "overall_injury_rate_pct", r["value"], ""])
        elif code == "LT300_RATE":
            w.writerow(["A", y, "injury_rate_lt300_pct", r["value"], ""])
        elif code == "FATAL_RATE_10K":
            flag = "pre_revision_basis" if y == 2002 else ""
            w.writerow(["B", y, "accident_fatality_rate_per_10000", r["value"], flag])
        elif code == "DEATHS":
            flag = "pre_revision_basis" if y == 2002 else ("post_revision_basis" if y == 2003 else "")
            w.writerow(["C", y, "deaths_n", r["value"], flag])
        elif code == "DISEASE":
            w.writerow(["D", y, "occupational_disease_cases_n", r["value"], ""])

# ================================================================== Figure 2
a = res["annual2025"]
sv = a["selected_values"]
v24, v25 = sv["재해자수_2024"], sv["재해자수_2025"]
i24, i25 = sv["가입자수_2024"], sv["가입자수_2025"]
rate24_printed, rate25_printed = 0.67, 0.65
r24_prec, r25_prec = v24 / i24 * 100, v25 / i25 * 100
cf = v25 / i24 * 100
idx_v = v25 / v24 * 100
idx_i = i25 / i24 * 100
idx_r = rate25_printed / rate24_printed * 100
log_v = math.log(v25 / v24) * 100
log_d = -math.log(i25 / i24) * 100
log_net = log_v + log_d
gap25 = sv["가입자수_2025"] - a["closure"]["workers_2025_industry_sum"]

assert (v24, v25, i24, i25) == (142771.0, 147130.0, 21420560.0, 22754436.0)
assert abs(r24_prec - 0.6665) < 0.00005 and abs(r25_prec - 0.6466) < 0.00005
assert abs(cf - 0.6869) < 0.00005 and gap25 == 156660
assert abs(idx_v - 103.05) < 0.02 and abs(idx_i - 106.23) < 0.02 and abs(idx_r - 97.01) < 0.02
assert abs(log_v - 3.01) < 0.02 and abs(log_d + 6.04) < 0.02 and abs(log_net + 3.04) < 0.02

fig, axes = plt.subplots(3, 1, figsize=(W, 9.2))
fig.subplots_adjust(left=0.225, right=0.975, top=0.952, bottom=0.070, hspace=0.48)

# Panel A
ax = axes[0]
cats = ["Injured workers\n142,771 to 147,130", "Insured workers\n21,420,560 to 22,754,436",
        "Published injury rate\n0.67% to 0.65%"]
vals = [idx_v, idx_i, idx_r]
colors = [C_GREEN if x >= 100 else C_ORANGE for x in vals]
ypos = np.arange(len(cats))[::-1]
ax.barh(ypos, [x - 90 for x in vals], left=90, color=colors, height=0.52, edgecolor="white", zorder=3)
ax.axvline(100, color="#333333", lw=0.9, zorder=4)
ax.set_yticks(ypos)
ax.set_yticklabels(cats, fontsize=6.9)
ax.set_xlim(88, 112)
ax.set_xlabel("Index, 2024 = 100")
for yp, xv, lab in zip(ypos, vals, ["103.05 (+3.05%)", "106.23 (+6.23%)", "97.01 (-2.99%)"]):
    if xv >= 100:
        ax.text(xv + 0.35, yp, lab, ha="left", va="center", fontsize=6.7, color="#222222")
    else:
        ax.text(xv - 3.0, yp + 0.34, lab, ha="center", va="bottom", fontsize=6.7, color="#222222")
ax.grid(axis="x", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "A", "Victims, insured workers and published injury rate, 2024 to 2025")

# Panel B
ax = axes[1]
x = np.arange(3)
vals_b = [log_v, log_d, log_net]
cols_b = [C_BLUE, C_ORANGE, "#555555"]
ax.bar(x, vals_b, color=cols_b, width=0.55, edgecolor="white", zorder=3)
ax.axhline(0, color="#333333", lw=0.8, zorder=4)
ax.set_xticks(x)
ax.set_xticklabels(["Victim effect\n(+3.05%)", "Denominator effect\n(-5.86%)", "Net change\n(-2.99%)"])
ax.set_ylim(-8.0, 5.0)
ax.set_ylabel("Log contribution (%)")
for xi, v in zip(x, vals_b):
    ax.text(xi, v + (0.30 if v >= 0 else -0.30), f"{v:+.2f}", ha="center",
            va="bottom" if v >= 0 else "top", fontsize=6.6, color="#222222")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "B", "Log decomposition and counterfactual injury rate")
main_pos = ax.get_position()
ax.set_position([main_pos.x0, main_pos.y0, main_pos.width * 0.62, main_pos.height])
ax.set_xlim(-0.55, 2.55)

ins = fig.add_axes([
    main_pos.x0 + main_pos.width * 0.67,
    main_pos.y0 + main_pos.height * 0.14,
    main_pos.width * 0.32,
    main_pos.height * 0.74,
])
cf_labels = ["2024\nprecise", "2025\nprecise", "2025\ncounterfactual"]
cf_vals = [r24_prec, r25_prec, cf]
cf_cols = [C_BLUE, C_GREEN, C_ORANGE]
ins.bar(np.arange(3), cf_vals, color=cf_cols, width=0.58, edgecolor="white", zorder=3)
ins.set_ylim(0.60, 0.72)
ins.set_xticks(np.arange(3))
ins.set_xticklabels(cf_labels, fontsize=5.9)
ins.set_yticks([0.60, 0.64, 0.68, 0.72])
ins.tick_params(axis="y", labelsize=5.8)
for xi, v in enumerate(cf_vals):
    ins.text(xi, v + 0.0012, f"{v:.4f}", ha="center", va="bottom", fontsize=5.8, color="#222222")
ins.set_title("Injury rate (%)", fontsize=6.4, pad=2)
ins.grid(axis="y", color="#DDDDDD", lw=0.4, zorder=0)
ins.spines[["top", "right"]].set_visible(False)

# Panel C
ax = axes[2]
gap_labels = ["Industry\n2024", "Size\n2024", "Industry\n2025", "Size\n2025"]
gap_vals = [0, 0, gap25, gap25]
x = np.arange(4)
cols = [C_ZERO, C_ZERO, C_ORANGE, C_ORANGE]
ax.bar(x, gap_vals, color=cols, width=0.55, edgecolor="white", zorder=3)
ax.set_xticks(x)
ax.set_xticklabels(gap_labels)
ax.set_ylim(0, 185000)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax.set_ylabel("Published total minus\ncomponent sum (workers)")
for xi, v in enumerate(gap_vals):
    if v == 0:
        ax.text(xi, 4200, "0\n(exact closure)", ha="center", va="bottom", fontsize=6.4, color="#222222")
    else:
        ax.text(xi, v + 4200, "156,660\n(0.69%)", ha="center", va="bottom", fontsize=6.4, color="#222222")
ax.text(0.02, 0.58,
        "2025: 22,754,436 - 22,597,776 = 156,660\nVictims and deaths closed exactly in both years",
        transform=ax.transAxes, ha="left", va="center", fontsize=6.3, color="#333333",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#CCCCCC", lw=0.5))
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "C", "Gap between component sums and the published insured total")

f2_stem = "Figure2_Korea_rate_decline_denominator_closure"
save(fig, f2_stem)
plt.close(fig)

src2 = FIG / "Figure2_source.csv"
with open(src2, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "metric", "period_or_year", "value", "unit", "note"])
    w.writerow(["A", "injured_workers", "2024", "142771", "persons", "published"])
    w.writerow(["A", "injured_workers", "2025", "147130", "persons", "published"])
    w.writerow(["A", "insured_workers", "2024", "21420560", "persons", "published"])
    w.writerow(["A", "insured_workers", "2025", "22754436", "persons", "published"])
    w.writerow(["A", "published_injury_rate", "2024", "0.67", "percent", "printed"])
    w.writerow(["A", "published_injury_rate", "2025", "0.65", "percent", "printed"])
    w.writerow(["A", "index_2025_base_2024", "injured_workers", f"{idx_v:.2f}", "index", ""])
    w.writerow(["A", "index_2025_base_2024", "insured_workers", f"{idx_i:.2f}", "index", ""])
    w.writerow(["A", "index_2025_base_2024", "published_injury_rate", f"{idx_r:.2f}", "index", ""])
    w.writerow(["B", "log_victim_effect", "2024-2025", f"{log_v:.4f}", "percent", "ln(victim ratio) x 100"])
    w.writerow(["B", "log_denominator_effect", "2024-2025", f"{log_d:.4f}", "percent", "-ln(insured ratio) x 100"])
    w.writerow(["B", "log_net_change", "2024-2025", f"{log_net:.4f}", "percent", "sum of log contributions"])
    w.writerow(["B", "recomputed_injury_rate", "2024", f"{r24_prec:.4f}", "percent", "precision"])
    w.writerow(["B", "recomputed_injury_rate", "2025", f"{r25_prec:.4f}", "percent", "precision"])
    w.writerow(["B", "counterfactual_rate_2025", "2025", f"{cf:.4f}", "percent", "2025 victims / 2024 insured"])
    w.writerow(["C", "insured_gap_industry", "2024", "0", "workers", "exact closure"])
    w.writerow(["C", "insured_gap_size", "2024", "0", "workers", "exact closure"])
    w.writerow(["C", "insured_gap_industry", "2025", "156660", "workers", "0.69% of total"])
    w.writerow(["C", "insured_gap_size", "2025", "156660", "workers", "0.69% of total"])
    w.writerow(["C", "published_insured_total", "2025", "22754436", "workers", "published"])
    w.writerow(["C", "component_insured_sum", "2025", "22597776", "workers", "industry and size"])

# ================================================================== Figure 3
e = res["robustness"]["R4_external_comparators"]
q = e["quarterly_2026"]
allcause_printed = e["indicator_8102_2025_allcause_fatality_rate_10k"]
accident_printed = e["indicator_1514_2025_accident_fatality_rate_10k"]
allcause_recomp = sv["사망자수_2025"] / sv["가입자수_2025"] * 10000
accident_recomp = sv["사고사망자수_2025"] / sv["가입자수_2025"] * 10000
ratio_printed = e["ratio_allcause_to_accident_printed"]
ratio_recomp = e["ratio_allcause_to_accident_recomputed"]
assert (allcause_printed, accident_printed) == (0.99, 0.38)
assert abs(allcause_recomp - 0.9880) < 0.0001 and abs(accident_recomp - 0.3832) < 0.0001
assert abs(ratio_printed - 2.6) < 0.01 and abs(ratio_recomp - 2.58) < 0.02

fig, axes = plt.subplots(3, 1, figsize=(W, 9.2))
fig.subplots_adjust(left=0.115, right=0.975, top=0.952, bottom=0.070, hspace=0.48)

# Panel A
ax = axes[0]
x = np.arange(2)
printed_vals = [allcause_printed, accident_printed]
recomp_vals = [allcause_recomp, accident_recomp]
ax.bar(x, printed_vals, width=0.52, color=[C_BLUE, C_FAT], zorder=3)
ax.set_xticks(x)
ax.set_xticklabels(["Indicator 8102\nall-cause occupational deaths", "Indicator 1514\naccident deaths"])
ax.set_ylim(0, 1.30)
ax.set_ylabel("Fatalities per 10,000 insured")
for xi, v1, v2 in zip(x, printed_vals, recomp_vals):
    ax.text(xi, v1 + 0.035, f"{v1:.2f}\n({v2:.4f} recomputed)", ha="center", va="bottom", fontsize=6.4)
ax.text(0.5, 1.225,
        "Shared denominator 22,754,436; numerators 2,248 vs 872\nRatio all-cause to accident: 2.6 printed, 2.58 recomputed",
        ha="center", va="center", fontsize=6.0, color="#222222", linespacing=1.25)
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "A", "2025 fatality rates in indicator 8102 and indicator 1514")

# Panel B
ax = axes[1]
q2 = [float(q["q2"]["재해자수"].replace(",", "")), float(q["q2"]["사망자수"].replace(",", "")),
      float(q["q2"]["질병재해자수"].replace(",", ""))]
q3 = [float(q["q3"]["재해자수"].replace(",", "")), float(q["q3"]["사망자수"].replace(",", "")),
      float(q["q3"]["질병재해자수"].replace(",", ""))]
assert q2 == [75872.0, 1049.0, 20419.0] and q3 == [118028.0, 1564.0, 31496.0]
x = np.arange(3)
w = 0.34
ax.bar(x - w / 2, [v / 1000 for v in q2], width=w, color=C_BLUE, label="Q2 cumulative (web narrative)",
       zorder=3)
ax.bar(x + w / 2, [v / 1000 for v in q3], width=w, color=C_ORANGE, label="Q3 cumulative (latest attachment)",
       zorder=3)
ax.set_xticks(x)
ax.set_xticklabels(["Injured workers", "Deaths", "Disease cases"])
ax.set_ylim(0, 160)
ax.set_ylabel("Cumulative count (thousands)")
for xi, v2, v3 in zip(x, q2, q3):
    ax.text(xi - w / 2, v2 / 1000 + 1.2, f"{v2:,.0f}", ha="center", va="bottom", fontsize=6.3)
    ax.text(xi + w / 2, v3 / 1000 + 1.2, f"{v3:,.0f}", ha="center", va="bottom", fontsize=6.3)
ax.legend(loc="upper left", frameon=False, fontsize=6.3, ncol=2, handlelength=1.3,
          columnspacing=0.8, bbox_to_anchor=(0.0, 1.01))
ax.text(0.985, 0.44, "Webpage last updated 8 December 2026\nQ3 attachment released 9 December 2026",
        transform=ax.transAxes, ha="right", va="top", fontsize=6.2, color="#333333")
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "B", "2026 cumulative reports and the 1514 webpage narrative")

ins = ax.inset_axes([0.39, 0.55, 0.22, 0.31])
q2_rate, q3_rate = float(q["q2"]["재해율"]), float(q["q3"]["재해율"])
assert (q2_rate, q3_rate) == (0.32, 0.50)
ins.bar([0, 1], [q2_rate, q3_rate], color=[C_BLUE, C_ORANGE], width=0.55, zorder=3)
ins.set_ylim(0, 0.62)
ins.set_xticks([0, 1])
ins.set_xticklabels(["Q2", "Q3"], fontsize=6.1)
ins.tick_params(axis="y", labelsize=5.8)
for xi, v in enumerate([q2_rate, q3_rate]):
    ins.text(xi, v + 0.02, f"{v:.2f}%", ha="center", va="bottom", fontsize=6.0)
ins.set_title("Injury rate (%)", fontsize=6.4, pad=2)
ins.grid(axis="y", color="#DDDDDD", lw=0.4, zorder=0)
ins.spines[["top", "right"]].set_visible(False)

# Panel C
ax = axes[2]
rule_labels = ["2014\nInjury ascertainment", "2015\nDeath definition", "2018\nCommuting exclusion"]
rate_changes = [-10.17, -5.66, 12.50]
victim_changes = [-1.00, -0.86, 13.86]
death_changes = [-4.10, -2.16, 9.45]
x = np.arange(3)
w = 0.24
ax.bar(x - w, rate_changes, width=w, color=C_RATE, label="Injury rate", zorder=3)
ax.bar(x, victim_changes, width=w, color=C_GREEN, label="Victims", zorder=3)
ax.bar(x + w, death_changes, width=w, color=C_FAT, label="Deaths", zorder=3)
ax.axhline(0, color="#333333", lw=0.8, zorder=4)
ax.set_xticks(x)
ax.set_xticklabels(rule_labels)
ax.set_ylim(-14.5, 19.5)
ax.set_ylabel("Year-on-year change (%)")
for xi, vals in zip(x, zip(rate_changes, victim_changes, death_changes)):
    for off, v in zip((-w, 0, w), vals):
        ax.text(xi + off, v + (0.45 if v >= 0 else -0.45), f"{v:+.2f}",
                ha="center", va="bottom" if v >= 0 else "top", fontsize=5.9, color="#222222")
ax.annotate("Increase opposite to\nthe commuting exclusion", xy=(2.0, 13.86), xytext=(1.40, 17.0),
            fontsize=6.2, ha="left", va="center", color="#222222",
            arrowprops=dict(arrowstyle="-", lw=0.55, color="#555555"))
ax.legend(loc="lower right", frameon=False, ncol=3, handlelength=1.4, columnspacing=1.0)
ax.grid(axis="y", color="#DDDDDD", lw=0.5, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
panel_label(ax, "C", "Year-before and year-after changes around three rule changes")

f3_stem = "Figure3_Korea_external_products_rule_steps"
save(fig, f3_stem)
plt.close(fig)

src3 = FIG / "Figure3_source.csv"
with open(src3, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "series", "period_or_year", "value", "unit", "note"])
    w.writerow(["A", "allcause_printed", "2025", f"{allcause_printed:.2f}", "per_10000", "indicator 8102"])
    w.writerow(["A", "allcause_recomputed", "2025", f"{allcause_recomp:.4f}", "per_10000", "2,248 / 22,754,436"])
    w.writerow(["A", "accident_printed", "2025", f"{accident_printed:.2f}", "per_10000", "indicator 1514"])
    w.writerow(["A", "accident_recomputed", "2025", f"{accident_recomp:.4f}", "per_10000", "872 / 22,754,436"])
    w.writerow(["A", "ratio_printed", "2025", f"{ratio_printed:.1f}", "ratio", "all-cause / accident"])
    w.writerow(["A", "ratio_recomputed", "2025", f"{ratio_recomp:.2f}", "ratio", "all-cause / accident"])
    w.writerow(["B", "q2_rate", "2026 Q2 cumulative", f"{q2_rate:.2f}", "percent", "webpage narrative"])
    w.writerow(["B", "q3_rate", "2026 Q3 cumulative", f"{q3_rate:.2f}", "percent", "latest attachment"])
    w.writerow(["B", "q2_victims", "2026 Q2 cumulative", "75872", "persons", "webpage narrative"])
    w.writerow(["B", "q3_victims", "2026 Q3 cumulative", "118028", "persons", "latest attachment"])
    w.writerow(["B", "q2_deaths", "2026 Q2 cumulative", "1049", "persons", "webpage narrative"])
    w.writerow(["B", "q3_deaths", "2026 Q3 cumulative", "1564", "persons", "latest attachment"])
    w.writerow(["B", "q2_disease", "2026 Q2 cumulative", "20419", "cases", "webpage narrative"])
    w.writerow(["B", "q3_disease", "2026 Q3 cumulative", "31496", "cases", "latest attachment"])
    for tag, rv, vv, dv in zip(("2014_ascertainment", "2015_death_definition", "2018_commuting_exclusion"),
                               rate_changes, victim_changes, death_changes):
        w.writerow(["C", f"{tag}_injury_rate", tag.split("_")[0], f"{rv:.2f}", "percent_change", ""])
        w.writerow(["C", f"{tag}_victims", tag.split("_")[0], f"{vv:.2f}", "percent_change", ""])
        w.writerow(["C", f"{tag}_deaths", tag.split("_")[0], f"{dv:.2f}", "percent_change", ""])

print("figures written to", FIG)

