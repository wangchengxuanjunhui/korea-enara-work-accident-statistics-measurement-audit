# -*- coding: utf-8 -*-
"""Patch check_numbers_en_v1_2_JAS.py text assertions to v1.2 wording (P1/P2 edits)."""
import pathlib

p = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_2_JAS.py")
t = p.read_text(encoding="utf-8")

repl = [
    ('chk("S-02", "manuscript 54,407 bytes", len(raw) == 54407, len(raw))',
     'chk("S-02", "manuscript 54,620 bytes", len(raw) == 54620, len(raw))'),
    ('chk("S-04", "abstract 185 words", len(ab.split()) == 185, len(ab.split()))',
     'chk("S-04", "abstract 182 words", len(ab.split()) == 182, len(ab.split()))'),
    ('"two were blank"', '"two were printed blanks"'),
    ('"132 agreed within 0.2 percentage points (maximum 0.05)"',
     '"132 agreed within 0.2 percentage points (R5 flags the same cell from 0.05 to 0.50)"'),
    ('"maximum admissible bound 0.1178 percentage points",',
     '"admissible bound up to 0.1178",'),
    ('"around a rate of 0.39 per 10,000"', '"around 0.39 per 10,000"'),
    ('"admissible bound of 0.094",', '"admissible bound of 0.0939",'),
    ('"Tolerance grids (0.04 to 0.50) and the interval-overlap rule flag the same cell (R5)",',
     '"the interval-overlap rule flags the same cell (R5)",\n                          "75.9 times the admissible bound of 0.0939",\n                          "two blank 2002 cells recompute as -5.20% (deaths) and -22.45% (accident fatality rate), outside the 133",'),
    ('"more than 90%"', '"fall over 90%"'),
    ('"22,754,436 and 21,420,560"', '"21,420,560 and 22,754,436"'),
    ('"36.67% of LFS employment in 1999"', '"36.67% of LFS employment (ILOSTAT, 2026) in 1999"'),
    ('"21,559,241 rather than 22,754,436"', '"At 2024 coverage, insured workers would have been 21,559,241"'),
    ('chk("R-06", "2003 separation 7.126 pp, admissible bound 0.094 pp, ratio 75.9",\n    flag is not None and round(flag["sep"], 3) == 7.126 and round(flag["bound"], 3) == 0.094',
     'chk("R-06", "2003 separation 7.126 pp, admissible bound 0.0939 pp, ratio 75.9",\n    flag is not None and round(flag["sep"], 3) == 7.126 and round(flag["bound"], 4) == 0.0939'),
    ('chk("T-I6", "4.4 75.9 times its admissible bound of 0.094",\n    all(x in imp for x in ["132 of 133 cells agree within a maximum admissible bound of 0.1178 percentage points",\n                            "separated by 7.126 percentage points, 75.9 times its bound of 0.094"]))',
     'chk("T-I6", "4.4 75.9 times its admissible bound of 0.0939 and count-cell bounds at most 0.1178",\n    all(x in imp for x in ["132 of 133 cells agree and the single mismatch is separated by 7.126 percentage points, 75.9 times its admissible bound of 0.0939, while count-cell bounds are at most 0.1178 percentage points"]))'),
    ('chk("T-C0", "Conclusions verbatim U4 prewritten paragraph",\n    u4["prewritten_paragraphs"]["conclusions"]["text"] in conc)',
     'u4_conc = u4["prewritten_paragraphs"]["conclusions"]["text"]\nv12_conc = u4_conc.replace("applicability conditions that transfer to other official statistical series.",\n                           "applicability conditions that can be applied to other official statistical series under the stated conditions.")\nchk("T-C0", "Conclusions equals U4 prewritten paragraph with only the P1 B transfer clause replaced",\n    v12_conc in conc and "transfer to other official statistical series" not in text\n    and "that can be applied to other official statistical series under the stated conditions" in conc)'),
    ('    ("A9", "156,660 insured workers (0.69%)", "sum 156,660 insured workers (0.69%)", True),',
     '    ("A9", "0.69% below the published total", "The 2025 industry and size tables close 0.69% below the published total.", True),\n    ("A10", "156,660 insured workers below total", "the 2025 component sums close 156,660 insured workers below the published total", True),'),
    ('imp = text[text.index("### 4.4"):text.index("### 4.5")]',
     'imp = text[text.index("### 4.4"):text.index("### 4.5")]\nu4_imp = u4["prewritten_paragraphs"]["implications"]["text"]\nv12_imp = u4_imp.replace("The same operators transfer to other administrative series because",\n                         "The operators can be applied to other administrative series under the stated conditions because")\nchk("T-I0", "4.4 implications equals U4 prewritten paragraph with only the P1 B transfer clause replaced",\n    v12_imp in imp and "The same operators transfer to other administrative series" not in text)'),
    ('"unit": "R-07 step 3 U9 JAS v1 numbers reconciliation (independent recomputation)"',
     '"unit": "R-07 step 3 U13 JAS v1.2 numbers reconciliation (independent recomputation)"'),
]

for old, new in repl:
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"replacement count {n} for: {old[:80]!r}")
    t = t.replace(old, new)

p.write_text(t, encoding="utf-8")
print("patched", len(repl), "blocks")
