# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the two new stage 2 Korea docs and log."""
import hashlib, json, os, subprocess, sys
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
STAGE2 = os.path.abspath(os.path.join(BASE, "..", "..", "..", "阶段2-B-韩国工作事故统计测量审计"))
DOCS = ["历史年度报告核对_条件二与断点.md", "阶段2_历史年度报告核对与条件二核实记录_20261229.md"]
WC = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


log = {"generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
for d in DOCS:
    p = os.path.join(STAGE2, d)
    b = open(p, "rb").read()
    log["documents"][d] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}

log["writing_check"] = {}
log["gate_text"] = {}
log["writing_gate"] = {}
for d in DOCS:
    p = os.path.join(STAGE2, d)
    rc, out = run([sys.executable, "-X", "utf8", WC, p])
    lines = [x for x in out.strip().splitlines() if x.strip()]
    log["writing_check"][d] = {"rc": rc, "tail": lines[-6:]}
    print("WC", d, rc, lines[-1])

    rc, out = run([sys.executable, "-X", "utf8", GT, p])
    lines = [x for x in out.strip().splitlines() if x.strip()]
    log["gate_text"][d] = {"rc": rc, "tail": lines[-4:]}
    print("GT", d, rc, lines[-1])

    rc, out = run([sys.executable, "-X", "utf8", WG, p])
    lines = [x for x in out.strip().splitlines() if x.strip()]
    ai_line = [x for x in lines if "AI 率" in x]
    verdict = [x for x in lines if "判定" in x]
    log["writing_gate"][d] = {"rc": rc, "ai": ai_line[:1], "verdict": verdict[:1], "tail": lines[:12]}
    print("WG", d, rc, ai_line[:1], verdict[:1])

# also attach verify results meta
vpath = os.path.join(STAGE2, "stage2_kr_hist_annual_verify.json")
v = json.loads(open(vpath, encoding="utf-8").read())
log["verify"] = {"n_checks": v["n_checks"], "n_fail": v["n_fail"], "all_pass": v["all_pass"],
                 "sha256": hashlib.sha256(open(vpath, "rb").read()).hexdigest()}

log["all_pass"] = (
    all(r["rc"] == 0 for r in log["writing_check"].values())
    and all("FAIL 0" in " ".join(r["tail"]) or r["rc"] == 0 for r in log["gate_text"].values())
    and all("PASS" in " ".join(r["verdict"]) for r in log["writing_gate"].values())
    and v["all_pass"]
)
json.dump(log, open(os.path.join(STAGE2, "stage2_kr_hist_annual_gates.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("all_pass", log["all_pass"])
print("saved stage2_kr_hist_annual_gates.json")
