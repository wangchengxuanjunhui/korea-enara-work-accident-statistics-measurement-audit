# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the five stage 2 Korea documents and log."""
import os, subprocess, json, hashlib, datetime, sys

BASE = os.path.dirname(os.path.abspath(__file__))
STAGE2 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段2-B-韩国工作事故统计测量审计"))
DOCS = ["数据字典.md", "分析计划.md", "结果.md", "独立复核记录.md", "数字对账.md"]
WC = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")

log = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
for d in DOCS:
    p = os.path.join(STAGE2, d)
    b = open(p, "rb").read()
    log["documents"][d] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}

for gate_name, script in [("writing_check", WC), ("gate_text", GT), ("writing_gate", WG)]:
    log[gate_name] = {}
    for d in DOCS:
        p = os.path.join(STAGE2, d)
        rc, out = run([sys.executable, "-X", "utf8", script, p])
        lines = [x for x in out.strip().splitlines() if x.strip()]
        rec = {"rc": rc, "tail": lines[-6:]}
        if gate_name == "writing_gate":
            rec["out_tail"] = lines[-14:]
        log[gate_name][d] = rec
        print("==", gate_name, d, "rc", rc)
        print("\n".join(lines[-8:] if gate_name != "writing_gate" else lines[-14:]))

json.dump(log, open(os.path.join(BASE, "stage2_kr_gates_log.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("saved stage2_kr_gates_log.json")
