# -*- coding: utf-8 -*-
"""Run U14 document gates and save logs under logs/."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
LOGS = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "logs"
LOGS.mkdir(parents=True, exist_ok=True)
docs = {
    "GateA_record_v1_2": S3 / "门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md",
    "U14_summary": S3 / "upgrade_U14_strobe_supp_gateA_v1_2_JAS.md",
    "manuscript_v1_2": S3 / "Manuscript_en_v1_2_JAS.md",
    "STROBE_v1_2": S3 / "STROBE_checklist_en_v1_2_JAS.md",
    "Supp_v1_2": S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md",
    "argument_chain": S3 / "论证链自检.md",
    "AI_record": S3 / "AI使用记录.md",
}
tools = {
    "writing_check": [sys.executable, str(ROOT / "_ops/scripts/writing_check.py")],
    "gate_text": [sys.executable, r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"],
    "writing_gate": [sys.executable, r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"],
}
meta = {}
for tag, doc in docs.items():
    meta[tag] = {}
    for tool, base in tools.items():
        r = subprocess.run(base + [str(doc)], capture_output=True)
        out = r.stdout
        text = None
        for enc in ("utf-8", "gb18030"):
            try:
                text = out.decode(enc)
                break
            except Exception:
                text = None
        if text is None:
            text = out.decode("utf-8", errors="replace")
        text += "\n---STDERR---\n" + r.stderr.decode("utf-8", errors="replace")
        p = LOGS / f"U14_{tool}_{tag}.txt"
        p.write_text(text, encoding="utf-8")
        meta[tag][tool] = {"exit": r.returncode, "log": p.name}
        print(tag, tool, r.returncode)
meta["quality"] = {}
for tag, script in [("check_correspondence_email", ROOT / "_ops/scripts/check_correspondence_email.py"),
                    ("paper_quality_gate", ROOT / "_ops/scripts/paper_quality_gate.py")]:
    r = subprocess.run([sys.executable, str(script), str(S3)], capture_output=True)
    raw = (r.stdout + b"\n---STDERR---\n" + r.stderr).decode("utf-8", errors="replace")
    p = LOGS / f"U14_{tag}.txt"
    p.write_text(raw, encoding="utf-8")
    meta["quality"][tag] = {"exit": r.returncode, "log": p.name}
    print(tag, r.returncode)

(LOGS / "U14_gate_runs.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
