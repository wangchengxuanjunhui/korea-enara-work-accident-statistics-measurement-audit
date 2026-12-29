# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the two stage 1 Korea documents and log."""
import os, subprocess, json, hashlib, datetime, sys

BASE = os.path.dirname(os.path.abspath(__file__))
STAGE1 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段1-B-韩国工作事故统计测量审计"))
DOCS = [
    "2026-12-29-韩国产业灾害统计测量审计-阶段1正式查新与可行性简报.md",
    "创新性评估.md",
]
WC = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    return p.returncode, out

log = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
for d in DOCS:
    p = os.path.join(STAGE1, d)
    b = open(p, "rb").read()
    log["documents"][d] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}

for gate_name, script in [("writing_check", WC), ("gate_text", GT), ("writing_gate", WG)]:
    log[gate_name] = {}
    for d in DOCS:
        p = os.path.join(STAGE1, d)
        rc, out = run([sys.executable, "-X", "utf8", script, p])
        rec = {"rc": rc, "tail": out.strip().splitlines()[-6:] if out.strip() else []}
        if gate_name == "writing_gate":
            rec["out_tail"] = out.strip().splitlines()[-14:]
        log[gate_name][d] = rec
        print(gate_name, d, "rc", rc)
        print("\n".join(rec["tail"]))
        if gate_name == "writing_gate":
            print("\n".join(rec.get("out_tail", [])))
        print("-" * 30)

with open(os.path.join(BASE, "stage1_kr_gates_log.json"), "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=2)
print("saved stage1_kr_gates_log.json")
