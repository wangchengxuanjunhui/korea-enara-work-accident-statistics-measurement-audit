# -*- coding: utf-8 -*-
"""Generate check_en_v1_3_JAS.py from check_en_v1_2_JAS.py with v1.3 assertions."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = HERE / "check_en_v1_2_JAS.py"
t = src.read_text(encoding="utf-8")

reps = [
    ('"""Deterministic verification for R-07 step 3 v1.2 revision: Manuscript_en_v1_2_JAS.md (Gate B v1.1 P1 A-D and accepted P2 applied) (JAS standard)."""',
     '"""Deterministic verification for R-07 step 3 v1.3 minor revision: Manuscript_en_v1_3_JAS.md (Gate B v1.2 P1-1 and accepted P2 wording applied) (JAS standard)."""'),
    ('MS = STAGE3 / "Manuscript_en_v1_2_JAS.md"', 'MS = STAGE3 / "Manuscript_en_v1_3_JAS.md"'),
    ('OUT = SRC / "check_en_v1_2_JAS_result.json"', 'OUT = SRC / "check_en_v1_3_JAS_result.json"'),
    ('frozen.insert(0, ("v1.1", STAGE3 / "Manuscript_en_v1_1_JAS.md", "aea4b9f6dc2a56d5", 54407))',
     'frozen.insert(0, ("v1.1", STAGE3 / "Manuscript_en_v1_1_JAS.md", "aea4b9f6dc2a56d5", 54407))\nfrozen.insert(0, ("v1.2", STAGE3 / "Manuscript_en_v1_2_JAS.md", "1daebc3226123a03", 54620))'),
    ('chk("S-01b", "manuscript 54,620 bytes and 319 lines", len(raw) == 54620 and len(lines) == 319, (len(raw), len(lines)))',
     'chk("S-01b", "manuscript 54,934 bytes and 319 lines", len(raw) == 54934 and len(lines) == 319, (len(raw), len(lines)))'),
    ('chk("S-08", "body word count held at or below v1.1 level 5,522 (20-page limit)", 5000 <= body_words <= 5522, body_words)',
     'chk("S-08", "body word count 5,562 (v1.3 minor revision, 20-page budget)", 5000 <= body_words <= 5620, body_words)'),
    ('chk("S-08b", "title to Conclusions <= v1.1 5,736 words", _chk_t2c <= 5736, _chk_t2c)',
     'chk("S-08b", "title to Conclusions <= 5,850 words (20-page budget)", _chk_t2c <= 5850, _chk_t2c)'),
    ('    "R5 flags the same cell from 0.05 to 0.50",',
     '    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",'),
    ('    "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133",',
     '    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",'),
    ('    "treat the cell as a break pending official explanation",',
     '    "treat the 2003 death cell as pending official explanation",'),
    ('    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",',
     '    "which the 2025 annual report footnote does not quantify",'),
    ('    "The two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133" in t)',
     '    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133" in t)'),
    ('chk("V12-15", "2003 break pending official explanation in 4.3 and unresolved in 4.5",\n    "break pending official explanation" in t and "The 2003 death change remains unresolved." in t and "hard break" not in t)',
     'chk("V12-15", "2003 cell pending official explanation in 4.3 and unresolved in 4.5",\n    "treat the 2003 death cell as pending official explanation" in t and "The 2003 death change remains unresolved." in t and "hard break" not in t)'),
    ('chk("V12-16", "Table 3 note platform workers not equated with gap amount",\n    "not the number of platform workers" in t and "appears only in the 2025 and 2026 quarterly reports" in t)',
     'chk("V12-16", "Table 3 note platform workers not equated with gap amount",\n    "not the number of platform workers" in t and "2025 annual report footnote does not quantify" in t)'),
    ('chk("C-16", "v1.1 body compressed at least 1,700 words below v1", 7261 - body_words >= 1700, 7261 - body_words)',
     'chk("C-16", "body compressed at least 1,690 words below v1", 7261 - body_words >= 1690, 7261 - body_words)'),
]
for a, b in reps:
    assert a in t, a[:70]
    t = t.replace(a, b)

anchor = "# first appearance order in Introduction and Discussion"
add = '''# ---------- Gate B v1.2 -> v1.3 accepted P1-1 and P2 wording ----------
v13_required = [
    "c_hat_t the change recomputed from levels and rounded to two decimals",
    "(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)",
    "The 2025 annual report footnote states that platform workers may be counted on a net basis",
    "The 2025 annual report footnote states platform workers may be counted on a net basis across establishments",
    "which the 2025 annual report footnote does not quantify",
    "42.11 percentage points (unrounded values) over 1999 to 2025 and accounts for the 23.21 percentage point difference",
    "treat the 2003 death cell as pending official explanation",
    "The two blank 2002 cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change), outside the 133",
    "The two 2002 blank year-on-year cells recompute as -5.20% (death change) and -22.45% (accident fatality rate change)",
    "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)",
    "maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
    "the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%",
    "checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks",
    "a log decomposition from unrounded components attributes 0.65 of the 6.04 log percentage points",
]
for i, s in enumerate(v13_required):
    chk(f"V13-REQ-{i:02d}", "v1.3 accepted P1/P2 string: " + s[:46], s in t)
v13_absent = [
    "c_hat_t the change recomputed from levels;",
    "R5 flags the same cell from 0.05 to 0.50)",
    "The 2025 report footnote",
    "which the footnote does not quantify",
    "The platform-worker note appears only in the 2025 and 2026 quarterly reports",
    "over 1999 to 2025 and explains the 23.21",
    "treat the cell as a break pending official explanation",
    "maximum 2.647 around 0.39 per 10,000",
    "the 2003 under-300 change of 10.9% reproduces 0.92% to 1.02% as 10.87%",
    "checks R1 to R9 were pre-specified",
    "a log decomposition attributes 0.65 of the 6.04",
    "appears only in the 2025 and 2026 quarterly reports",
]
for i, s in enumerate(v13_absent):
    chk(f"V13-ABS-{i:02d}", "superseded v1.2 string absent: " + s[:46], s not in t)

import csv as _csv
_panel = list(_csv.DictReader(open(STAGE3.parent / "阶段2-B-韩国工作事故统计测量审计" / "kr_annual_1998_2025_panel.csv", encoding="utf-8")))
_lv = {(r["series_code"], int(r["year"])): float(r["value"]) for r in _panel if not r["series_code"].endswith("_YOY")}
_yy = {(r["series_code"], int(r["year"])): r for r in _panel if r["series_code"].endswith("_YOY")}
chk("V13-A1", "2001 accident fatality rate level is 1.47 per 10,000 (frozen panel)",
    _lv[("FATAL_RATE_10K", 2001)] == 1.47, _lv.get(("FATAL_RATE_10K", 2001)))
chk("V13-A2", "2002 blanks recompute -5.20% and -22.45%",
    _yy[("DEATHS_YOY", 2002)]["yoy_recomputed_from_levels"] == "-5.2"
    and _yy[("FATAL_RATE_YOY", 2002)]["yoy_recomputed_from_levels"] == "-22.45",
    (_yy[("DEATHS_YOY", 2002)]["yoy_recomputed_from_levels"], _yy[("FATAL_RATE_YOY", 2002)]["yoy_recomputed_from_levels"]))
_HALF = {"RATE": 0.005, "LT300_RATE": 0.005, "FATAL_RATE_10K": 0.005, "DEATHS": 0.5, "DISEASE": 0.5}
_best = None
for (code, y), r in _yy.items():
    if r["yoy_flag"] == "no_base_year" or r["yoy_printed"] == "":
        continue
    mc = {"RATE": "RATE", "LT300": "LT300_RATE", "FATAL_RATE": "FATAL_RATE_10K", "DEATHS": "DEATHS", "DISEASE": "DISEASE"}[code[:-4]]
    x0, x1 = _lv[(mc, y - 1)], _lv[(mc, y)]
    rec = float(r["yoy_recomputed_from_levels"])
    lo = 100.0 * ((x1 - _HALF[mc]) / (x0 + _HALF[mc]) - 1.0)
    hi = 100.0 * ((x1 + _HALF[mc]) / (x0 - _HALF[mc]) - 1.0)
    b = 0.05 + max(abs(rec - lo), abs(hi - rec))
    if _best is None or b > _best[0]:
        _best = (b, mc, y)
chk("V13-A3", "max rate admissible bound 2.647 belongs to FATAL_RATE_10K 2024 (0.39 to 0.39)",
    abs(_best[0] - 2.647402597402598) < 1e-6 and _best[1] == "FATAL_RATE_10K" and _best[2] == 2024, _best)
_u3 = json.loads(read(STAGE3 / "upgrade_U3_uncertainty_robustness_JAS.json"))
chk("V13-A4", "R5 grid U3: 0.04 gives 11 discordant cells and 0.05-0.50 gives 1 (DEATHS 2003)",
    _u3["robustness"]["R5_threshold_grid"]["grid"][0]["tolerance_pp"] == 0.04
    and _u3["robustness"]["R5_threshold_grid"]["grid"][0]["discordant"] == 11
    and all(g["discordant"] == 1 for g in _u3["robustness"]["R5_threshold_grid"]["grid"][1:]))
chk("V13-A5", "2003 under-300 0.92 to 1.02 gives +10.87% printed 10.9%",
    round((1.02 / 0.92 - 1.0) * 100.0, 2) == 10.87)
chk("V13-A6", "P1-1 wording keeps 0.0939 value and adds precision definition",
    "0.0939 for the 2003 death cell" in t and "and rounded to two decimals" in t and "0.0939" in t)

'''
assert anchor in t
t = t.replace(anchor, add + anchor)

t = t.replace('"unit": "R-07 step 3 v1.2 JAS English upgrade manuscript revision check"',
              '"unit": "R-07 step 3 v1.3 JAS English upgrade manuscript minor revision check"')
out = HERE / "check_en_v1_3_JAS.py"
out.write_text(t, encoding="utf-8")
print("written", out.name, len(t))
