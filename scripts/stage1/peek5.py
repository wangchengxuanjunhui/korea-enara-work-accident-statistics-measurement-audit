import json
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\stage1_kr_analysis.json"
d=json.load(open(p,encoding="utf-8"))
print(json.dumps(d["summary"],ensure_ascii=False,indent=1))
print("----a25 rates----")
a=d["annual2025"]
print(json.dumps({k:a[k] for k in a if k not in ("v2025","industry_key")},ensure_ascii=False,indent=1))
