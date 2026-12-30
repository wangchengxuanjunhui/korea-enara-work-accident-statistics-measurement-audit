from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_numbers_en_v1_JAS.py")
s = p.read_text(encoding="utf-8")
reps = [
    ("Numbers reconciliation for Manuscript_en_v1_JAS.md (R-07 step 3 U9, Journal of Applied Statistics version).",
     "Numbers reconciliation for Manuscript_en_v1_1_JAS.md (R-07 step 3 U12, v1.1 compressed JAS version)."),
    ('MS = S3 / "Manuscript_en_v1_JAS.md"', 'MS = S3 / "Manuscript_en_v1_1_JAS.md"'),
    ('("MS", MS, 65033, "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea"),',
     '("MS", MS, 54407, "aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"),'),
    ('("STROBE v1", STROBE, 15524, "2825c345ae48df1ab42c12936d3b04a8b667a9355d242b8e9616d46b0e4e43eb"),',
     '("STROBE v1.1", STROBE, 15528, "ec799bb81cfec7f08da56be079b1a6c2fca879fc1d40a8e6f07eb6cfe1ac8cd6"),'),
    ('("Supp S1-S6", SUPP, 27987, "d41db9fe9d3ba17fdca39268f6f213eb4c2fd9b101c238462f52e2fa4947a85f"),',
     '("Supp S1-S6 v1.1", SUPP, 27989, "fda8434efbb5af6c32e9fddbf9051e9a8e787a75f9aec43bed4ebd5f3a8d4dee"),'),
    ('chk("S-02", "manuscript 65,033 bytes", len(raw) == 65033, len(raw))',
     'chk("S-02", "manuscript 54,407 bytes", len(raw) == 54407, len(raw))'),
    ('chk("S-04", "abstract 199 words", len(ab.split()) == 199, len(ab.split()))',
     'chk("S-04", "abstract 185 words", len(ab.split()) == 185, len(ab.split()))'),
    ('"unit": "R-07 step 3 U9 numbers reconciliation v1"', '"unit": "R-07 step 3 U12 numbers reconciliation v1.1"'),
]
for a,b in reps:
    if a not in s:
        print("MISSING", a[:70])
    s = s.replace(a,b)
# STROBE and SUPP constants point to v1 names; update to v1.1
s = s.replace('STROBE = S3 / "STROBE_checklist_en_v1_JAS.md"', 'STROBE = S3 / "STROBE_checklist_en_v1_1_JAS.md"')
s = s.replace('SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md"', 'SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md"')
# output result filename
s = s.replace('check_numbers_en_v1_JAS_result.json', 'check_numbers_en_v1_1_JAS_result.json')
out = p.parent / "check_numbers_en_v1_1_JAS.py"
out.write_text(s, encoding="utf-8")
print("written", out.name)
