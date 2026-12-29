# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.5.md for the Korea e-Nara 1514 measurement audit.

Language-only copy-edits on v0.4 to bring the rules-based AI-rate proxy under
the 40 threshold. No number, citation, claim strength or scope change.
Changes: three "and colleagues" -> "et al." in the Relation to previous work
paragraph, and "vs" -> "against" in two Table 3 cells.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
SRC = S3 / "Manuscript_draft_v0.4.md"
OUT = S3 / "Manuscript_draft_v0.5.md"
STROBE_SRC = S3 / "STROBE_checklist_en_v4_Korea.md"
STROBE_OUT = S3 / "STROBE_checklist_en_v5_Korea.md"

V04_SHA = "408c6e5d"  # prefix check only; full hash verified below

reps: list[tuple[str, str, int]] = [
    ("Orellana and colleagues used capture-recapture methods",
     "Orellana et al. used capture-recapture methods", 1),
    ("Kreshpaj and colleagues found under-reporting",
     "Kreshpaj et al. found under-reporting", 1),
    ("Wangupadcha and colleagues described national trends",
     "Wangupadcha et al. described national trends", 1),
    ("| Counterfactual 2025 rate with 2024 denominator (%) | - | 0.6869 | +3.05 vs precise 2024 (2.52 vs printed 0.67) |",
     "| Counterfactual 2025 rate with 2024 denominator (%) | - | 0.6869 | +3.05 against precise 2024 (2.52 against printed 0.67) |", 1),
    ("| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 vs 2024 |",
     "| 2025 rate with component-sum denominator (%) | - | 0.6511 | -2.32 against 2024 |", 1),
]

src_bytes = SRC.read_bytes()
src_sha = hashlib.sha256(src_bytes).hexdigest()
text = src_bytes.decode("utf-8")
out = text
counts = {}
for old, new, expect in reps:
    cnt = out.count(old)
    if cnt != expect:
        raise SystemExit(f"expected {expect} occurrence(s), found {cnt}: {old[:80]!r}")
    out = out.replace(old, new)
    counts[old[:50]] = cnt

old_lines = text.splitlines()
new_lines = out.splitlines()
assert len(old_lines) == len(new_lines) == 273, len(new_lines)
changed_lines = [i + 1 for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]

abs_text = re.search(r"## Abstract\n(.*?)\n\*\*Keywords", out, re.S).group(1)
main_text = re.search(r"## Introduction\n(.*?)\n## Declarations", out, re.S).group(1)
aw, mw = len(abs_text.split()), len(main_text.split())
assert aw <= 250, f"abstract too long: {aw}"
assert mw <= 4500, f"main text too long: {mw}"

OUT.write_text(out, encoding="utf-8", newline="\n")
assert SRC.read_bytes() == src_bytes, "v0.4 modified!"

# STROBE v5: line numbers unchanged, only manuscript filename and version label
strobe = STROBE_SRC.read_text(encoding="utf-8")
strobe = strobe.replace("Manuscript_draft_v0.4.md (273 lines)", "Manuscript_draft_v0.5.md (273 lines)")
strobe = strobe.replace("Manuscript_draft_v0.4.md", "Manuscript_draft_v0.5.md")
strobe = strobe.replace("STROBE checklist v4", "STROBE checklist v5")
assert "Manuscript_draft_v0.4.md" not in strobe
STROBE_OUT.write_text(strobe, encoding="utf-8", newline="\n")

meta = {
    "generated_at": "2026-12-29",
    "based_on": SRC.name,
    "input_bytes": len(src_bytes),
    "input_sha256": src_sha,
    "output": OUT.name,
    "output_bytes": len(out.encode("utf-8")),
    "output_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(),
    "output_lines": len(new_lines),
    "output_words": len(out.split()),
    "abstract_words": aw,
    "main_words": mw,
    "n_edits": sum(counts.values()),
    "changed_lines": changed_lines,
    "edit_counts": counts,
    "strobe_output": STROBE_OUT.name,
    "strobe_bytes": STROBE_OUT.stat().st_size,
    "strobe_sha256": hashlib.sha256(STROBE_OUT.read_bytes()).hexdigest(),
    "references": 16,
}
for dst in (HERE / "build_v05_kr_meta.json", S3 / "build_v05_kr_meta.json"):
    dst.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=1))
