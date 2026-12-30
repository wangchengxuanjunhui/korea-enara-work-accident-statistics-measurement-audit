# -*- coding: utf-8 -*-
import io, json, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
t = (base / "Manuscript_en_v1_JAS.md").read_text(encoding="utf-8")
u4 = json.loads((base/"upgrade_U4_claim_calibration_JAS.json").read_text(encoding="utf-8"))
for k in ["conclusions", "implications", "abstract_conclusion"]:
    s = u4["prewritten_paragraphs"][k]["text"]
    print(k, "verbatim:", s in t, "| len", len(s))
    if s not in t:
        # find close
        for i in range(0, len(t), 50):
            pass
        print("  first 80:", s[:80])
u5 = json.loads((base/"upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
print("u5 keys:", list(u5.keys()))
# print structure of blocks
for k, v in u5.items():
    if isinstance(v, list) and v and isinstance(v[0], dict):
        print(k, len(v), list(v[0].keys()))
