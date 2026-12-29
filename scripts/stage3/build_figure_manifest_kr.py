# -*- coding: utf-8 -*-
"""Build figure_sources.json for the round-027 Korea stage 3 figures."""
from __future__ import annotations

import csv
import datetime
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S2 = BASE / "阶段2-B-韩国工作事故统计测量审计"
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
FIG = S3 / "figures"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def meta(p: Path) -> dict:
    im = Image.open(p)
    return {
        "file": p.name,
        "bytes": p.stat().st_size,
        "sha256": sha(p),
        "width_px": im.width,
        "height_px": im.height,
        "dpi": [round(float(x), 4) for x in im.info.get("dpi", (0, 0))],
        "mode": im.mode,
    }


def rows(p: Path) -> list[dict[str, str]]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


panel_files = [
    "kr_annual_1998_2025_panel.csv",
    "kr_industry_2025_2024_panel.csv",
    "kr_size_2025_2024_panel.csv",
    "kr_quarterly_2026_panel.csv",
    "kr_external_8102_panel.csv",
    "kr_break_register.csv",
]

figures = {
    "Figure1": {
        "stem": "Figure1_Korea_annual_series_breaks",
        "source_csv": "Figure1_source.csv",
        "source_panels": ["kr_annual_1998_2025_panel.csv", "kr_break_register.csv"],
        "panels": "A overall and <300 worker injury rates, B accident fatality rate, C deaths, D occupational disease cases",
    },
    "Figure2": {
        "stem": "Figure2_Korea_rate_decline_denominator_closure",
        "source_csv": "Figure2_source.csv",
        "source_panels": [
            "kr_annual_1998_2025_panel.csv",
            "kr_industry_2025_2024_panel.csv",
            "kr_size_2025_2024_panel.csv",
            "stage2_kr_results.json",
        ],
        "panels": "A 2024 to 2025 indices, B log decomposition and counterfactual rate, C component closure gap",
    },
    "Figure3": {
        "stem": "Figure3_Korea_external_products_rule_steps",
        "source_csv": "Figure3_source.csv",
        "source_panels": [
            "kr_annual_1998_2025_panel.csv",
            "kr_quarterly_2026_panel.csv",
            "kr_external_8102_panel.csv",
            "kr_break_register.csv",
            "stage2_kr_results.json",
        ],
        "panels": "A 8102 and 1514 2025 fatality rates, B 2026 Q2 and Q3 cumulative reports, C annual step changes around 2014, 2015 and 2018 rules",
    },
}

out = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "dpi": 600,
    "script": str(HERE.relative_to(BASE) / "make_figures_kr.py").replace("\\", "/"),
    "generated_script_sha256": sha(HERE / "make_figures_kr.py"),
    "captions_file": "figure_captions.md",
    "captions_bytes": (FIG / "figure_captions.md").stat().st_size,
    "captions_sha256": sha(FIG / "figure_captions.md"),
    "source_panels": {},
    "figures": {},
}

for name in panel_files:
    out["source_panels"][name] = {"bytes": (S2 / name).stat().st_size, "sha256": sha(S2 / name)}
out["source_panels"]["stage2_kr_results.json"] = {
    "bytes": (S2 / "stage2_kr_results.json").stat().st_size,
    "sha256": sha(S2 / "stage2_kr_results.json"),
}

for label, spec in figures.items():
    stem = spec["stem"]
    src = FIG / spec["source_csv"]
    entry = {
        "png": meta(FIG / f"{stem}.png"),
        "tif": meta(FIG / f"{stem}.tif"),
        "source_csv": src.name,
        "source_csv_bytes": src.stat().st_size,
        "source_csv_sha256": sha(src),
        "source_csv_rows": len(rows(src)),
        "source_panels": spec["source_panels"],
        "panels": spec["panels"],
    }
    out["figures"][label] = entry

(FIG / "figure_sources.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("wrote", FIG / "figure_sources.json")
