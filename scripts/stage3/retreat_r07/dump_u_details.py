import json, pathlib, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")

u4 = json.loads((base/"upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
print("=== U4 prewritten ===")
for k,v in u4["prewritten_paragraphs"].items():
    print("---", k)
    print(json.dumps(v, ensure_ascii=False, indent=1))
print("=== U4 reader_implications ===")
print(json.dumps(u4["reader_implications"], ensure_ascii=False, indent=1))
print("=== U4 claim_ladder ===")
for c in u4["claim_ladder"]:
    print(json.dumps(c, ensure_ascii=False))
print("=== U4 wording_rules ===")
for c in u4["wording_rules"]:
    print(json.dumps(c, ensure_ascii=False))
