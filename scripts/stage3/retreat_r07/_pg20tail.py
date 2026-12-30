import pymupdf
d=pymupdf.open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计\GateA_proof_Manuscript_en_v1_1_JAS.pdf")
t=d[19].get_text()
print(t[-800:])
