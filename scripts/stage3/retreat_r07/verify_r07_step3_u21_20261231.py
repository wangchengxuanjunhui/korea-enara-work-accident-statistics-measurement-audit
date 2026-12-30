# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U21 (JAS v1.3 submission package, 2026-12-31)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
PKG = S3 / "投稿包_JAS_v1.3"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u21_20261231_result.json"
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
REC = S3 / "投稿包_JAS_v1.3组装与核验记录_2026-12-31.md"
AG = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
META = R07 / "build_submission_package_JAS_v1_3_meta.json"
VRES = R07 / "verify_submission_package_JAS_v1_3_result.json"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "earlier manuscripts and v0.6 unchanged",
    sha(S3 / "Manuscript_en_v1_2_JAS.md").startswith("1daebc32")
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6")
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb")
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1"))

# --- package files & manifest ---
man = json.loads(read(PKG / "UPLOAD_MANIFEST.json"))
items = man["upload_items"]
chk("P-01", "package exists with 12 files and manifest 8 upload items",
    len([p for p in PKG.rglob('*') if p.is_file()]) == 12 and len(items) == 8,
    len([p for p in PKG.rglob('*') if p.is_file()]))
chk("P-02", "manifest 4,290 bytes sha de5a00d4",
    (PKG / "UPLOAD_MANIFEST.json").stat().st_size == 4290
    and sha(PKG / "UPLOAD_MANIFEST.json") == "de5a00d48099d83dddfd5dff09ce6a790f1dac87da6bf7666ba8ee159183fc3d")
chk("P-03", "all upload items bytes and sha match manifest",
    all(it["sha256"] == sha(PKG / it["file"]) and it["bytes"] == (PKG / it["file"]).stat().st_size for it in items))
chk("P-04", "upload total 5,396,950 bytes and package total 7,300,716 bytes",
    sum(it["bytes"] for it in items) == 5396950
    and sum(p.stat().st_size for p in PKG.rglob("*") if p.is_file()) == 7300716)
