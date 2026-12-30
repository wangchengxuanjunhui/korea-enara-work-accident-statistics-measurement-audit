# -*- coding: utf-8 -*-
from pathlib import Path

src = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage3\retreat_r07\render_gate_a_pages_korea_v1_1_JAS.py")
dst = src.with_name("render_gate_a_pages_korea_v1_2_JAS.py")
s = src.read_text(encoding="utf-8")
s = s.replace("Korea JAS v1.1 Gate A proof pages", "Korea JAS v1.2 Gate A proof pages")
s = s.replace('PDF = os.path.join(STAGE3, "GateA_proof_Manuscript_en_v1_1_JAS.pdf")',
              'PDF = os.path.join(STAGE3, "GateA_proof_Manuscript_en_v1_2_JAS.pdf")')
s = s.replace('OUT = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round027_korea\\stage3\\retreat_r07\\gate_a_pages_korea_v1_1_JAS"',
              'OUT = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round027_korea\\stage3\\retreat_r07\\gate_a_pages_korea_v1_2_JAS"')
dst.write_text(s, encoding="utf-8", newline="\n")
print("written", dst)
