# -*- coding: utf-8 -*-
"""Run U21 document gates on the package record and the two maintained phase-3 records,
plus gate_text on the three package DOCX files and the quality gates."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
PKG = S3 / "投稿包_JAS_v1.3"
R07 = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = R07 / "logs"
LOGS.mkdir(parents=True, exist_ok=True)

docs = {
    "u21_record": S3 / "投稿包_JAS_v1.3组装与核验记录_2026-12-31.md",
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
        if tool == "writing_check" and doc.suffix.lower() != ".md":
            continue
        r = subprocess.run(base + [str(doc)], capture_output=True)
        text = None
        for enc in ("utf-8", "gb18030"):
            try:
                text = r.stdout.decode(enc)
                break
            except Exception:
                text = None
        if text is None:
            text = r.stdout.decode("utf-8", errors="replace")
        text += "\n---STDERR---\n" + r.stderr.decode("utf-8", errors="replace")
        p = LOGS / f"U21_extra_{tool}_{tag}.txt"
        p.write_text(text, encoding="utf-8")
        meta[tag][tool] = {"exit": r.returncode, "log": p.name}
        print(tag, tool, r.returncode)

for tag, doc in [
    ("ms_docx", PKG / "Manuscript_en_v1_3_JAS.docx"),
    ("supp_docx", PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx"),
    ("strobe_docx", PKG / "STROBE_checklist_en_v1_3_JAS.docx"),
]:
    r = subprocess.run(tools["gate_text"] + [str(doc)], capture_output=True)
    text = None
    for enc in ("utf-8", "gb18030"):
        try:
            text = r.stdout.decode(enc)
            break
        except Exception:
            text = None
    if text is None:
        text = r.stdout.decode("utf-8", errors="replace")
    text += "\n---STDERR---\n" + r.stderr.decode("utf-8", errors="replace")
    p = LOGS / f"U21_docx_gate_text_{tag}.txt"
    p.write_text(text, encoding="utf-8")
    meta[f"docx_{tag}"] = {"exit": r.returncode, "log": p.name}
    print(tag, "gate_text", r.returncode)

for tag, script in [("check_correspondence_email", ROOT / "_ops/scripts/check_correspondence_email.py"),
                    ("paper_quality_gate", ROOT / "_ops/scripts/paper_quality_gate.py")]:
    r = subprocess.run([sys.executable, str(script), str(S3)], capture_output=True)
    raw = None
    for enc in ("utf-8", "gb18030"):
        try:
            raw = (r.stdout + b"\n---STDERR---\n" + r.stderr).decode(enc)
            break
        except Exception:
            raw = None
    if raw is None:
        raw = (r.stdout + b"\n---STDERR---\n" + r.stderr).decode("gb18030", errors="replace")
    p = LOGS / f"U21_extra_{tag}.txt"
    p.write_text(raw, encoding="utf-8")
    meta[tag] = {"exit": r.returncode, "log": p.name}
    print(tag, r.returncode)

(LOGS / "U21_gate_runs.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
