# -*- coding: utf-8 -*-
"""Independent verification of the round-027 Korea stage 3 figures."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
FIG = S3 / "figures"

checks: list[dict] = []


def chk(cid: str, desc: str, ok: bool, detail: object = "") -> None:
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read_rows(p: Path) -> list[dict[str, str]]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


manifest = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
res = json.loads((S2 / "stage2_kr_results.json").read_text(encoding="utf-8"))

expected = {
    "Figure1": ("Figure1_Korea_annual_series_breaks", 4016, 6240, "Figure1_source.csv", 140),
    "Figure2": ("Figure2_Korea_rate_decline_denominator_closure", 4016, 5520, "Figure2_source.csv", 21),
    "Figure3": ("Figure3_Korea_external_products_rule_steps", 4016, 5520, "Figure3_source.csv", 23),
}

for label, (stem, width, height, src_name, nrows) in expected.items():
    entry = manifest["figures"][label]
    png = FIG / f"{stem}.png"
    tif = FIG / f"{stem}.tif"
    chk(f"{label}_exists", f"{label} PNG and TIFF exist", png.exists() and tif.exists())
    chk(f"{label}_manifest_png", f"{label} manifest PNG hash and bytes", entry["png"]["sha256"] == sha(png) and entry["png"]["bytes"] == png.stat().st_size)
    chk(f"{label}_manifest_tif", f"{label} manifest TIFF hash and bytes", entry["tif"]["sha256"] == sha(tif) and entry["tif"]["bytes"] == tif.stat().st_size)
    im_png = Image.open(png)
    im_tif = Image.open(tif)
    chk(f"{label}_dims", f"{label} dimensions {width}x{height}", im_png.size == (width, height) and im_tif.size == (width, height), (im_png.size, im_tif.size))
    chk(f"{label}_mode", f"{label} mode RGB", im_png.mode == "RGB" and im_tif.mode == "RGB", (im_png.mode, im_tif.mode))
    dpi_png = tuple(round(float(x), 3) for x in im_png.info.get("dpi", (0, 0)))
    dpi_tif = tuple(round(float(x), 3) for x in im_tif.info.get("dpi", (0, 0)))
    chk(f"{label}_dpi", f"{label} 600 dpi", all(abs(x - 600) < 0.01 for x in dpi_png + dpi_tif), (dpi_png, dpi_tif))
    comp = im_tif.tag_v2.get(259)
    chk(f"{label}_lzw", f"{label} TIFF LZW compression", comp == 5, comp)
    diff = ImageChops.difference(im_png.convert("RGB"), im_tif.convert("RGB"))
    chk(f"{label}_pixels_equal", f"{label} PNG and TIFF pixels identical", diff.getbbox() is None)
    src = FIG / src_name
    data = read_rows(src)
    chk(f"{label}_source_exists", f"{label} source CSV exists", src.exists())
    chk(f"{label}_source_rows", f"{label} source CSV rows {nrows}", len(data) == nrows, len(data))
    chk(f"{label}_source_hash", f"{label} source CSV hash", entry["source_csv_sha256"] == sha(src) and entry["source_csv_bytes"] == src.stat().st_size)

# Source panel hashes against Stage 2 results
panels = {p["file"]: p for p in res["panels"]}
for name, info in manifest["source_panels"].items():
    if name in panels:
        chk("PANEL_" + name, f"panel hash {name} matches stage2 results", info["sha256"] == panels[name]["sha256"] and info["bytes"] == panels[name]["bytes"])
    else:
        chk("PANEL_" + name, f"source hash {name} matches frozen file", info["sha256"] == sha(S2 / name))

# Figure 1 source values
d1 = read_rows(FIG / "Figure1_source.csv")
f1 = {(r["series"], int(r["year"])): r["value"] for r in d1}
chk("F1_years", "Figure 1 covers 28 years x 5 series", len(f1) == 140 and sorted({y for _, y in f1}) == list(range(1998, 2026)))
for series, year, val in [
    ("overall_injury_rate_pct", 1998, "0.68"),
    ("overall_injury_rate_pct", 2003, "0.9"),
    ("overall_injury_rate_pct", 2017, "0.48"),
    ("overall_injury_rate_pct", 2025, "0.65"),
    ("injury_rate_lt300_pct", 1998, "0.87"),
    ("injury_rate_lt300_pct", 2025, "0.7"),
    ("accident_fatality_rate_per_10000", 1998, "2.19"),
    ("accident_fatality_rate_per_10000", 2025, "0.38"),
    ("deaths_n", 2001, "2748.0"),
    ("deaths_n", 2016, "1777.0"),
    ("deaths_n", 2025, "2248.0"),
    ("occupational_disease_cases_n", 1998, "1838.0"),
    ("occupational_disease_cases_n", 2025, "33825.0"),
]:
    chk(f"F1_{series}_{year}", f"Figure 1 value {series} {year}", f1.get((series, year)) == val, f1.get((series, year)))
chk("F1_break_flags", "Figure 1 flags 2002 pre-revision basis", any(r["flag"] == "pre_revision_basis" and r["year"] == "2002" for r in d1))

# Figure 2 source values
d2 = read_rows(FIG / "Figure2_source.csv")
vals2 = {(r["panel"], r["metric"], r["period_or_year"]): r["value"] for r in d2}
for key, val in [
    (("A", "injured_workers", "2024"), "142771"),
    (("A", "injured_workers", "2025"), "147130"),
    (("A", "insured_workers", "2024"), "21420560"),
    (("A", "insured_workers", "2025"), "22754436"),
    (("A", "published_injury_rate", "2024"), "0.67"),
    (("A", "published_injury_rate", "2025"), "0.65"),
    (("A", "index_2025_base_2024", "injured_workers"), "103.05"),
    (("A", "index_2025_base_2024", "insured_workers"), "106.23"),
    (("A", "index_2025_base_2024", "published_injury_rate"), "97.01"),
    (("B", "log_victim_effect", "2024-2025"), "3.0075"),
    (("B", "log_denominator_effect", "2024-2025"), "-6.0409"),
    (("B", "counterfactual_rate_2025", "2025"), "0.6869"),
    (("C", "insured_gap_industry", "2025"), "156660"),
    (("C", "insured_gap_size", "2025"), "156660"),
    (("C", "insured_gap_industry", "2024"), "0"),
]:
    chk(f"F2_{key}", f"Figure 2 value {key}", vals2.get(key) == val, vals2.get(key))

# Figure 3 source values
d3 = read_rows(FIG / "Figure3_source.csv")
vals3 = {(r["panel"], r["series"], r["period_or_year"]): r["value"] for r in d3}
for key, val in [
    (("A", "allcause_printed", "2025"), "0.99"),
    (("A", "allcause_recomputed", "2025"), "0.9879"),
    (("A", "accident_printed", "2025"), "0.38"),
    (("A", "accident_recomputed", "2025"), "0.3832"),
    (("A", "ratio_recomputed", "2025"), "2.58"),
    (("B", "q3_victims", "2026 Q3 cumulative"), "118028"),
    (("B", "q3_deaths", "2026 Q3 cumulative"), "1564"),
    (("B", "q3_disease", "2026 Q3 cumulative"), "31496"),
    (("C", "2018_commuting_exclusion_injury_rate", "2018"), "12.50"),
]:
    chk(f"F3_{key}", f"Figure 3 value {key}", vals3.get(key) == val, vals3.get(key))

# Captions and script manifest
text = (FIG / "figure_captions.md").read_text(encoding="utf-8")
chk("CAP_len", "three figure captions", all(f"**Figure {i}." in text for i in (1, 2, 3)))
for token in ["0.90%", "0.48%", "2,748", "1,777", "156,660", "0.6869%", "0.9879", "0.3832", "118,028", "31,496", "12.50%"]:
    chk("CAP_" + token, f"caption token {token}", token in text)
chk("CAP_script", "manifest script hash", manifest["generated_script_sha256"] == sha(HERE / "make_figures_kr.py"))
chk("CAP_caption_hash", "manifest caption hash", manifest["captions_sha256"] == sha(FIG / "figure_captions.md"))
chk("CAP_no_placeholder", "caption has no TODO or placeholder", "TODO" not in text and "TBD" not in text and "to be" not in text.lower())

npass = sum(1 for c in checks if c["ok"])
nfail = len(checks) - npass
out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "passed": npass,
    "failed": nfail,
    "all_pass": nfail == 0,
    "checks": checks,
}
(FIG / "verify_figures_kr_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"checks={len(checks)} passed={npass} failed={nfail} all_pass={nfail == 0}")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], c["detail"])
