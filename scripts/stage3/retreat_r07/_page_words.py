import pymupdf
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\GateA_proof_Manuscript_en_v1_JAS.pdf")
d = pymupdf.open(str(p))
tot=0
for i in range(min(26,len(d))):
    txt=d[i].get_text()
    w=len(txt.split())
    tot+=w
    print(i+1, w, txt.strip().split("\n")[0][:70])
print("total p1-p25", tot)
