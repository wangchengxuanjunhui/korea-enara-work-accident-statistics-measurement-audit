import pymupdf, re
d=pymupdf.open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\GateA_proof_Manuscript_en_v1_1_JAS.pdf")
img=[]; tabs=[]
for i,pg in enumerate(d,1):
    if pg.get_images(full=True): img.append(i)
    if "Table 1." in re.sub(r"\s+"," ",pg.get_text()): tabs.append(("T1",i))
    if "Table 4." in re.sub(r"\s+"," ",pg.get_text()): tabs.append(("T4",i))
print("img",img,"tabs",tabs,"pages",len(d))
