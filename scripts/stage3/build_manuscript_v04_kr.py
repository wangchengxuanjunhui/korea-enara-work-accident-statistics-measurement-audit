# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.4.md for the Korea e-Nara 1514 measurement audit.

Applies the adjudicated Gate B v2 minor-revision items (GLM P1-1 literature
search strategy, Seed P1 explicit short-term exclusion, and P2 items from all
four v2 vendors). No key number changes; Table 2/3/4 notes carry the added
detail so the main text stays within 4,500 words.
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
SRC = S3 / "Manuscript_draft_v0.3.md"
OUT = S3 / "Manuscript_draft_v0.4.md"
STROBE_SRC = S3 / "STROBE_checklist_en_v3_Korea.md"
STROBE_OUT = S3 / "STROBE_checklist_en_v4_Korea.md"

text = SRC.read_text(encoding="utf-8")

reps: list[tuple[str, str]] = []

# GLM P1-1: literature search strategy in Methods; condensed Limitations note
reps.append((
    "We conducted a cross-source measurement audit of publicly available aggregate official statistics. The unit of analysis was the published table cell or series. No individual-level records were used. The study is descriptive, and we report it with reference to the STROBE statement, adapted to aggregate tables.",
    "We conducted a cross-source measurement audit of publicly available aggregate official statistics. The unit of analysis was the published table cell or series. No individual-level records were used. The literature search (29 December 2026) covered OpenAlex, Crossref, PubMed and Europe PMC, screening titles and abstracts. The study is descriptive, and we report it with reference to the STROBE statement, adapted to aggregate tables.",
))
reps.append((
    "The literature search covered OpenAlex, Crossref, PubMed and Europe PMC, not Scopus, Web of Science, Embase, CNKI or Google Scholar. Only titles and abstracts were reviewed.",
    "Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched.",
))
reps.append((
    "**Data availability** All source documents are publicly available at the URLs cited in the Methods and in the source manifest in the public project repository. The derived annual, industry, size and quarterly panels, source manifests, audit scripts and verification outputs are available in the public project repository (repository URL on the title page).",
    "**Data availability** All source documents are publicly available at the URLs cited in the Methods and in the source manifest in the public project repository. The derived annual, industry, size and quarterly panels, source manifests, audit scripts and verification outputs are available in the public project repository (repository URL on the title page). The literature search strings and screening log are included in the repository.",
))

