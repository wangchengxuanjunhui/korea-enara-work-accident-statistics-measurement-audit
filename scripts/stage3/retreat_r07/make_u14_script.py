# -*- coding: utf-8 -*-
from pathlib import Path

src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_u12_strobe_supp_v1_1_JAS.py")
dst = src.with_name("build_u14_strobe_supp_v1_2_JAS.py")
s = src.read_text(encoding="utf-8")
s = s.replace('"""Build STROBE_checklist_en_v1_1_JAS.md and Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md\nfor R-07 step 3 U8 (rebuild STROBE v1 and supplementary tables S1 to S6 against Manuscript_en_v1_JAS.md)."""',
              '"""Build STROBE_checklist_en_v1_2_JAS.md and Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md\nfor R-07 step 3 U14 (rebuild STROBE v1.2 and supplementary tables S1 to S6 against Manuscript_en_v1_2_JAS.md)."""')
s = s.replace('MS = S3 / "Manuscript_en_v1_1_JAS.md"', 'MS = S3 / "Manuscript_en_v1_2_JAS.md"')
s = s.replace('STROBE_OUT = S3 / "STROBE_checklist_en_v1_1_JAS.md"', 'STROBE_OUT = S3 / "STROBE_checklist_en_v1_2_JAS.md"')
s = s.replace('SUPP_OUT = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md"', 'SUPP_OUT = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md"')
s = s.replace('META_OUT = SRC / "build_u12_strobe_supp_v1_1_result.json"', 'META_OUT = SRC / "build_u14_strobe_supp_v1_2_result.json"')
s = s.replace('chk("I-01", "Manuscript_en_v1_1_JAS.md 319 lines, 54,407 bytes, sha aea4b9f6",\n    N == 319 and MS.stat().st_size == 54407 and sha(MS).startswith("aea4b9f6dc2a56d5"),',
              'chk("I-01", "Manuscript_en_v1_2_JAS.md 319 lines, 54,620 bytes, sha 1daebc32",\n    N == 319 and MS.stat().st_size == 54620 and sha(MS).startswith("1daebc3226123a03"),')
s = s.replace('Unstructured single-paragraph abstract of 199 words (limit 200)', 'Unstructured single-paragraph abstract of 182 words (limit 200)')
s = s.replace('Manuscript: `Manuscript_en_v1_1_JAS.md` (319 lines, 54,407 bytes, SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82).',
              'Manuscript: `Manuscript_en_v1_2_JAS.md` (319 lines, 54,620 bytes, SHA-256 1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6).')
s = s.replace('`Manuscript_en_v1_1_JAS.md` (319 lines, 54,407 bytes, SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82), Journal of Applied Statistics',
              '`Manuscript_en_v1_2_JAS.md` (319 lines, 54,620 bytes, SHA-256 1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6), Journal of Applied Statistics')
s = s.replace('All line numbers refer to Manuscript_en_v1_1_JAS.md.', 'All line numbers refer to Manuscript_en_v1_2_JAS.md.')
s = s.replace('| Item | Recommendation | Section and line (Manuscript_en_v1_1_JAS.md) | Status | Note |', '| Item | Recommendation | Section and line (Manuscript_en_v1_2_JAS.md) | Status | Note |')
s = s.replace('"unit": "R-07 step 3 U12 STROBE v1.1 and supplementary tables S1-S6 rebuild",', '"unit": "R-07 step 3 U14 STROBE v1.2 and supplementary tables S1-S6 rebuild",')
anchor = 'passed = sum(1 for c in CHECKS if c["ok"])'
extra = '''chk("V12-01", "v1.2 manuscript carries the revised framework wording and admissible bound",
    "measurement-audit framework" in ms_text and "0.0939" in ms_text and "0.1178" in ms_text
    and "descriptive trend bounds" in ms_text and "non-inferential" in ms_text)
chk("V12-02", "STROBE v1.2 carries 182 abstract words and no stale 199-word claim",
    "182 words" in strobe_text and "199 words" not in strobe_text)
chk("V12-03", "v1.2 removal of overstrong transfer claims kept out of STROBE",
    "transferable" not in ms_text and "novel" not in ms_text)
chk("V12-04", "supplementary header points to Manuscript_en_v1_2_JAS.md with current SHA-256",
    "`Manuscript_en_v1_2_JAS.md` (319 lines, 54,620 bytes, SHA-256 1daebc32" in supp_text
    and "Manuscript_en_v1_1_JAS.md" not in supp_text and "Manuscript_en_v1_1_JAS.md" not in strobe_text)

'''
assert anchor in s
s = s.replace(anchor, extra + anchor)
dst.write_text(s, encoding="utf-8", newline="\n")
print("written", dst)
