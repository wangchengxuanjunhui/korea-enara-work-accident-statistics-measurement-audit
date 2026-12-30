from pathlib import Path
src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\check_en_v1_JAS.py")
t = src.read_text(encoding="utf-8")
reps = [
    ("R-07 step 3 U7: Manuscript_en_v1_JAS.md assembly", "R-07 step 3 U12: Manuscript_en_v1_1_JAS.md assembly (v1.1 compressed, 20-page target)"),
    ('MS = STAGE3 / "Manuscript_en_v1_JAS.md"', 'MS = STAGE3 / "Manuscript_en_v1_1_JAS.md"'),
    ('OUT = SRC / "check_en_v1_JAS_result.json"', 'OUT = SRC / "check_en_v1_1_JAS_result.json"'),
    ('chk("S-01", "manuscript exists, UTF-8, non-empty", len(raw) > 50000, len(raw))',
     'chk("S-01", "manuscript exists, UTF-8, non-empty", len(raw) > 45000, len(raw))'),
    ('chk("S-08", "body word count between 6,000 and 8,000", 6000 <= body_words <= 8000, body_words)',
     'chk("S-08", "body word count between 4,500 and 5,700 (v1.1 compressed for 20-page limit)", 4500 <= body_words <= 5700, body_words)'),
    ('"unit": "R-07 step 3 U7 JAS English upgrade manuscript v1 assembly check"',
     '"unit": "R-07 step 3 U12 JAS English upgrade manuscript v1.1 assembly check"'),
]
for a,b in reps:
    assert a in t, a[:50]
    t = t.replace(a,b)
# add checks for v1.1 changes
anchor = 'chk("C-14", "no explicit em dash", "—" not in t)'
add = anchor + '\nchk("C-15", "L75 internal pipeline code removed (no U1 to U3 scripts; 203 verification assertions)",\n    "U1 to U3" not in t and "203 assertions" not in t and "203 verification assertions" in t)\nchk("C-16", "v1.1 body compressed at least 1,700 words below v1", 7261 - body_words >= 1700, 7261 - body_words)'
assert anchor in t
t = t.replace(anchor, add)
out = src.parent / "check_en_v1_1_JAS.py"
out.write_text(t, encoding="utf-8")
print("written", out.name)