chk("P-05", "documented docx hashes match",
    sha(PKG / "Manuscript_en_v1_3_JAS.docx") == "d2a7ac3156845ca71d38ee9b363cdb1bb24a97ea9f66e61b2b5229502b720880"
    and (PKG / "Manuscript_en_v1_3_JAS.docx").stat().st_size == 1693288
    and sha(PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx") == "4eb24c7e6fc25850fc38f8830b7e84eef393ed106c9f9f3d48579baa0d356711"
    and (PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx").stat().st_size == 61635
    and sha(PKG / "STROBE_checklist_en_v1_3_JAS.docx") == "9c773bbc00357aab1c744545d6ef8bba86906138c539fb5a447ab0c8eccdd93c"
    and (PKG / "STROBE_checklist_en_v1_3_JAS.docx").stat().st_size == 43881)
chk("P-06", "title page and cover letter copies byte-identical",
    sha(PKG / "Title_Page_JAS_v1.3_2026-12-31.docx") == "605ba74872aaf7bbed2ef53362996b8cff3f6865bc941e62823df3d1872fcc48"
    and sha(PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx") == "3db722381698cf1c306d09d1e74284351fd265be1382d6362d5f03b09afc4b51")
chk("P-07", "three TIFF figures match source hashes",
    sha(PKG / "Figures/Figure1.tif") == "06c5b3ad57816e203f67efbab0f0967ba76f7377ea5901bed169d8a8dd8f2c1a"
    and sha(PKG / "Figures/Figure2.tif") == "cf4a7e56b8d26500bd292dce1a46609d0a573b85908cd3de45669c6e90f49d62"
    and sha(PKG / "Figures/Figure3.tif") == "a38449ae347bb0d7e0cc717eba173f929e67c35f389c5dcaa1c21c85f4cc2ca2")
chk("P-08", "manifest metadata single-anonymized date 2026-12-31 issn/eissn",
    man["date"] == "2026-12-31" and man["issn"] == "0266-4763" and man["eissn"] == "1360-0532"
    and "single-anonymized" in man["review_model"])

# --- package verify result & meta ---
vres = json.loads(read(VRES))
meta = json.loads(read(META))
chk("V-01", "package verify 183 checks 0 failed PASS",
    vres["checks_total"] == 183 and vres["checks_failed"] == 0 and not vres["failed"])
chk("V-02", "package verify result 18,953 bytes sha 4373b7e5",
    VRES.stat().st_size == 18953 and sha(VRES).startswith("4373b7e5"))
chk("V-03", "meta 7,921 bytes sha 6d145fb4 and pages 31/9/3 tables 4/18/1",
    META.stat().st_size == 7921 and sha(META).startswith("6d145fb4")
    and meta["docs"]["manuscript"]["pages"] == 31
    and meta["docs"]["supplementary_tables"]["pages"] == 9
    and meta["docs"]["strobe_checklist"]["pages"] == 3
    and meta["docs"]["manuscript"]["counts"]["tables"] == 4
    and meta["docs"]["supplementary_tables"]["table_blocks"] == 18
    and meta["docs"]["strobe_checklist"]["table_blocks"] == 1)

# --- record ---
chk("R-01", "U21 record exists 10,315 bytes sha f4387396",
    REC.stat().st_size == 10315
    and sha(REC) == "f438739621d42ababa9276ac465d976e3ea04d6111b21f6d7d6b490542563daa",
    (REC.stat().st_size, sha(REC)[:12]))
rec = read(REC)
chk("R-02", "record carries manifest/doc hashes, 183 checks, visual PASS and next step",
    "de5a00d4" in rec and "d2a7ac31" in rec and "4eb24c7e" in rec and "9c773bbc" in rec
    and "183 项检查 0 失败" in rec and "31 页" in rec and "9 页" in rec and "3 页" in rec
    and "1,263" in rec and "33/34 = 97.1%" in rec
    and "结论 PASS" in rec and "FAIL 0 与 WARN 0" in rec
    and "PASS 100/100" in rec and "投稿包_JAS_v1.3" in rec and "R-07 保持未完成" in rec
    and "投稿系统填报信息表" in rec and "20 页门槛" in rec)

# --- maintained records ---
chk("A-01", "论证链自检 carries U21 note, kept U20/U19 and exact hash",
    "第③步 U21" in read(AG) and "新版手册已读（2026-12-30）" in read(AG)
    and "第③步 U20" in read(AG) and "第③步 U19" in read(AG)
    and "投稿包_JAS_v1.3组装与核验记录_2026-12-31.md" in read(AG)
    and sha(AG) == "ea43fa45789308ac8c67426d9f16eca5c555e79d7d726fa63a5eccf160cf01b4"
    and AG.stat().st_size == 94098)
chk("A-02", "AI使用记录 carries U21 note, kept U20, and exact hash",
    "2026-12-31 U21 投稿包组装与核验" in read(AI) and "U20" in read(AI)
    and "build_submission_package_JAS_v1_3.py" in read(AI)
    and sha(AI) == "55d9de2a4b57be9a629399de8ce888a2251e03508a90d809ddaf2251d248d6e1"
    and AI.stat().st_size == 43016)

# --- lane files ---
PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
prog_lines = PROG.splitlines()
u21_prog = [l for l in prog_lines if l.startswith("- ") and "退稿处理车道 R-07 推进" in l and "第③步 U21" in l]
chk("E-01", "lane progress has U21 entry starting with manual re-read marker and record hashes",
    len(u21_prog) == 1
    and u21_prog[0].startswith("- 2026-12-31 ")
    and "新版手册已读（2026-12-30）" in u21_prog[0]
    and "第③步 U21" in u21_prog[0]
    and "投稿包_JAS_v1.3" in u21_prog[0]
    and "de5a00d4" in u21_prog[0] and "d2a7ac31" in u21_prog[0]
    and "4eb24c7e" in u21_prog[0] and "9c773bbc" in u21_prog[0]
    and "183 项断言 0 失败" in u21_prog[0] and "版式 PASS" in u21_prog[0]
    and "R-07 保持未完成" in u21_prog[0])
chk("E-02", "task pool has U21 sub-bullet under R-07 with hashes",
    "第③步 U21 JAS v1.3 投稿包组装与独立核验" in POOL
    and "投稿包_JAS_v1.3" in POOL and "de5a00d4" in POOL and "d2a7ac31" in POOL
    and "183 项断言 0 失败" in POOL and "R-07 保持未完成" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if "第③步 U21 JAS v1.3 投稿包组装与独立核验" in l)
chk("E-03", "U21 sub-bullet follows U20 sub-bullet and R-07 stays open",
    "第③步 U20" in lines[idx - 1]
    and any(l.startswith("- [ ] R-07") for l in lines))
chk("E-04", "R-01 stays first open item and references T-0163 block",
    "- [ ] R-01" in POOL and POOL.index("- [ ] R-01") < POOL.index("- [ ] R-07")
    and "T-0163" in POOL)

# --- gates ---
chk("G-01", "U21 gate logs exist for record, maintained records and three package DOCX",
    all((LOGS / f"U21_extra_{tool}_{t}.txt").exists()
        for t in ["u21_record", "argument_chain", "AI_record"]
        for tool in ["writing_check", "gate_text", "writing_gate"])
    and all((LOGS / f"U21_docx_gate_text_{t}.txt").exists() for t in ["ms_docx", "supp_docx", "strobe_docx"])
    and (LOGS / "U21_extra_check_correspondence_email.txt").exists()
    and (LOGS / "U21_extra_paper_quality_gate.txt").exists()
    and (LOGS / "U21_gate_runs.json").exists())
chk("G-02", "gate_text FAIL 0 WARN 0 on record, argument chain and three package DOCX",
    "FAIL 0 / WARN 0" in read(LOGS / "U21_extra_gate_text_u21_record.txt")
    and "FAIL 0 / WARN 0" in read(LOGS / "U21_extra_gate_text_argument_chain.txt")
    and all("FAIL 0 / WARN 0" in read(LOGS / f"U21_docx_gate_text_{t}.txt")
            for t in ["ms_docx", "supp_docx", "strobe_docx"])
    and "FAIL 0 / WARN 1" in read(LOGS / "U21_extra_gate_text_AI_record.txt"))
chk("G-03", "writing_check pass on record and two maintained records",
    all("结论: 通过" in read(LOGS / f"U21_extra_writing_check_{t}.txt")
        for t in ["u21_record", "argument_chain", "AI_record"]))
chk("G-04", "writing-gate verdicts and no blocking items",
    "**PASS**" in read(LOGS / "U21_extra_writing_gate_u21_record.txt")
    and "**PASS_WITH_WARN**" in read(LOGS / "U21_extra_writing_gate_argument_chain.txt")
    and "**PASS**" in read(LOGS / "U21_extra_writing_gate_AI_record.txt")
    and all("## 阻断项" not in read(LOGS / f"U21_extra_writing_gate_{t}.txt")
            for t in ["u21_record", "argument_chain", "AI_record"]))
chk("G-05", "paper_quality_gate PASS 100/100 and correspondence email PASS",
    "总分：100/100" in read(LOGS / "U21_extra_paper_quality_gate.txt")
    and "结论：PASS" in read(LOGS / "U21_extra_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U21_extra_check_correspondence_email.txt")
    and "FAIL" not in read(LOGS / "U21_extra_check_correspondence_email.txt"))

# --- frozen v1.3 deliverables unchanged ---
chk("U-01", "v1.3 STROBE, supplementary and Gate A proof unchanged",
    sha(S3 / "STROBE_checklist_en_v1_3_JAS.md") == "89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc"
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md") == "ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b"
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx") == "f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037"
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf") == "b86687fad837eed9ac3f44714865413491ce990e678e6357679b630bc7689701")

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U21 JAS v1.3 submission package verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "argument_chain": {"file": AG.name, "bytes": AG.stat().st_size, "sha256": sha(AG)},
        "ai_record": {"file": AI.name, "bytes": AI.stat().st_size, "sha256": sha(AI)},
        "manifest": {"file": "UPLOAD_MANIFEST.json", "bytes": (PKG / "UPLOAD_MANIFEST.json").stat().st_size,
                     "sha256": sha(PKG / "UPLOAD_MANIFEST.json")},
        "lane_progress": {"file": "退稿处理车道进度.md", "bytes": (PIPE / "退稿处理车道进度.md").stat().st_size,
                          "sha256": sha(PIPE / "退稿处理车道进度.md")},
        "task_pool": {"file": "退稿处理任务池.md", "bytes": (PIPE / "退稿处理任务池.md").stat().st_size,
                      "sha256": sha(PIPE / "退稿处理任务池.md")},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
