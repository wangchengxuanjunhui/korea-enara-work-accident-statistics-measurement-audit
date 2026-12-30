# -*- coding: utf-8 -*-
from pathlib import Path

src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\build_gate_a_proof_korea_v1_1_JAS.py")
dst = src.with_name("build_gate_a_proof_korea_v1_2_JAS.py")
s = src.read_text(encoding="utf-8")
s = s.replace("Build the Korea JAS v1.1 Gate A proof DOCX/PDF from Manuscript_en_v1_1_JAS.md (R-07, U12).",
              "Build the Korea JAS v1.2 Gate A proof DOCX/PDF from Manuscript_en_v1_2_JAS.md (R-07, U14).")
s = s.replace('SRC = STAGE3 / "Manuscript_en_v1_1_JAS.md"', 'SRC = STAGE3 / "Manuscript_en_v1_2_JAS.md"')
s = s.replace('OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx"', 'OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx"')
s = s.replace('OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf"', 'OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf"')
s = s.replace('META_JSON = HERE / "gate_a_proof_korea_v1_1_meta.json"', 'META_JSON = HERE / "gate_a_proof_korea_v1_2_meta.json"')
s = s.replace('cp.title = "GateA proof Manuscript_en_v1_1_JAS (R-07)"', 'cp.title = "GateA proof Manuscript_en_v1_2_JAS (R-07)"')
s = s.replace('cp.subject = "Journal of Applied Statistics manuscript v1.1 Gate A proof"', 'cp.subject = "Journal of Applied Statistics manuscript v1.2 Gate A proof"')
assert "v1_1" not in s and "v1.1" not in s, [l for l in s.splitlines() if "v1" in l]
dst.write_text(s, encoding="utf-8", newline="\n")
print("written", dst)
