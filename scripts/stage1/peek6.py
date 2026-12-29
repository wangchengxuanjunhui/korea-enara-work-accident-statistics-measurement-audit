import json
d=json.load(open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage1\stage1_kr_gates_log.json",encoding="utf-8"))
for doc,rec in d["writing_gate"].items():
    print("====",doc,"rc",rec["rc"])
    print("\n".join(rec.get("out_tail",[])))
