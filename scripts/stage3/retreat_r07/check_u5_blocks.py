# -*- coding: utf-8 -*-
import io, json, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
t = (base/"Manuscript_en_v1_JAS.md").read_text(encoding="utf-8")
u5 = json.loads((base/"upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
ins = u5["C_placement_and_draft_blocks"]["inserted_sentences"]
for k, s in ins.items():
    ok = s in t
    print(k, "verbatim:", ok, len(s))
    if not ok:
        print("  start:", s[:100])
        print("  end:", s[-100:])
