import re
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache\kr_att_2025_annual_text.txt"
t=open(p,encoding="utf-8").read()
for kw in ["근로자수","근로자 수","전체 근로자","재해율","연도별"]:
    idxs=[m.start() for m in re.finditer(kw,t)]
    print("##",kw,len(idxs),idxs[:8])
print(t[7800:11500].replace("\t"," | ")[:3700])
