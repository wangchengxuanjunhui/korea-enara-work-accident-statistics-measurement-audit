import json
from pathlib import Path
S=Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
t=(S/"Manuscript_en_v1_1_JAS.md").read_text(encoding="utf-8")
u4=json.loads((S/"upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
for k,v in u4["prewritten_paragraphs"].items():
    s = v["text"] if isinstance(v,dict) else (v if isinstance(v,str) else str(v))
    print("U4", k, isinstance(v,dict), s[:35], "IN" if s in t else "MISSING")
u5=json.loads((S/"upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
for k,s in u5["C_placement_and_draft_blocks"]["inserted_sentences"].items():
    print("U5", k, "IN" if s in t else "MISSING", s[:35])
