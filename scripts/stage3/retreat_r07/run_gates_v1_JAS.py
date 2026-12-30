# -*- coding: utf-8 -*-
import io, os, subprocess, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
MS = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计" / "Manuscript_en_v1_JAS.md"
STAGE3 = MS.parent
LOGS = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "logs"
LOGS.mkdir(parents=True, exist_ok=True)

PY = sys.executable
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
jobs = [
    ("writing_check_Manuscript_en_v1_JAS.txt", [PY, str(ROOT / "_ops/scripts/writing_check.py"), str(MS)]),
    ("gate_text_Manuscript_en_v1_JAS.txt", [PY, r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py", str(MS)]),
    ("writing_gate_Manuscript_en_v1_JAS.txt", [PY, r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py", str(MS)]),
    ("check_correspondence_email_R07_v1.txt", [PY, str(ROOT / "_ops/scripts/check_correspondence_email.py"), str(STAGE3)]),
    ("paper_quality_gate_R07_v1.txt", [PY, str(ROOT / "_ops/scripts/paper_quality_gate.py"), str(STAGE3)]),
]
for name, cmd in jobs:
    r = subprocess.run(cmd, capture_output=True, env=env)
    out = r.stdout.decode("utf-8", errors="replace")
    if r.stderr:
        out += "\n[stderr]\n" + r.stderr.decode("utf-8", errors="replace")
    (LOGS / name).write_text(out, encoding="utf-8")
    print("==", name, "rc", r.returncode)
    print(out[-900:])
