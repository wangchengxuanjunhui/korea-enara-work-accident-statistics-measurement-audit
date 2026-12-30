# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U19 (JAS v1.3 public repository sync and anonymous read-back, 2026-12-31)."""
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
OUT = R07 / "verify_r07_step3_u19_20261231_result.json"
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
REC = S3 / "公开仓库同步_JAS_v1.3_2026-12-31.md"
AG = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
QGR = S3 / "Quality_gate_report.md"
PLAN = R07 / "repo_sync_r07_plan.json"
SYNC = R07 / "sync_repo_r07_jas_v1_3_result.json"
VER = R07 / "verify_repo_r07_jas_v1_3_result.json"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "earlier manuscripts and v0.6 unchanged",
    sha(S3 / "Manuscript_en_v1_2_JAS.md").startswith("1daebc322612")
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a")
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0")
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187a"))

chk("R-01", "repo sync record exists 10,525 bytes sha 7ddfc0af",
    REC.stat().st_size == 10525
    and sha(REC) == "7ddfc0af4002fb30f98162b1c369d83aec5fff5e629d028dd7a0b34c598bf13d",
    (REC.stat().st_size, sha(REC)[:12]))
rec = read(REC)
chk("R-02", "record carries target repo, main and followup commits, file counts and archive verdict",
    "korea-enara-work-accident-statistics-measurement-audit" in rec
    and "2d4a1882" in rec and "49b42833" in rec and "13699f7a" in rec
    and "4,582,978" in rec and "455 件" in rec and "261 件" in rec
    and "23,252,349" in rec
    and "e0a4adb2781ba8586533c56b3b61f80931f347577ddbbb72bdf34ab49a4a9cbb" in rec
    and "VERDICT PASS，65 项检查 0 失败" in rec and "历史关键文件 10/10 未变" in rec)
chk("R-03", "record carries redaction, gates and next-step facts",
    "5 件含作者标识的本地工作记录以脱敏副本入库" in rec
    and "24 个含作者身份负向断言或身份字面量的脚本以隐私洁净副本入库" in rec
    and "writing_check 通过" in rec
    and "gate_text 论证链自检 FAIL 0 与 WARN 0，AI使用记录 FAIL 0 与 WARN 1" in rec
    and "writing-gate PASS" in rec and "paper_quality_gate 复核 PASS 100/100" in rec
    and "2026-12-31 05:11" in rec and "同步快照 SHA-256 88207f43" in rec
    and "下一步：阶段 6 投稿材料" in rec)

plan = json.loads(read(PLAN))
sync = json.loads(read(SYNC))
ver = json.loads(read(VER))
chk("P-01", "plan previous head, totals and composition",
    plan["previous_head"] == "2d4a18822dca1698052f7c938c3db143006b8c12"
    and plan["old_repo_files"] == 194 and plan["additions"] == 261
    and plan["final_total_files"] == 455
    and plan["updates"] == ["README.md", "docs/创新性评估.md", "gates/Quality_gate_report.md"]
    and len(plan["redacted_docs"]) == 5 and len(plan["privacy_clean_scripts"]) == 24,
    (plan["old_repo_files"], plan["additions"], plan["final_total_files"]))
chk("P-02", "sync result main commit, three followups and final head",
    sync["ok"] is True
    and sync["main_commit_sha"] == "49b42833713eca7e7c1afe7a68e9b1072c996006"
    and len(sync["followup_commits"]) == 3
    and sync["commit_sha"] == "13699f7ac6fcd680757dec42d37b68b97945ae11"
    and sync["uploaded_count"] == 265 and sync["added_count"] == 262
    and sync["updated_count"] == 3 and sync["files_total_after"] == 455
    and sync["remote_blob_count_after"] == 456,
    (sync["commit_sha"], sync["uploaded_count"]))
chk("P-03", "anonymous read-back PASS 65 checks and archive identity",
    ver["verdict"] == "PASS" and ver["n_checks"] == 65 and ver["n_failed"] == 0
    and ver["archive_files"] == 456 and ver["expected_files"] == 456
    and ver["manifest_file_count"] == 455
    and ver["archive_bytes"] == 23252349
    and ver["archive_sha256"] == "e0a4adb2781ba8586533c56b3b61f80931f347577ddbbb72bdf34ab49a4a9cbb"
    and ver["commit_sha"] == sync["commit_sha"]
    and not ver["mismatches"] and not ver["identity_hits"]
    and all(ver["readme_checks"].values())
    and ver["historical_key_files_checked"] == 10)
chk("P-04", "plan entries include verify script and updated quality report matching sync result",
    any(e["dst"] == "scripts/stage3/retreat_r07/verify_repo_r07_jas_v1_3.py" for e in plan["entries"])
    and any(e["dst"] == "gates/Quality_gate_report.md" for e in plan["entries"])
    and any(e["dst"] == "docs/论证链自检.md" and e["kind"] == "docs_redacted" for e in plan["entries"])
    and any(e["dst"] == "docs/AI使用记录.md" and e["kind"] == "docs_redacted" for e in plan["entries"]))

ag = read(AG)
ai = read(AI)
chk("A-01", "论证链自检 carries U19 note, kept U18 and exact hash",
    "第③步 U19 公开仓库同步" in ag and "新版手册已读（2026-12-30）" in ag
    and "第③步 U18" in ag and "公开仓库同步_JAS_v1.3_2026-12-31.md" in ag
    and "6640bd32" in ag
    and sha(AG) == "0399c8fa8670e63a78dc4787ba5b5d7999b450a994570b298612f53cbff5b4e5")