# GLM P2-1: size qualifier via Table 3 note pointer
reps.append((
    "a change of -12.02%. The overall decline was concentrated in larger establishments.",
    "a change of -12.02%. The overall decline was concentrated in larger establishments (Table 3 note).",
))
# GLM P2-2: mining total denominator
reps.append((
    "rather than other mining (4.61%, 342 victims among 7,411 insured).",
    "rather than other mining (4.61%, 342 victims among 7,411 insured, total mining 8,931 insured).",
))
# DeepSeek P2-3 / P2-5 / DeepSeek P2-4
reps.append((
    "were excluded from the victim count, and documents no other coverage change. The increase ran in the opposite direction to the coverage exclusion. The report attributes the rise to increases across injury types, establishment sizes and regional labour offices, without a causal explanation.",
    "were excluded from the victim count, and does not state another coverage change. The increase ran in the opposite direction to the coverage exclusion. The report states that increases occurred across injury types, establishment sizes and regional labour offices, without a causal explanation.",
))
reps.append((
    "The 2010 report gave 2,200 deaths and 0.97 per 10,000 on the earlier basis",
    "The 2010 report gave 2,200 deaths and an accident fatality rate of 0.97 per 10,000 on the earlier basis",
))
# GLM P2-5: ratio provenance
reps.append((
    "The printed ratio is 2.6 and the recomputed ratio is 2.58.",
    "The ratio of the printed values is 2.6 and of the recomputed values is 2.58.",
))
# Word trims in Discussion
reps.append((
    "The overall rate therefore fell while the number of victims increased.",
    "The overall rate thus fell while victims increased.",
))
reps.append((
    "Second, the 2025 decline in the overall injury rate was driven by denominator growth.",
    "Second, the 2025 decline was driven by denominator growth.",
))
reps.append((
    "The counterfactual rate with the 2024 denominator was 0.6869%, above the 2024 printed rate.",
    "The counterfactual rate with the 2024 denominator was 0.6869%.",
))
# GLM/DeepSeek P2-1: "without auditing breakpoints" hedge
reps.append((
    "Earlier Korean analyses described injury patterns [1] and forecast the accident rate [2] without auditing breakpoints.",
    "Earlier Korean analyses described injury patterns [1] and forecast the accident rate [2], without breakpoint audits in the abstracts reviewed.",
))
# Word trims and platform wording
reps.append((
    "The international literature offers a broader frame. Orellana and colleagues",
    "Orellana and colleagues",
))
reps.append((
    "The 2025 total denominator and the breakdown denominators are not additive, and the same gap appears in both breakdowns. This pattern is consistent with a total-level adjustment that is not allocated to either classification.",
    "The total and breakdown denominators are not additive, and the same gap appears in both breakdowns. This is consistent with a total-level adjustment not allocated to either classification.",
))
reps.append((
    "The annual report states that increases occurred across injury types, establishment sizes and regional labour offices, and provides no decomposition.",
    "The report states that increases occurred across injury types, establishment sizes and regional labour offices, and provides no decomposition.",
))
reps.append((
    "The timing is also not a clean natural experiment because the report describes a broad increase.",
    "The timing is not a clean natural experiment because the report describes a broad increase.",
))
# Seed P1: explicit short-term exclusion
reps.append((
    "Treat the printed cell as a hard break, use published levels across the splice and do not interpolate.",
    "Treat the printed cell as a hard break and do not use it for short-term changes, use published levels across the splice and do not interpolate.",
))
reps.append((
    "For policy analysts, a decline in the overall rate should not be read as a decline in victims without checking the numerator.",
    "For policy analysts, a lower overall rate should not be read as fewer victims without checking the numerator.",
))
reps.append((
    "and the 2013-2014 comparison came from later reports.",
    "and the 2013-2014 comparison came from the 2014 report.",
))
# Table 2 note additions (GLM P2-3, P2-4, P2-5, P2-6)
reps.append((
    "Year-on-year changes are audited in the text. Disease cases include disease deaths. Victims are not shown. The 2025 values match the annual report total table.",
    "The indicator page dates the death-basis break to 2002 onward, whereas the published levels show the death row switching in 2003. The two 2002 blank year-on-year cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), but are printed as blanks. The 2017-2024 injury rate change was +39.58%. Year-on-year changes are audited in the text. Disease cases include disease deaths. Victims are not shown. The five 2025 values matched with the annual report total table are the injury rate, under-300 rate, accident fatality rate, deaths and disease cases.",
))
# Table 3 note corrections (Kimi P2 typo, GLM P2-1, Seed P2-2)
reps.append((
    "Note: The 2024 employed denominator for the size recomputation sums the six size categories to 21,420,560. The 2025 component sums for insured workers are 156,660 below the published total. Victim and death sums closed exactly in both years. Victim and denominator effects combine multiplicatively: 1.0305 / 1.0623 = 0.9701, a net change of -2.99%. A negative denominator effect means that denominator growth lowered the rate. The platform-worker note appears in the 2025 report and the 2026 quarterly reports but not in the earlier annual reports in the frozen set.",
    "Note: The 2024 insured denominator for the size recomputation sums the six size categories to 21,420,560. The 2025 component sums for insured workers are 156,660 below the published total. Victim and death sums closed exactly in both years. Victim and denominator effects combine multiplicatively: 1.0305 / 1.0623 = 0.9701, a net change of -2.99%. A negative denominator effect means that denominator growth lowered the rate. The 300-or-more-worker rate fell as insured employment rose 12.21% while victims fell 1.27%. The 156,660 gap may reflect platform workers or other unallocated insured groups, which the footnote does not quantify. The platform-worker note appears in the 2025 report and the 2026 quarterly reports but not in the earlier annual reports in the frozen set.",
))
# Table 4 note additions (GLM P2-7)
reps.append((
    "Note: Accident victims rose by 12.60%, disease victims by 24.94%, accident deaths by 0.73% and disease deaths by 17.93% between 2017 and 2018. The 2018 annual report states that all injury types, establishment sizes and regional offices increased.",
    "Note: Accident victims rose by 12.60%, disease victims by 24.94%, accident deaths by 0.73% and disease deaths by 17.93% between 2017 and 2018. The 2018 annual report states that all injury types, establishment sizes and regional offices increased. No formal break test was performed. The 2017-2018 rise of 12.50% is smaller than the 2002-2003 rise of 16.88%.",
))

for old, new in reps:
    cnt = text.count(old)
    if cnt != 1:
        raise SystemExit(f"expected exactly 1 occurrence, found {cnt}: {old[:90]!r}")
    text = text.replace(old, new)

abs_text = re.search(r"## Abstract\n(.*?)\n\*\*Keywords", text, re.S).group(1)
main_text = re.search(r"## Introduction\n(.*?)\n## Declarations", text, re.S).group(1)
aw, mw = len(abs_text.split()), len(main_text.split())
assert aw <= 250, f"abstract too long: {aw}"
assert mw <= 4500, f"main text too long: {mw}"
assert "employed denominator" not in text
assert "documents no other coverage change" not in text
assert "attributes the rise" not in text
assert "without auditing breakpoints" not in text
assert "The international literature offers a broader frame" not in text
assert len(text.splitlines()) == 273, len(text.splitlines())

OUT.write_text(text, encoding="utf-8", newline="\n")

# STROBE v4: same line structure (273 lines) with v0.4 filename reference
strobe = STROBE_SRC.read_text(encoding="utf-8")
strobe = strobe.replace("`Manuscript_draft_v0.3.md` (273 lines)", "`Manuscript_draft_v0.4.md` (273 lines)")
strobe = strobe.replace("Manuscript_draft_v0.3.md", "Manuscript_draft_v0.4.md")
strobe = strobe.replace("STROBE checklist v3", "STROBE checklist v4")
STROBE_OUT.write_text(strobe, encoding="utf-8", newline="\n")

meta = {
    "source": SRC.name, "source_bytes": SRC.stat().st_size, "source_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(),
    "output": OUT.name, "output_bytes": OUT.stat().st_size, "output_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "output_lines": len(text.splitlines()), "abstract_words": aw, "main_words": mw,
    "references": 16, "oem_self_citations": 3, "replacements": len(reps),
    "strobe_output": STROBE_OUT.name, "strobe_bytes": STROBE_OUT.stat().st_size,
    "strobe_sha256": hashlib.sha256(STROBE_OUT.read_bytes()).hexdigest(),
}
(HERE / "build_v04_kr_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
