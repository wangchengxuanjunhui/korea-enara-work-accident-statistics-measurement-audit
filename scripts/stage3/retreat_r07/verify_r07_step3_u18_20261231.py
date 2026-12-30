# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U18 (v1.3 Gate C mechanical check, writing-gate and paper_quality_gate, 2026-12-31)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u18_20261231_result.json"
LOGS = R07 / "logs"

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
REC = S3 / "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md"
AG = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
VRES = R07 / "check_gateC_en_v1_3_JAS_result.json"
SUMMARY = R07 / "gateC_v1_3_JAS_summary.json"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "v1.2 manuscript unchanged 54,620 bytes sha 1daebc32",
    MS12.stat().st_size == 54620
    and sha(MS12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

chk("R-01", "Gate C record exists 8,655 bytes sha bf56704a",
    REC.stat().st_size == 8655
    and sha(REC) == "bf56704a6f8e867c15cdfbe183e9a06b946ac2638c39982fedb8afa4c6a0e53f")
rec = read(REC)
chk("R-02", "record carries four checks: gate_text 12 FAIL 0/WARN 0, writing-gate 12 no blocking, writing_check 11 pass, PQG 100/100",
    "12 件均 FAIL 0 与 WARN 0" in rec and "9 件 PASS 且无阻断项无警告项，3 件 PASS_WITH_WARN 且无阻断项" in rec
    and "11 件全部通过" in rec and "总分 100/100" in rec and "2026-12-31 04:52" in rec)
chk("R-03", "record carries structure counts and gate summary and next step",
    "319 行" in rec and "54,611" in rec and "54,934" in rec and "182 词" in rec
    and "5,562 词" in rec and "20 条作者年制文献" in rec and "3 条" in rec
    and "4 表" in rec and "3 图" in rec and "S1 至 S6" in rec
    and "33/34 = 97.1%" in rec and "下一步公开仓库同步" in rec)

vres = json.loads(read(VRES))
chk("V-01", "check_gateC_en_v1_3_JAS.py 118 checks 0 failed",
    vres["checks_total"] == 118 and vres["checks_failed"] == 0 and vres["status"] == "PASS",
    (vres["checks_total"], vres["checks_failed"]))
sm = json.loads(read(SUMMARY))
chk("V-02", "summary has 12 files and PQG rc 0",
    len(sm["files"]) == 12 and sm["paper_quality_gate"]["rc"] == 0)
chk("V-03", "summary gate_text all FAIL 0 / WARN 0 and writing-gate all no blocking",
    all("FAIL 0 / WARN 0" in f["gate_text_verdict"] for f in sm["files"])
    and all(("PASS" in f["writing_gate_verdict"]) for f in sm["files"]))
chk("V-04", "summary writing_check passes for all 11 markdown files",
    sum(1 for f in sm["files"] if f["file"].endswith(".md") and f["writing_check_ok"]) == 11)

ag = read(AG)
ai = read(AI)
chk("A-01", "论证链自检 U18 note appended with Gate C facts and hashes",
    "第③步 U18" in ag and "新版手册已读（2026-12-30）" in ag
    and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（8655 字节、SHA-256 bf56704a…）" in ag
    and "gate_text 12 件均 FAIL 0 与 WARN 0" in ag and "paper_quality_gate PASS 100/100" in ag
    and "6640bd32" in ag)
chk("A-02", "AI使用记录 U18 note appended",
    "2026-12-31 U18" in ai and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md" in ai
    and "12 件全部 gate_text FAIL 0 与 WARN 0" in ai and "paper_quality_gate PASS 100/100" in ai
    and "6640bd32" in ai)
chk("A-03", "updated records frozen hashes match EXPECT in check script",
    sha(AG) == "c31166ac53a30da27144cd6cd2800c8aabfec893504ae540e56e5e5de48ed2e5"
    and sha(AI) == "ffe1beb79b51291c6cb04133b81fef0b8de397041ae074e9ae827b2384137864")

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
m = re.search(r"- 2026-12-31 \d\d:\d\d ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进", PROG)
chk("E-01", "lane progress has U18 entry starting with 新版手册已读（2026-12-30） and U18 hashes",
    m is not None and "第③步 U18" in PROG and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（8,655 字节、SHA-256 bf56704a…）" in PROG
    and "c31166ac" in PROG and "ffe1beb7" in PROG)
chk("E-02", "task pool has U18 sub-bullet under R-07 with hashes",
    "已完成第③步 U18" in POOL and "run_gateC_v1_3_JAS.py" in POOL
    and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（8,655 字节、SHA-256 bf56704a…）" in POOL
    and "c31166ac" in POOL and "ffe1beb7" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if "第③步 U18" in l)
chk("E-03", "U18 sub-bullet follows U17 sub-bullet and R-07 stays open",
    "U17" in lines[idx - 1] and any(l.startswith("- [ ] R-07") for l in lines))
chk("E-04", "R-01 stays first open item and references T-0163 block",
    "- [ ] R-01" in POOL and POOL.index("- [ ] R-01") < POOL.index("- [ ] R-07") and "T-0163" in POOL)

chk("G-01", "U18 gate logs exist for record, argument chain, AI record and Gate C set",
    all((LOGS / f"U18_{tool}_{tag}.txt").exists()
        for tag in ["GateC_record_v1_3", "argument_chain", "AI_record"]
        for tool in ["writing_check", "gate_text", "writing_gate"])
    and all((LOGS / f"gate_text_gateC_v1.3_{k}.txt").exists() for k in
            ["manuscript", "supplementary", "strobe", "gateA_docx", "numbers", "gateA_record",
             "gateB_record", "innovation", "journal_rec", "retreat_record", "argument_chain", "ai_record"]))
chk("G-02", "gate_text FAIL 0 / WARN 0 on record and updated records",
    all("FAIL 0 / WARN 0" in read(LOGS / f"U18_gate_text_{tag}.txt")
        for tag in ["GateC_record_v1_3", "argument_chain", "AI_record"]))
chk("G-03", "writing_check pass on record and updated records",
    all("结论: 通过" in read(LOGS / f"U18_writing_check_{tag}.txt")
        for tag in ["GateC_record_v1_3", "argument_chain", "AI_record"]))
chk("G-04", "writing-gate no blocking on record and updated records",
    all("## 阻断项" not in read(LOGS / f"U18_writing_gate_{tag}.txt")
        for tag in ["GateC_record_v1_3", "argument_chain", "AI_record"]))
chk("G-05", "paper_quality_gate PASS 100/100 dated 2026-12-31 04:52",
    "总分：100/100" in read(LOGS / "paper_quality_gate_v1.3.txt")
    and "结论：PASS" in read(LOGS / "paper_quality_gate_v1.3.txt")
    and "时间：2026-12-31 04:52" in read(S3 / "Quality_gate_report.md"))

chk("U-01", "v1.1, v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_1_JAS.md").stat().st_size == 54407
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a56d5")
    and (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))
