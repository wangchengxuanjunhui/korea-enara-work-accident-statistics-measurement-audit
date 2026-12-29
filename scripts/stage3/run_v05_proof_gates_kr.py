# -*- coding: utf-8 -*-
"""Run Gate C (gate_text) on the three v0.5 OEM proof DOCX files and the
writing-gate on the manuscript proof DOCX; write logs + summary JSON."""
import collections
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
SRC = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3"
GATE_TEXT = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
WRITING_GATE = Path(r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py")

PROOF = [
    ("manuscript", "Manuscript_v0.5_OEM_门A校样.docx"),
    ("strobe", "STROBE_v5_OEM_门A校样.docx"),
    ("table_s1", "Table_S1_OEM_门A校样.docx"),
]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    out = {
        "task": "round-027 Korea candidate 2 stage 3 v0.5 OEM proof set: Gate C + proof writing-gate",
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "gateC": [],
        "writing_gate": None,
        "all_pass": True,
    }
    for i, (key, name) in enumerate(PROOF, 1):
        p = STAGE3 / name
        cp = subprocess.run([sys.executable, str(GATE_TEXT), str(p)],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
        txt = cp.stdout + cp.stderr
        log = SRC / f"gateC_oem_v05_proof_{i}_20261229.log"
        log.write_text(txt, encoding="utf-8-sig")
        m = re.search(r"FAIL\s*(\d+)\s*/\s*WARN\s*(\d+)", txt)
        fail, warn = (int(m.group(1)), int(m.group(2))) if m else (None, None)
        ok = cp.returncode == 0 and fail == 0
        out["gateC"].append({
            "key": key, "docx": name, "bytes": p.stat().st_size, "sha256": sha256(p),
            "returncode": cp.returncode, "fail": fail, "warn": warn, "ok": ok,
            "log": log.name, "log_sha256": sha256(log),
            "tail": "\n".join(txt.strip().splitlines()[-3:]),
        })
        out["all_pass"] = out["all_pass"] and ok
        print("gateC", key, fail, warn, ok)

    ms = STAGE3 / PROOF[0][1]
    cp = subprocess.run([sys.executable, str(WRITING_GATE), "--json", str(ms)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    log = SRC / "oem_v05_writing_gate_proof_Manuscript_20261229.log"
    log.write_text(cp.stdout + cp.stderr, encoding="utf-8")
    info = {}
    try:
        arr = json.loads(cp.stdout)
        info = arr[0] if isinstance(arr, list) and arr else (arr if isinstance(arr, dict) else {})
    except Exception as e:  # noqa: BLE001
        info = {"parse_error": repr(e)[:200]}
    ai = info.get("ai", {}) if isinstance(info.get("ai"), dict) else {}
    findings = info.get("findings", [])
    counts = collections.Counter(f.get("rule") for f in findings)
    ai_score = ai.get("ai_score")
    out["writing_gate"] = {
        "docx": PROOF[0][1], "returncode": cp.returncode,
        "verdict": info.get("level"), "reason": info.get("reason"),
        "ai_score": ai_score, "ai_risk": ai.get("risk"),
        "ai_under_40": (ai_score is not None and ai_score < 40),
        "finding_counts": dict(counts),
        "passed": cp.returncode == 0 and info.get("level") in ("PASS", "PASS_WITH_WARN"),
        "log": log.name, "log_sha256": sha256(log),
    }
    out["all_pass"] = out["all_pass"] and out["writing_gate"]["passed"]
    outp = SRC / "stage3_v05_proof_gates_kr.json"
    body = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    outp.write_text(body, encoding="utf-8")
    (STAGE3 / outp.name).write_text(body, encoding="utf-8")
    print("writing_gate", out["writing_gate"]["verdict"], out["writing_gate"]["ai_score"],
          out["writing_gate"]["finding_counts"])
    print("all_pass", out["all_pass"], "sha", sha256(outp))


if __name__ == "__main__":
    main()
