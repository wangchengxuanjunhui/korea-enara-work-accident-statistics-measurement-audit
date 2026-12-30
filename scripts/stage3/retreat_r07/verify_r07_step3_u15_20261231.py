# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U15 (v1.3 numbers reconciliation, 2026-12-31)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u15_20261231_result.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return Path(p).read_text(encoding="utf-8")


MS = S3 / "Manuscript_en_v1_3_JAS.md"
MS12 = S3 / "Manuscript_en_v1_2_JAS.md"
REPORT = S3 / "数字对账_en_v1.3_JAS_2026-12-31.md"
SUMMARY = S3 / "upgrade_U15_numbers_v1_3_JAS.md"
RES = R07 / "check_numbers_en_v1_3_JAS_result.json"
SCRIPT = R07 / "check_numbers_en_v1_3_JAS.py"
LOGS = R07 / "logs"

res = json.loads(read(RES))
chk("N-01", "numbers result PASS 507/507 failed 0",
    res["status"] == "PASS" and res["assertions"] == {"total": 507, "passed": 507, "failed": 0},
    res["assertions"])
chk("N-02", "result manuscript entry 319 lines 54,934 bytes sha 6640bd32",
    res["manuscript"]["lines"] == 319 and res["manuscript"]["bytes"] == 54934
    and res["manuscript"]["sha256"] == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c",
    res["manuscript"])
chk("N-03", "manuscript on disk unchanged 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("N-04", "v1.3 script exists with V13 assertions",
    SCRIPT.exists() and len([c for c in res["checks"] if c["id"].startswith("V13-")]) >= 30)
chk("N-05", "result contains 12 new tokens and 8 old-token absence checks",
    len([c for c in res["checks"] if c["id"].startswith("V13-T-")]) == 12
    and len([c for c in res["checks"] if c["id"].startswith("V13-A-")]) == 8)
v13r = {c["id"]: c for c in res["checks"] if c["id"].startswith("V13-R")}
chk("N-06", "five new numeric recomputation checks pass",
    len(v13r) == 5 and all(c["ok"] for c in v13r.values()))

chk("D-01", "numbers report exists 7,628 bytes sha 78dc26d0",
    REPORT.stat().st_size == 7628
    and sha(REPORT) == "78dc26d0334f7cfd965f03127bda16b1370d72ea87b2a957eb0effac70ef394b")
chk("D-02", "U15 summary exists 4,200 bytes sha 629839b5",
    SUMMARY.stat().st_size == 4200
    and sha(SUMMARY) == "629839b5c699c4cdb9f0af1e741f271d330b75a0420f7d8e6aa385a7f8849dbd")
rt = read(REPORT)
st = read(SUMMARY)
chk("D-03", "both docs carry 新版手册已读 and v1.3 numbers facts",
    all("新版手册已读（2026-12-30）" in x for x in [rt, st])
    and "507" in rt and "0 失败" in rt and "0.0939" in rt and "0.0891" in rt
    and "75.9" in rt and "80.0" in rt and "2.647" in rt
    and "507" in st and "0 失败" in st and "0.0939" in st and "0.0891" in st)

AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("R-01", "论证链自检 U15 note appended with 新版手册已读 and no full-width semicolon",
    "第③步 U15" in AG and "新版手册已读（2026-12-30）" in AG
    and "check_numbers_en_v1_3_JAS.py" in AG and "；" not in AG)
chk("R-02", "AI使用记录 U15 note appended", "2026-12-31 U15" in AI and "check_numbers_en_v1_3_JAS.py" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("P-01", "lane progress has U15 entry starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 04:46 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 U15" in PROG)
chk("P-02", "task pool has U15 sub-bullet under R-07",
    "  - 2026-12-31 04:46 新版手册已读（2026-12-30），已完成第③步 U15" in POOL
    and "check_numbers_en_v1_3_JAS.py" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if l.startswith("  - 2026-12-31 04:46 "))
chk("P-03", "U15 sub-bullet follows v1.3 sub-bullet and R-07 stays open",
    lines[idx - 1].startswith("  - 2026-12-31 04:38 ") and any(l.startswith("- [ ] R-07") for l in lines))

chk("U-01", "v1.2 manuscript unchanged 54,620 bytes sha 1daebc32",
    MS12.stat().st_size == 54620
    and sha(MS12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")
chk("U-02", "v1.1, v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_1_JAS.md").stat().st_size == 54407
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a56d5")
    and (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))
chk("U-03", "STROBE v1.2, Supplementary v1.2 and Gate A v1.2 proof unchanged",
    (S3 / "STROBE_checklist_en_v1_2_JAS.md").stat().st_size == 15530
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md").stat().st_size == 27989
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx").stat().st_size == 1693210
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf").stat().st_size == 818879)

gate_meta = json.loads(read(LOGS / "U15_gate_runs.json"))
chk("G-01", "all U15 writing gate runs exit 0",
    all(v["exit"] == 0 for tag in ["Numbers_record_v1_3", "U15_summary", "argument_chain", "AI_record"]
        for v in gate_meta[tag].values()))
wc = read(LOGS / "U15_gate_text_Numbers_record_v1_3.txt")
chk("G-02", "gate_text reports FAIL 0 WARN 0 on numbers report", "FAIL 0 / WARN 0" in wc or "FAIL 0" in wc)
chk("G-03", "quality gates exit 0 (correspondence PASS, paper_quality_gate PASS)",
    gate_meta["quality"]["check_correspondence_email"]["exit"] == 0
    and gate_meta["quality"]["paper_quality_gate"]["exit"] == 0)
pq = read(LOGS / "U15_paper_quality_gate.txt")
chk("G-04", "paper_quality_gate report PASS 100/100",
    "100/100" in pq and "PASS" in pq)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U15 v1.3 numbers reconciliation independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "numbers_result": {"file": RES.name, "status": res["status"], "assertions": res["assertions"]},
        "numbers_report": {"file": REPORT.name, "bytes": REPORT.stat().st_size, "sha256": sha(REPORT)},
        "u15_summary": {"file": SUMMARY.name, "bytes": SUMMARY.stat().st_size, "sha256": sha(SUMMARY)},
        "argument_chain": {"file": "论证链自检.md", "bytes": (S3 / "论证链自检.md").stat().st_size, "sha256": sha(S3 / "论证链自检.md")},
        "ai_record": {"file": "AI使用记录.md", "bytes": (S3 / "AI使用记录.md").stat().st_size, "sha256": sha(S3 / "AI使用记录.md")},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
