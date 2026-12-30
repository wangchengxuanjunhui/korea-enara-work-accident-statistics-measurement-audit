# -*- coding: utf-8 -*-
"""Run Gate C mechanical check + writing-gate + writing_check on the R-07 v1.3 JAS deliverable set,
and paper_quality_gate on the stage 3 directory (Journal of Applied Statistics retreat lane)."""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = R07 / "logs"
LOGS.mkdir(exist_ok=True)

GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
PQG = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\paper_quality_gate.py"

FILES = [
    "Manuscript_en_v1_3_JAS.md",
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md",
    "STROBE_checklist_en_v1_3_JAS.md",
    "GateA_proof_Manuscript_en_v1_3_JAS.docx",
    "数字对账_en_v1.3_JAS_2026-12-31.md",
    "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md",
    "对抗自审_JAS_v1.2_20261231.md",
    "创新性评估.md",
    "目标刊推荐_改投_JAS_20261231.md",
    "退稿处理记录_R-07_20261231.md",
    "论证链自检.md",
    "AI使用记录.md",
]

SHORT = {
    "Manuscript_en_v1_3_JAS.md": "manuscript",
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md": "supplementary",
    "STROBE_checklist_en_v1_3_JAS.md": "strobe",
    "GateA_proof_Manuscript_en_v1_3_JAS.docx": "gateA_docx",
    "数字对账_en_v1.3_JAS_2026-12-31.md": "numbers",
    "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md": "gateA_record",
    "对抗自审_JAS_v1.2_20261231.md": "gateB_record",
    "创新性评估.md": "innovation",
    "目标刊推荐_改投_JAS_20261231.md": "journal_rec",
    "退稿处理记录_R-07_20261231.md": "retreat_record",
    "论证链自检.md": "argument_chain",
    "AI使用记录.md": "ai_record",
}


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.returncode, r.stdout, r.stderr


summary = {"files": [], "paper_quality_gate": {}}

for name in FILES:
    key = SHORT[name]
    p = D3 / name
    assert p.exists(), p
    rec = {"file": name, "key": key, "bytes": p.stat().st_size}

    rc, out, err = run([sys.executable, "-X", "utf8", GATE_TEXT, str(p)], D3)
    (LOGS / f"gate_text_gateC_v1.3_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    last = [l for l in out.splitlines() if l.startswith("结论")]
    rec["gate_text_rc"] = rc
    rec["gate_text_verdict"] = last[-1] if last else out.strip()[-200:]

    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_GATE, str(p)], D3)
    (LOGS / f"writing_gate_gateC_v1.3_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    verdict = [l for l in out.splitlines() if "判定:" in l]
    airate = [l for l in out.splitlines() if "AI 率:" in l]
    hits = [l for l in out.splitlines() if "防御性命中:" in l]
    rec["writing_gate_rc"] = rc
    rec["writing_gate_verdict"] = verdict[0] if verdict else out.strip()[-200:]
    rec["ai_rate"] = airate[0] if airate else ""
    rec["hits"] = hits[0] if hits else ""

    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_CHECK, str(p)], D3)
    (LOGS / f"writing_check_gateC_v1.3_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    rec["writing_check_rc"] = rc
    rec["writing_check_ok"] = "结论: 通过" in out
    rec["writing_check_tail"] = " | ".join(l.strip() for l in out.splitlines() if l.strip())[-200:]

    summary["files"].append(rec)
    print(f"{key:16s} gt_rc={rec['gate_text_rc']} wg_rc={rec['writing_gate_rc']} wc_ok={rec['writing_check_ok']} {rec['writing_gate_verdict'][:50]} {rec['ai_rate']} {rec['hits']}")

rc, out, err = run([sys.executable, "-X", "utf8", PQG, str(D3)], ROOT)
(LOGS / "paper_quality_gate_v1.3.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
summary["paper_quality_gate"] = {"rc": rc, "out": out}
print("paper_quality_gate rc", rc)
print(out)

(R07 / "gateC_v1_3_JAS_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print("summary written")
