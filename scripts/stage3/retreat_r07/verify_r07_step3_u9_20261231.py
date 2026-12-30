# -*- coding: utf-8 -*-
"""Verify R-07 step 3 U9 outputs: reconciliation result, report, records, gates, progress, frozen inputs."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-B-韩国工作事故统计测量审计"
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = R07 / "logs"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p):
    return p.read_text(encoding="utf-8")


outputs = [
    ("check script", R07 / "check_numbers_en_v1_JAS.py", 74286, "a8da3274bce7111a15a840de82c08e0c0affba5d8d5f5a6583f368e02865a061"),
    ("result json", R07 / "check_numbers_en_v1_JAS_result.json", 70278, "e669d27b71341ad32d5683eec43396bd5da60c216e2ee54fecf29ba6de786679"),
    ("report writer", R07 / "write_r07_u9_report.py", 14741, "768ff16e7cc5765b0d84740138c9f13d3f11abfd433757f08498e768805faec5"),
    ("reconciliation report", S3 / "数字对账_en_v1_JAS_2026-12-31.md", 58209, "2bf52e53c859850f7fd678d1d8e93df1c48b3e81d2a57af83fa03c732f66e57e"),
    ("U9 summary", S3 / "upgrade_U9_numbers_v1_JAS.md", 7164, "90d41c1cfb3e1c61c8c3582740b46342cfda57a92e8f243e74ba660820ec08c1"),
    ("argument chain", S3 / "论证链自检.md", 57559, "444ea7b54637a5a2fb9affc829fa7fdc5c3e5bc9bec14d2cecf68eb4e4d90217"),
    ("AI record", S3 / "AI使用记录.md", 28697, "378e8620a74e0eceaee8147b10d21619c53a9f071d9e32d0941913641cbbc72a"),
]
for i, (nm, p, sz, h) in enumerate(outputs):
    chk(f"O-{i:02d}", f"{nm} {sz} bytes {h[:12]}...",
        p.exists() and p.stat().st_size == sz and sha(p) == h,
        (p.stat().st_size if p.exists() else None, sha(p)[:16] if p.exists() else None))

frozen = [
    ("Manuscript_en_v1_JAS.md", S3 / "Manuscript_en_v1_JAS.md", 65108, "87c6925be3c6f06219415c7354febf52d00d14ff13cfb870aeaa88874747b5b7"),
    ("Manuscript_draft_v0.6.md", S3 / "Manuscript_draft_v0.6.md", 36528, "97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696"),
    ("U1 json", S3 / "upgrade_U1_framework_JAS.json", 10811, "c472845a4ea954ac6f199da15a1a1a8720c9481aa6086b915e0fe023f12e091d"),
    ("U2 json", S3 / "upgrade_U2_external_benchmark_JAS.json", 27000, "aad029d8967320bd76832c3d786519ce1eacc7aeeb426fe19414ba2ba6efc850"),
    ("U3 json", S3 / "upgrade_U3_uncertainty_robustness_JAS.json", 24421, "f474dd922840b304d92c9feb916717ac4daa957fbd47858293658a9c44031968"),
    ("U4 json", S3 / "upgrade_U4_claim_calibration_JAS.json", 53826, "1a408bc3ed9433c0233cd7d93cd34bdd40378bf6168e9709921c3ab90c2c263f"),
    ("U5 json", S3 / "upgrade_U5_selfcitations_JAS.json", 32736, "8036385c6409c7355e59ab24443a053a2d589cc14e2ee246ba706d714d3232ac"),
    ("U6 json", S3 / "upgrade_U6_innovation_JAS.json", 11287, "7bc6f8f85ba659ad8872929b3bddd5f5cdf50c15014a78291fb2d0c3164204d1"),
    ("STROBE v1", S3 / "STROBE_checklist_en_v1_JAS.md", 15524, "447a64a219d4a9265ed2aba25a2493e1844e4a030f1934f615fb42591579c137"),
    ("Supp S1-S6", S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md", 28000, "6e6bc37d402ab042ceff4258f85618bd8e58dd940f2f64d7a5c97bd56af3027b"),
    ("stage2 results", S2 / "stage2_kr_results.json", 14426, "1516cc86d57a6868d9c28d80311830867d6ec78d8d6cba27d431ceff14d998b2"),
    ("ILOSTAT manifest", R07 / "ilostat" / "ilostat_r07_manifest.json", 2962, "48fc443e7453360c4b05956fd235cd849d55cd66e9a30011c7b59cf2e3f53d02"),
]
for i, (nm, p, sz, h) in enumerate(frozen):
    chk(f"F-{i:02d}", f"{nm} unchanged {sz} bytes {h[:12]}...",
        p.exists() and p.stat().st_size == sz and sha(p) == h,
        (p.stat().st_size if p.exists() else None, sha(p)[:16] if p.exists() else None))

j = json.loads(read(R07 / "check_numbers_en_v1_JAS_result.json"))
chk("R-01", "result assertions 474/458/16 and status FAIL",
    j["assertions"] == {"total": 474, "passed": 458, "failed": 16} and j["status"] == "FAIL", j["assertions"])
fails = [c["id"] for c in j["checks"] if not c["ok"]]
expected_fails = ["E-06"]  # replaced below
expected = ["U-HAC-CORRECT-RATE", "U-HAC-CORRECT-LT300_RATE", "U-HAC-CORRECT-FATAL_RATE_10K", "U-HAC-CORRECT-DEATHS",
            "U-HAC-CORRECT-DISEASE", "U-02", "U-03", "U-T4C-Overall injury rate", "U-T4C-Rate, <300 workers",
            "U-T4C-Accident fatality rate", "U-T4C-Deaths", "U-T4C-Disease cases", "U-06", "U-07", "U-08", "U-09"]
chk("R-02", "exactly 16 expected failures, all HAC-related",
    sorted(fails) == sorted(expected), sorted(fails))
hac = j["hac_diagnostic"]
chk("R-03", "HAC diagnostic: inflation 8.0777, correct excl-zero count 5, U4 stored 1",
    round(hac["se_inflation_factor"], 4) == 8.0777 and hac["correct_excl_zero_count"] == 5
    and hac["u4_stored_excl_zero_count"] == 1)
chk("R-04", "correct HAC intervals stored for five series",
    hac["correct_hac_lag3_pct"]["RATE"] == [-2.1203, -0.2964]
    and hac["correct_hac_lag3_pct"]["FATAL_RATE_10K"] == [-6.569, -5.1821]
    and hac["correct_hac_lag3_pct"]["DISEASE"] == [4.503, 9.5383], hac["correct_hac_lag3_pct"])
rep = read(S3 / "数字对账_en_v1_JAS_2026-12-31.md")
chk("D-01", "report states FAIL, 474 checks, root cause and correct intervals",
    all(x in rep for x in ["结论 **FAIL**", "474 项", "8.0777", "[-2.12, -0.30]", "[-6.57, -5.18]", "[4.50, 9.54]", "1.39 至 1.60", "U10"]))
chk("D-02", "report writing_check log 通过, gate_text FAIL 0 / WARN 0, writing-gate PASS_WITH_WARN AI 52.9",
    "结论: 通过" in read(LOGS / "U9_numbers_writing_check.log")
    and "FAIL 0 / WARN 0" in read(LOGS / "U9_numbers_gate_text.log")
    and "PASS_WITH_WARN" in read(LOGS / "U9_numbers_writing_gate.log") and "52.9" in read(LOGS / "U9_numbers_writing_gate.log"))
chk("D-03", "summary writing_check 通过, gate_text FAIL 0 / WARN 0, writing-gate PASS AI 47.0",
    "结论: 通过" in read(LOGS / "U9_summary_writing_check.log")
    and "FAIL 0 / WARN 0" in read(LOGS / "U9_summary_gate_text.log")
    and "PASS" in read(LOGS / "U9_summary_writing_gate.log") and "47.0" in read(LOGS / "U9_summary_writing_gate.log"))
chk("D-04", "argument chain gates: writing_check 通过, gate_text FAIL 0 / WARN 0, writing-gate PASS_WITH_WARN 50.6",
    "结论: 通过" in read(LOGS / "R07_u9_argument_chain_writing_check.log")
    and "FAIL 0 / WARN 0" in read(LOGS / "R07_u9_argument_chain_gate_text.log")
    and "PASS_WITH_WARN" in read(LOGS / "R07_u9_argument_chain_writing_gate.log") and "50.6" in read(LOGS / "R07_u9_argument_chain_writing_gate.log"))
chk("D-05", "AI record gates: writing_check 通过, gate_text FAIL 0 / WARN 0, writing-gate PASS 53.7",
    "结论: 通过" in read(LOGS / "R07_u9_ai_record_writing_check.log")
    and "FAIL 0 / WARN 0" in read(LOGS / "R07_u9_ai_record_gate_text.log")
    and "PASS" in read(LOGS / "R07_u9_ai_record_writing_gate.log") and "53.7" in read(LOGS / "R07_u9_ai_record_writing_gate.log"))
arg = read(S3 / "论证链自检.md")
ai = read(S3 / "AI使用记录.md")
chk("U-01", "argument chain records U9 row, blocking note and change entry",
    "| U9 数字对账（独立重算）" in arg and "U9 数字对账发现的阻断项（待 U10 修正）" in arg and "（第③步 U9）" in arg)
chk("U-02", "AI record has U9 row, gate sentence and responsibility line",
    "| U9 JAS v1 数字对账 |" in ai and "U9 更新后对 数字对账_en_v1_JAS_2026-12-31.md" in ai and "2026-12-31 U9：" in ai)
pool = read(ROOT / "退稿处理任务池.md")
prog = read(ROOT / "退稿处理车道进度.md")
chk("P-01", "task pool U9 bullet starts with timestamp and new-manual marker",
    "- 2026-12-31 03:29 新版手册已读（2026-12-30），已完成第③步 U9" in pool and "判定 FAIL，阻断 1 类" in pool and "下一步 U10" in pool)
chk("P-02", "progress line appended with marker and FAIL status",
    prog.rstrip().splitlines()[-1].startswith("- 2026-12-31 03:29 ｜ 新版手册已读（2026-12-30）｜")
    and "判定 FAIL" in prog.rstrip().splitlines()[-1] and "R-07 保持未完成" in prog.rstrip().splitlines()[-1])

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 U9 verification (numbers reconciliation and records)",
    "generated_at": "2026-12-31",
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
(R07 / "verify_r07_step3_u9_20261231_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