chk("A-02", "AI使用记录 carries U19 note and exact hash",
    "2026-12-31 U19 公开仓库同步" in ai and "U18" in ai
    and "repo_redact_r07.py" in ai
    and sha(AI) == "1a3e72aa860fd55ee4377acb7127505d5f30add4f3d47b241948cb616f0f1f1d")
chk("A-03", "quality gate report is a live PASS report and repo snapshot hash 88207f43 is recorded",
    QGR.stat().st_size == 308 and "总分：100/100" in read(QGR)
    and "结论：PASS" in read(QGR) and "88207f43" in rec)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
m = re.search(r"- 2026-12-31 \d\d:\d\d ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进", PROG)
chk("E-01", "lane progress has U19 entry starting with manual re-read marker and record hash",
    m is not None and "第③步 U19" in PROG
    and "公开仓库同步_JAS_v1.3_2026-12-31.md（10,525 字节、SHA-256 7ddfc0af…）" in PROG
    and "13699f7a" in PROG and "e0a4adb2" in PROG
    and "65 项检查 0 失败" in PROG and "0399c8fa" in PROG and "1a3e72aa" in PROG)
chk("E-02", "task pool has U19 sub-bullet under R-07 with hashes",
    "第③步 U19 公开仓库同步" in POOL
    and "公开仓库同步_JAS_v1.3_2026-12-31.md（10,525 字节、SHA-256 7ddfc0af…）" in POOL
    and "13699f7a" in POOL and "e0a4adb2" in POOL
    and "0399c8fa" in POOL and "1a3e72aa" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if "第③步 U19 公开仓库同步" in l)
chk("E-03", "U19 sub-bullet follows U18 sub-bullet and R-07 stays open",
    "U18" in lines[idx - 1] and any(l.startswith("- [ ] R-07") for l in lines))
chk("E-04", "R-01 stays first open item and references T-0163 block",
    "- [ ] R-01" in POOL and POOL.index("- [ ] R-01") < POOL.index("- [ ] R-07")
    and "T-0163" in POOL)

TAGS = ["repo_README", "repo_sync_record", "argument_chain", "AI_record"]
chk("G-01", "U19 gate logs exist for four documents and two quality scripts",
    all((LOGS / f"U19_{tool}_{tag}.txt").exists()
        for tag in TAGS for tool in ["writing_check", "gate_text", "writing_gate"])
    and (LOGS / "U19_check_correspondence_email.txt").exists()
    and (LOGS / "U19_paper_quality_gate.txt").exists())
chk("G-02", "gate_text FAIL 0 on four documents, three WARN 0 and AI record WARN 1 (T6 redaction wording)",
    all("FAIL 0 / WARN 0" in read(LOGS / f"U19_gate_text_{tag}.txt")
        for tag in ["repo_README", "repo_sync_record", "argument_chain"])
    and "FAIL 0 / WARN 1" in read(LOGS / "U19_gate_text_AI_record.txt"))
chk("G-03", "writing_check pass on four documents",
    all("结论: 通过" in read(LOGS / f"U19_writing_check_{tag}.txt") for tag in TAGS))
chk("G-04", "writing-gate no blocking on four documents and verdicts recorded",
    all("## 阻断项" not in read(LOGS / f"U19_writing_gate_{tag}.txt") for tag in TAGS)
    and "**PASS**" in read(LOGS / "U19_writing_gate_repo_README.txt")
    and "**PASS**" in read(LOGS / "U19_writing_gate_repo_sync_record.txt")
    and "**PASS_WITH_WARN**" in read(LOGS / "U19_writing_gate_argument_chain.txt")
    and "**PASS**" in read(LOGS / "U19_writing_gate_AI_record.txt"))
chk("G-05", "paper_quality_gate PASS 100/100 and correspondence email PASS",
    "总分：100/100" in read(LOGS / "U19_paper_quality_gate.txt")
    and "结论：PASS" in read(LOGS / "U19_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U19_check_correspondence_email.txt")
    and "FAIL" not in read(LOGS / "U19_check_correspondence_email.txt"))

chk("U-01", "v1.3 deliverables STROBE, supplementary and Gate A proof unchanged",
    sha(S3 / "STROBE_checklist_en_v1_3_JAS.md").startswith("89669989aab3")
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").startswith("ffc33f37ea13")
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx").startswith("f297849301aa")
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf").startswith("b86687fad837"))
chk("U-02", "record writing_check, gate_text and writing-gate logs are PASS with AI rate 56.7",
    "结论: 通过" in read(LOGS / "U19_writing_check_repo_sync_record.txt")
    and "FAIL 0 / WARN 0" in read(LOGS / "U19_gate_text_repo_sync_record.txt")
    and "AI 率: 56.7" in read(LOGS / "U19_writing_gate_repo_sync_record.txt")
    and "防御性命中: 0" in read(LOGS / "U19_writing_gate_repo_sync_record.txt"))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U19 JAS v1.3 public repository sync and anonymous read-back verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "repo_sync_record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "argument_chain": {"file": AG.name, "bytes": AG.stat().st_size, "sha256": sha(AG)},
        "ai_record": {"file": AI.name, "bytes": AI.stat().st_size, "sha256": sha(AI)},
        "quality_gate_report": {"file": QGR.name, "bytes": QGR.stat().st_size, "sha256": sha(QGR)},
        "repo_sync_plan": {"file": PLAN.name, "bytes": PLAN.stat().st_size, "sha256": sha(PLAN)},
        "sync_result": {"file": SYNC.name, "bytes": SYNC.stat().st_size, "sha256": sha(SYNC)},
        "verify_result": {"file": VER.name, "bytes": VER.stat().st_size, "sha256": sha(VER)},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
