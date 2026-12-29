import os,re
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache\kr_att_2025_annual_text.txt"
t=open(p,encoding="utf-8").read()
for kw in ["적용근로자","300인","산재보험","가입","전체 산업재해 현황","재해자수"]:
    idxs=[m.start() for m in re.finditer(kw,t)]
    print("##",kw,len(idxs),idxs[:6])
i=t.find("적용근로자")
print(t[i-400:i+1200])
