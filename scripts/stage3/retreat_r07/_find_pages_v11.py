import pymupdf, re
from pathlib import Path
p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\GateA_proof_Manuscript_en_v1_1_JAS.pdf")
d = pymupdf.open(str(p))
for i,pg in enumerate(d,1):
    t = re.sub(r"\s+"," ",pg.get_text()).strip()
    for key in ["5. Conclusions","Declarations","References","Tables","Figure legends","Table 1."]:
        if key in t:
            print(i, key)
print("pages", len(d))
