from pathlib import Path
src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_u8_strobe_supp_v1_JAS.py")
t = src.read_text(encoding="utf-8")
reps = [
    ("STROBE_checklist_en_v1_JAS.md", "STROBE_checklist_en_v1_1_JAS.md"),
    ("Supplementary_Tables_S1_S6_Korea_JAS.md", "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md"),
    ('MS = S3 / "Manuscript_en_v1_JAS.md"', 'MS = S3 / "Manuscript_en_v1_1_JAS.md"'),
    ('META_OUT = SRC / "build_u8_strobe_supp_v1_result.json"', 'META_OUT = SRC / "build_u12_strobe_supp_v1_1_result.json"'),
    ('chk("I-01", "Manuscript_en_v1_JAS.md 319 lines, 65,033 bytes, sha 40fafacb",\n    N == 319 and MS.stat().st_size == 65033 and sha(MS).startswith("40fafacb1fc0e6ae"),',
     'chk("I-01", "Manuscript_en_v1_1_JAS.md 319 lines, 54,407 bytes, sha aea4b9f6",\n    N == 319 and MS.stat().st_size == 54407 and sha(MS).startswith("aea4b9f6dc2a56d5"),'),
    ('L_IN1 = one("Official work accident statistics are used")', 'L_IN1 = one("Official work accident statistics pair administrative counts")'),
    ('L_IN2 = one("Work accident statistics inform prevention")', 'L_IN2 = one("In South Korea, indicator 1514 publishes")'),
    ("Manuscript_en_v1_JAS.md` (319 lines, 65,033 bytes, SHA-256 40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea)",
     "Manuscript_en_v1_1_JAS.md` (319 lines, 54,407 bytes, SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82)"),
    ("All line numbers refer to Manuscript_en_v1_JAS.md.", "All line numbers refer to Manuscript_en_v1_1_JAS.md."),
    ('"unit": "R-07 step 3 U8 STROBE v1 and supplementary tables S1-S6 rebuild"', '"unit": "R-07 step 3 U12 STROBE v1.1 and supplementary tables S1-S6 rebuild"'),
]
for a,b in reps:
    if a not in t:
        print("MISSING", a[:60])
    t = t.replace(a,b)
out = src.parent / "build_u12_strobe_supp_v1_1_JAS.py"
out.write_text(t, encoding="utf-8")
print("written", out.name)
