# -*- coding: utf-8 -*-
from pathlib import Path

src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\verify_gate_a_proof_korea_v1_1_JAS.py")
dst = src.with_name("verify_gate_a_proof_korea_v1_2_JAS.py")
s = src.read_text(encoding="utf-8")
s = s.replace('"""Independent verification of the R-07 Korea JAS v1.1 Gate A proof (DOCX + PDF)."""',
              '"""Independent verification of the R-07 Korea JAS v1.2 Gate A proof (DOCX + PDF)."""')
s = s.replace('SRC = STAGE3 / "Manuscript_en_v1_1_JAS.md"', 'SRC = STAGE3 / "Manuscript_en_v1_2_JAS.md"')
s = s.replace('DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx"', 'DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx"')
s = s.replace('PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf"', 'PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf"')
s = s.replace('META = HERE / "gate_a_proof_korea_v1_1_meta.json"', 'META = HERE / "gate_a_proof_korea_v1_2_meta.json"')
s = s.replace('SRC_SHA = "aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"',
              'SRC_SHA = "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6"')
s = s.replace('chk("SRC_sha", "Manuscript_en_v1_1_JAS.md unchanged (aea4b9f6...)", sha(SRC) == SRC_SHA, sha(SRC))',
              'chk("SRC_sha", "Manuscript_en_v1_2_JAS.md unchanged (1daebc32...)", sha(SRC) == SRC_SHA, sha(SRC))')
s = s.replace('"Table 4. Trend uncertainty for the five annual series, 1998-2025",',
              '"Table 4. Descriptive trend bounds for the five annual series, 1998-2025",')
s = s.replace('"Descriptive trend bounds for the five annual series, 1998-2025"', '"Descriptive trend bounds for the five annual series, 1998-2025"')
s = s.replace('(4, "Table 4. Trend uncertainty for the five annual series, 1998-2025",',
              '(4, "Table 4. Descriptive trend bounds for the five annual series, 1998-2025",')
s = s.replace('chk("ADV_internal_residue_zero", "no internal pipeline residue left in v1.1 source", not advisories, advisories)',
              'chk("ADV_internal_residue_zero", "no internal pipeline residue left in v1.2 source", not advisories, advisories)')
s = s.replace('chk("ADV_L75_clean", "v1.1 section 2.8 rewritten without U1 to U3 scripts / 203 assertions",',
              'chk("ADV_L75_clean", "v1.2 section 2.8 rewritten without U1 to U3 scripts / 203 assertions",')
s = s.replace('(HERE / "verify_gate_a_proof_korea_v1_1_JAS_result.json")', '(HERE / "verify_gate_a_proof_korea_v1_2_JAS_result.json")')
# add v1.2 content anchors
anchor = 'chk("NO_CHINESE"'
extra = '''for tok in ["0.0939", "0.1178", "admissible rounding bound", "descriptive trend bounds", "non-inferential",
            "formalises a measurement-audit framework", "approximately the printed 10.9%",
            "break pending official explanation", "R5 flags the same cell from 0.05 to 0.50",
            "The 2003 death change remains unresolved", "not Cohen's kappa"]:
    chk("V12_" + tok[:24], f"v1.2 content anchor present: {tok[:48]}", norm(tok) in pdf_norm)
for tok in ["transferable", "novel", "U1 to U3"]:
    chk("V12_absent_" + tok[:16], f"v1.2 removed wording absent: {tok}", norm(tok) not in pdf_norm)
'''
assert anchor in s
s = s.replace(anchor, extra + anchor, 1)
dst.write_text(s, encoding="utf-8", newline="\n")
print("written", dst)
