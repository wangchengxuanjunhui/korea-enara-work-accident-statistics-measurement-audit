# -*- coding: utf-8 -*-
"""Derive the R-07 U17 Korea JAS v1.3 Gate A build/render/verify scripts from v1.2."""
from pathlib import Path

D = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07")

# ---- build ----
s = (D / "build_gate_a_proof_korea_v1_2_JAS.py").read_text(encoding="utf-8")
s = s.replace("Build the Korea JAS v1.2 Gate A proof DOCX/PDF from Manuscript_en_v1_2_JAS.md (R-07, U14).",
              "Build the Korea JAS v1.3 Gate A proof DOCX/PDF from Manuscript_en_v1_3_JAS.md (R-07, U17).")
s = s.replace('SRC = STAGE3 / "Manuscript_en_v1_2_JAS.md"', 'SRC = STAGE3 / "Manuscript_en_v1_3_JAS.md"')
s = s.replace('OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx"', 'OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"')
s = s.replace('OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf"', 'OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf"')
s = s.replace('META_JSON = HERE / "gate_a_proof_korea_v1_2_meta.json"', 'META_JSON = HERE / "gate_a_proof_korea_v1_3_meta.json"')
s = s.replace('cp.title = "GateA proof Manuscript_en_v1_2_JAS (R-07)"', 'cp.title = "GateA proof Manuscript_en_v1_3_JAS (R-07)"')
s = s.replace('cp.subject = "Journal of Applied Statistics manuscript v1.2 Gate A proof"', 'cp.subject = "Journal of Applied Statistics manuscript v1.3 Gate A proof"')
assert "v1_2" not in s and "v1.2" not in s, [l for l in s.splitlines() if "v1" in l]
(D / "build_gate_a_proof_korea_v1_3_JAS.py").write_text(s, encoding="utf-8", newline="\n")
print("written build")

# ---- render ----
s = (D / "render_gate_a_pages_korea_v1_2_JAS.py").read_text(encoding="utf-8")
s = s.replace("Korea JAS v1.2 Gate A proof pages", "Korea JAS v1.3 Gate A proof pages")
s = s.replace('PDF = os.path.join(STAGE3, "GateA_proof_Manuscript_en_v1_2_JAS.pdf")',
              'PDF = os.path.join(STAGE3, "GateA_proof_Manuscript_en_v1_3_JAS.pdf")')
s = s.replace(r'OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\gate_a_pages_korea_v1_2_JAS"',
              r'OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\gate_a_pages_korea_v1_3_JAS"')
assert "v1_2" not in s and "v1.2" not in s
(D / "render_gate_a_pages_korea_v1_3_JAS.py").write_text(s, encoding="utf-8", newline="\n")
print("written render")

# ---- verify ----
s = (D / "verify_gate_a_proof_korea_v1_2_JAS.py").read_text(encoding="utf-8")
s = s.replace('"""Independent verification of the R-07 Korea JAS v1.2 Gate A proof (DOCX + PDF)."""',
              '"""Independent verification of the R-07 Korea JAS v1.3 Gate A proof (DOCX + PDF)."""')
s = s.replace('SRC = STAGE3 / "Manuscript_en_v1_2_JAS.md"', 'SRC = STAGE3 / "Manuscript_en_v1_3_JAS.md"')
s = s.replace('DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx"', 'DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"')
s = s.replace('PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf"', 'PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf"')
s = s.replace('META = HERE / "gate_a_proof_korea_v1_2_meta.json"', 'META = HERE / "gate_a_proof_korea_v1_3_meta.json"')
s = s.replace('SRC_SHA = "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6"',
              'SRC_SHA = "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c"')
s = s.replace('chk("SRC_sha", "Manuscript_en_v1_2_JAS.md unchanged (1daebc32...)", sha(SRC) == SRC_SHA, sha(SRC))',
              'chk("SRC_sha", "Manuscript_en_v1_3_JAS.md unchanged (6640bd32...)", sha(SRC) == SRC_SHA, sha(SRC))')
s = s.replace('"break pending official explanation", "R5 flags the same cell from 0.05 to 0.50",',
              '"the 2003 death cell as pending official explanation", "R5 flags the same cell from 0.05 to 0.50",')
s = s.replace('chk("ADV_internal_residue_zero", "no internal pipeline residue left in v1.2 source", not advisories, advisories)',
              'chk("ADV_internal_residue_zero", "no internal pipeline residue left in v1.3 source", not advisories, advisories)')
s = s.replace('chk("ADV_L75_clean", "v1.2 section 2.8 rewritten without U1 to U3 scripts / 203 assertions",',
              'chk("ADV_L75_clean", "v1.3 section 2.8 rewritten without U1 to U3 scripts / 203 assertions",')
s = s.replace('(HERE / "verify_gate_a_proof_korea_v1_2_JAS_result.json")', '(HERE / "verify_gate_a_proof_korea_v1_3_JAS_result.json")')
anchor = 'chk("NO_CHINESE"'
assert anchor in s
extra = '''for tok in ["rounded to two decimals", "checks R1 to R4 were pre-specified", "checks R5 to R9 were pre-specified",
            "at 0.04 ten further cells exceed the 0.04 tolerance", "death change", "accident fatality rate change",
            "for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)",
            "levels 0.92% to 1.02% give +10.87%, printed 10.9%", "The 2025 annual report footnote states",
            "log decomposition from unrounded components", "the 2003 death cell as pending official explanation",
            "accounts for the 23.21 percentage point difference", "the 2025 annual report footnote does not quantify",
            "the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000"]:
    chk("V13_" + tok[:24], f"v1.3 content anchor present: {tok[:56]}", norm(tok) in pdf_norm)
for tok in ["from 0.05 to 0.50).", "recompute as -5.20% (deaths) and -22.45% (accident fatality rate)",
            "the 2003 under-300 change of 10.9% reproduces", "The 2025 report footnote states",
            "a log decomposition attributes", "treat the cell as a break pending official explanation",
            "rises 42.11 percentage points over 1999 to 2025 and explains",
            "which the footnote does not quantify"]:
    chk("V13_absent_" + tok[:18], f"v1.2 old wording absent in v1.3: {tok[:56]}", norm(tok) not in pdf_norm)
'''
s = s.replace(anchor, extra + anchor, 1)
(D / "verify_gate_a_proof_korea_v1_3_JAS.py").write_text(s, encoding="utf-8", newline="\n")
print("written verify")
