import re, html, os
base=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\_cache"
t=open(os.path.join(base,"kr_att_2025_annual_text.txt"),encoding="utf-8").read()
for k in ["가입자수","2025년","22,754,436"]:
    i=t.find(k); print(k, repr(t[i-60:i+120]))
raw=open(os.path.join(base,"kr_idx1514.html"),encoding="utf-8",errors="ignore").read()
x=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",raw)))
for k in ["14.7.1","산업재해 현황분석"]:
    i=x.find(k); print(k, repr(x[i-80:i+100]))
