# -*- coding: utf-8 -*-
import io, os, subprocess, sys
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
LOGS = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "logs"
PY = sys.executable
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"
targets = [
    (STAGE3 / "STROBE_checklist_en_v1_JAS.md", "STROBE_v1", "writing_check_STROBE_v1.txt", "gate_text_STROBE_v1.txt", "writing_gate_STROBE_v1.txt"),
    (STAGE3 / "Supplementary_Tables_S1_S6_Korea_JAS.md", "S1_S6", "writing_check_S1_S6.txt", "gate_text_S1_S6.txt", "writing_gate_S1_S6.txt"),
    (STAGE3 / "upgrade_U8_strobe_supp_v1_JAS.md", "U8_summary", "writing_check_U8_summary.txt", "gate_text_U8_summary.txt", "writing_gate_U8_summary.txt"),
    (STAGE3 / "论证链自检.md", "R07_u8_argument_chain", "writing_check_R07_u8_argument_chain.txt", "gate_text_R07_u8_argument_chain.txt", "writing_gate_R07_u8_argument_chain.txt"),
    (STAGE3 / "AI使用记录.md", "R07_u8_ai_record", "writing_check_R07_u8_ai_record.txt", "gate_text_R07_u8_ai_record.txt", "writing_gate_R07_u8_ai_record.txt"),
]
jobs = []
for p, tag, wc, gt, wg in targets:
    jobs.append((wc, [PY, str(ROOT / "_ops/scripts/writing_check.py"), str(p)]))
    jobs.append((gt, [PY, r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py", str(p)]))
    jobs.append((wg, [PY, r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py", str(p)]))
for name, cmd in jobs:
    r = subprocess.run(cmd, capture_output=True, env=env)
    out = r.stdout.decode("utf-8", errors="replace")
    if r.stderr:
        out += "\n[stderr]\n" + r.stderr.decode("utf-8", errors="replace")
    (LOGS / name).write_text(out, encoding="utf-8")
    print("==", name, "rc", r.returncode, "bytes", len(out.encode("utf-8")))
