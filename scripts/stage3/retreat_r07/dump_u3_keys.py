# -*- coding: utf-8 -*-
import io, json, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
for fn in ["upgrade_U1_framework_JAS.json","upgrade_U2_external_benchmark_JAS.json","upgrade_U3_uncertainty_robustness_JAS.json"]:
    d = json.loads((base/fn).read_text(encoding="utf-8"))
    print("=====", fn)
    def walk(o, pre=""):
        if isinstance(o, dict):
            for k,v in o.items():
                if isinstance(v, dict):
                    if len(v)>8:
                        print(pre+k, "dict keys:", list(v.keys())[:25])
                    else:
                        walk(v, pre+k+".")
                elif isinstance(v, list):
                    print(pre+k, "list", len(v), (str(v[:2])[:120] if v else ""))
                else:
                    if pre.count(".") <= 2:
                        print(pre+k, "=", str(v)[:100])
    walk(d)
