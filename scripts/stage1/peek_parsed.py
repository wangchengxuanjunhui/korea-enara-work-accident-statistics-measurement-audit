import json
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\stage1_kr_annual2025.json"
d=json.load(open(p,encoding="utf-8"))
for k,v in d["industry_rows"].items(): print(k, v)
print("---size---")
for k,v in d["size_rows"].items(): print(k, v)
print("footnotes:", d["footnotes"])
print("precise:", d["사고사망만인율_precise"])
