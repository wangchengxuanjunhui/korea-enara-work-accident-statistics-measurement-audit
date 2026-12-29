import re,os
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\期刊登记表.md"
t=open(p,encoding="utf-8").read()
for kw in ["Occupational and Environmental Medicine","Scandinavian Journal of Work","Journal of Public Health","Medicine","BMJ Open"]:
    idx=[m.start() for m in re.finditer(re.escape(kw), t)]
    print("##",kw,len(idx))
    for i in idx[:4]:
        line=t[max(0,t.rfind("\n",0,i)+1):t.find("\n",i)]
        print("  ",line[:260])
