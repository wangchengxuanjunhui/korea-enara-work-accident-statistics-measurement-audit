# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the v0.5 OEM proof record."""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
DOC = S3 / "阶段3_v0.5_OEM门A校样与门C与校样writing-gate记录_20261229.md"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

out = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "doc": DOC.name}
wc = subprocess.run([PY, WRITING_CHECK, str(DOC)], capture_output=True, text=True, encoding="utf-8", errors="replace")
gt = subprocess.run([PY, GATE_TEXT, str(DOC), "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace")
wg = subprocess.run([PY, WRITING_GATE, str(DOC), "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace")
out["writing_check"] = {"returncode": wc.returncode, "stdout": wc.stdout.strip(), "stderr": wc.stderr.strip()}
out["gate_text"] = {"returncode": gt.returncode, "raw": (gt.stdout + gt.stderr).strip()[:4000]}
try:
    out["gate_text"]["json"] = json.loads(gt.stdout)
except Exception:
    pass
out["writing_gate"] = {"returncode": wg.returncode, "raw": (wg.stdout + wg.stderr).strip()[:6000]}
try:
    arr = json.loads(wg.stdout)
    info = arr[0] if isinstance(arr, list) and arr else (arr if isinstance(arr, dict) else {})
    ai = info.get("ai", {}) if isinstance(info.get("ai"), dict) else {}
    out["writing_gate"]["level"] = info.get("level")
    out["writing_gate"]["reason"] = info.get("reason")
    out["writing_gate"]["ai_score"] = ai.get("ai_score")
    out["writing_gate"]["ai_risk"] = ai.get("risk")
except Exception:
    pass
out["all_pass"] = (wc.returncode == 0 and gt.returncode == 0 and wg.returncode == 0)
out["doc_bytes"] = DOC.stat().st_size
out["doc_sha256"] = hashlib.sha256(DOC.read_bytes()).hexdigest()
p = HERE / "stage3_v05_oem_record_gates_kr.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("writing_check", wc.returncode)
print(wc.stdout.strip())
print("gate_text", gt.returncode, "fail/warn:", (out.get("gate_text", {}).get("json") or {}).get("fail"), (out.get("gate_text", {}).get("json") or {}).get("warn"))
print("writing_gate", wg.returncode, out["writing_gate"].get("level"), out["writing_gate"].get("reason"), out["writing_gate"].get("ai_score"))
print("all_pass", out["all_pass"])
print("sha", out["doc_sha256"])
