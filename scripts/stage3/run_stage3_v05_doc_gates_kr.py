# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on Korea v0.5 documents."""
from __future__ import annotations

import datetime
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
FIG = S3 / "figures"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

docs = [
    ("manuscript_v05", S3 / "Manuscript_draft_v0.5.md"),
    ("strobe_v5", S3 / "STROBE_checklist_en_v5_Korea.md"),
    ("figure_captions", FIG / "figure_captions.md"),
    ("table_s1", S3 / "Table_S1_full_series_1998_2025.md"),
    ("numbers_traceability", S3 / "Numbers_traceability_stage3_v05_Korea.md"),
]


def run(cmd: list[str]) -> dict:
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"cmd": cmd, "returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


out = {"generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
all_pass = True
for tag, path in docs:
    wc = run([PY, WRITING_CHECK, str(path)])
    gt = run([PY, GATE_TEXT, str(path), "--json"])
    wg = run([PY, WRITING_GATE, str(path), "--json"])
    gt_json = None
    try:
        gt_json = json.loads(gt["stdout"])
    except Exception:
        pass
    wg_json = None
    try:
        wg_json = json.loads(wg["stdout"])
    except Exception:
        pass
    entry = {
        "path": str(path),
        "bytes": path.stat().st_size,
        "writing_check": wc,
        "gate_text_raw": gt,
        "gate_text_json": gt_json,
        "writing_gate_raw": wg,
        "writing_gate_json": wg_json,
    }
    out["documents"][tag] = entry
    wc_ok = wc["returncode"] == 0
    gt_ok = gt["returncode"] == 0
    wg_ok = wg["returncode"] == 0
    if not (wc_ok and gt_ok and wg_ok):
        all_pass = False
    print(tag, "writing_check", wc["returncode"], "gate_text", gt["returncode"], "writing_gate", wg["returncode"])
    print("writing_check:", (wc["stdout"] + wc["stderr"]).strip()[:500])
    print("gate_text:", (gt["stdout"] + gt["stderr"]).strip()[:500])
    print("writing_gate:", (wg["stdout"] + wg["stderr"]).strip()[:700])

out["all_pass"] = all_pass
(HERE / "stage3_v05_doc_gates_kr.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("all_pass", all_pass)

