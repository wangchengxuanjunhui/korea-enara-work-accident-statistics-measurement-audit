import json
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\stage1_kr_analysis.json"
d=json.load(open(p,encoding="utf-8"))
print(json.dumps(d["annual2025"]["size_sum_checks"],ensure_ascii=False,indent=1))
print(json.dumps(d["annual2025"]["industry_key"]["광업"],ensure_ascii=False))
print(json.dumps(d["annual2025"]["industry_key"]["건설업"],ensure_ascii=False))
print(json.dumps(d["annual2025"]["industry_key"]["제조업"],ensure_ascii=False))
print(json.dumps(d["size_rows"].get("5인미만"),ensure_ascii=False))