chk("U-02", "v1.3 deliverables STROBE, supplementary, Gate A proof and record unchanged",
    (S3 / "STROBE_checklist_en_v1_3_JAS.md").stat().st_size == 15530
    and sha(S3 / "STROBE_checklist_en_v1_3_JAS.md").startswith("89669989aab31d55")
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").stat().st_size == 27989
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").startswith("ffc33f37ea135e9c")
    and (S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx").stat().st_size == 1693289
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx").startswith("f297849301aabbe7")
    and (S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf").stat().st_size == 819278
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf").startswith("b86687fad837eed9")
    and (S3 / "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md").stat().st_size == 8056
    and sha(S3 / "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md").startswith("1af36e13"))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U18 v1.3 Gate C mechanical check, writing-gate and paper_quality_gate independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "gate_c_record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "argument_chain": {"file": AG.name, "bytes": AG.stat().st_size, "sha256": sha(AG)},
        "ai_record": {"file": AI.name, "bytes": AI.stat().st_size, "sha256": sha(AI)},
        "check_gateC_result": {"file": VRES.name, "bytes": VRES.stat().st_size, "sha256": sha(VRES)},
        "summary": {"file": SUMMARY.name, "bytes": SUMMARY.stat().st_size, "sha256": sha(SUMMARY)},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
