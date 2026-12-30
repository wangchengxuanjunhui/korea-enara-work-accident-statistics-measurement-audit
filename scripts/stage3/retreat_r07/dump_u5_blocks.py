# -*- coding: utf-8 -*-
import io, json, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
d = json.loads((base/"upgrade_U5_selfcitations_JAS.json").read_text(encoding="utf-8"))
b = d["C_placement_and_draft_blocks"]
for k, v in b.items():
    print("==", k, type(v).__name__)
    if isinstance(v, dict):
        print("  keys:", list(v.keys()))
        for kk, vv in v.items():
            if isinstance(vv, str) and len(vv) > 60:
                print("   ", kk, ":", vv[:100].replace("\n"," "))
    elif isinstance(v, list):
        print("  len", len(v))
        for it in v:
            if isinstance(it, dict):
                print("  item keys:", list(it.keys()))
                for kk, vv in it.items():
                    if isinstance(vv, str) and len(vv) > 60:
                        print("   ", kk, ":", vv[:80].replace("\n"," "))
