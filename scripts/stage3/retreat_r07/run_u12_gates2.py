# -*- coding: utf-8 -*-
import json, subprocess, sys
from pathlib import Path
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
LOGS = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "logs"
docs = {
    "manuscript_v1_1": S3 / "Manuscript_en_v1_1_JAS.md",
    "STROBE_v1_1": S3 / "STROBE_checklist_en_v1_1_JAS.md",
    "Supp_v1_1": S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md",
}
tools = {
    "writing_check": [sys.executable, str(ROOT / "_ops/scripts/writing_check.py")],
    "gate_text": [sys.executable, r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"],
    "writing_gate": [sys.executable, r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"],
}
for tag, doc in docs.items():
    for tool, base in tools.items():
        r = subprocess.run(base + [str(doc)], capture_output=True)
        out = r.stdout
        text = None
        for enc in ("utf-8", "gb18030"):
            try:
                text = out.decode(enc); break
            except Exception:
                pass
        if text is None:
            text = out.decode("utf-8", errors="replace")
        text += "\n---STDERR---\n" + r.stderr.decode("utf-8", errors="replace")
        (LOGS / f"U12_{tool}_{tag}.txt").write_text(text, encoding="utf-8")
        print(tag, tool, r.returncode)
