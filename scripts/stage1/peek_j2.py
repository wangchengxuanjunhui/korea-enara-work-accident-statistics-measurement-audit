import re
t=open(r"C:\Users\ThinkBook\Desktop\MyAIWork\期刊登记表.md",encoding="utf-8").read()
for kw in ["| Occupational and Environmental Medicine |","| Scandinavian Journal of Work, Environment & Health |","| Journal of Public Health |"]:
    i=t.find(kw)
    if i>=0:
        line=t[i:t.find("\n",i)]
        print(line[:900]); print("-----")
