import pymupdf
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\GateA_proof_Manuscript_en_v1_1_JAS.pdf")
d = pymupdf.open(str(p))
for i in range(18,22):
    txt=d[i].get_text()
    print("=== page", i+1, "words", len(txt.split()))
    print(txt[:600].replace("\n"," | "))
