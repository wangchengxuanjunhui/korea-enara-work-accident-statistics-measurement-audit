# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.2.md for the Korea measurement audit.

Changes from v0.1 are limited to three text edits (two inline figure
references, one arithmetic correction from 0.9880 to 0.9879), one inline
figure reference in the external-comparison section, and the insertion of
three figure images after their legends.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
SRC = S3 / "Manuscript_draft_v0.1.md"
OUT = S3 / "Manuscript_draft_v0.2.md"
STROBE_SRC = S3 / "STROBE_checklist_en_v1_Korea.md"
STROBE_OUT = S3 / "STROBE_checklist_en_v2_Korea.md"

text = SRC.read_text(encoding="utf-8")

replacements = [
    (
        "stood at 0.65% in 2025 (Table 2).",
        "stood at 0.65% in 2025 (Table 2, Figure 1).",
    ),
    (
        "or 3.0% as printed (Table 3).",
        "or 3.0% as printed (Table 3, Figure 2).",
    ),
    (
        "or 0.9880 deaths per 10,000, printed as 0.99.",
        "or 0.9879 deaths per 10,000, printed as 0.99.",
    ),
    (
        "The webpage update date preceded the third quarter release by one day, and its narrative had not incorporated those values.",
        "The webpage update date preceded the third quarter release by one day, and its narrative had not incorporated those values (Figure 3).",
    ),
]
for old, new in replacements:
    if text.count(old) != 1:
        raise SystemExit(f"expected one occurrence: {old[:70]!r}, found {text.count(old)}")
    text = text.replace(old, new)

fig_embeds = {
    "**Figure 1.**": ("figures/Figure1_Korea_annual_series_breaks.png",),
    "**Figure 2.**": ("figures/Figure2_Korea_rate_decline_denominator_closure.png",),
    "**Figure 3.**": ("figures/Figure3_Korea_external_products_rule_steps.png",),
}
for marker, (rel, ) in fig_embeds.items():
    start = text.index(marker)
    end = text.find("\n\n", start)
    if end == -1:
        end = len(text)
    sep = "\n" if end == len(text) and text.endswith("\n") else "\n\n"
    embed = f"{sep}![{marker.split('.')[0].replace('**', '').strip()}]({rel})"
    text = text[:end] + embed + text[end:]

# Ensure the three embeds are present exactly once and no unresolved placeholder remains.
for rel in ("figures/Figure1_Korea_annual_series_breaks.png",
            "figures/Figure2_Korea_rate_decline_denominator_closure.png",
            "figures/Figure3_Korea_external_products_rule_steps.png"):
    assert text.count(f"]({rel})") == 1, rel
assert "0.9880" not in text
assert len(text.splitlines()) == 275, len(text.splitlines())

OUT.write_text(text, encoding="utf-8")

strobe = STROBE_SRC.read_text(encoding="utf-8")
strobe = strobe.replace("`Manuscript_draft_v0.1.md` (269 lines)", "`Manuscript_draft_v0.2.md` (275 lines)")
strobe = strobe.replace("Figure legends (lines 263-269)", "Figure legends (lines 263-275)")
strobe = strobe.replace("Manuscript_draft_v0.1.md", "Manuscript_draft_v0.2.md")
assert "Manuscript_draft_v0.1.md" not in strobe
STROBE_OUT.write_text(strobe, encoding="utf-8")

meta = {
    "source": SRC.name,
    "source_bytes": SRC.stat().st_size,
    "source_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(),
    "output": OUT.name,
    "output_bytes": OUT.stat().st_size,
    "output_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "output_lines": len(text.splitlines()),
    "strobe_source": STROBE_SRC.name,
    "strobe_source_sha256": hashlib.sha256(STROBE_SRC.read_bytes()).hexdigest(),
    "strobe_output": STROBE_OUT.name,
    "strobe_output_bytes": STROBE_OUT.stat().st_size,
    "strobe_output_sha256": hashlib.sha256(STROBE_OUT.read_bytes()).hexdigest(),
    "replacements": [{"old": old, "new": new} for old, new in replacements],
    "figure_embeds": [rel for (rel,) in fig_embeds.values()],
}
(HERE / "build_v02_kr_meta.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(meta, ensure_ascii=False, indent=2))
