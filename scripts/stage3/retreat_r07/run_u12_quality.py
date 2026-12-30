import subprocess, sys
from pathlib import Path
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
LOGS = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07" / "logs"
for tag, script in [("check_correspondence_email", ROOT/"_ops/scripts/check_correspondence_email.py"),
                    ("paper_quality_gate", ROOT/"_ops/scripts/paper_quality_gate.py")]:
    r = subprocess.run([sys.executable, str(script), str(S3)], capture_output=True)
    out = (r.stdout + b"\n---STDERR---\n" + r.stderr)
    text = None
    for enc in ("utf-8","gb18030"):
        try:
            text = out.decode(enc); break
        except Exception:
            pass
    if text is None:
        text = out.decode("utf-8", errors="replace")
    (LOGS / f"U12_{tag}.txt").write_text(text, encoding="utf-8")
    print(tag, "exit", r.returncode)
