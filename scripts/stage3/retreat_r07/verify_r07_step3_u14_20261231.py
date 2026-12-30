# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U14 (v1.2 STROBE + supplementary + Gate A, 2026-12-31)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u14_20261231_result.json"

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return Path(p).read_text(encoding="utf-8")


MS = S3 / "Manuscript_en_v1_2_JAS.md"
STROBE = S3 / "STROBE_checklist_en_v1_2_JAS.md"
SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md"
DOCX = S3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf"
RECORD = S3 / "门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md"
SUMMARY = S3 / "upgrade_U14_strobe_supp_gateA_v1_2_JAS.md"
BUILD_RES = R07 / "build_u14_strobe_supp_v1_2_result.json"
VERIFY_RES = R07 / "verify_gate_a_proof_korea_v1_2_JAS_result.json"
META = R07 / "gate_a_proof_korea_v1_2_meta.json"
LOGS = R07 / "logs"

chk("M-01", "v1.2 manuscript unchanged 319 lines 54,620 bytes sha 1daebc32",
    MS.stat().st_size == 54620 and len(read(MS).splitlines()) == 319
    and sha(MS) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

bres = json.loads(read(BUILD_RES))
chk("B-01", "build result PASS 112/112 failed 0",
    bres["status"] == "PASS" and bres["assertions"] == {"total": 112, "passed": 112, "failed": 0},
    bres["assertions"])
chk("B-02", "build result manuscript entry 319 lines 54,620 bytes sha 1daebc32",
    bres["manuscript"]["lines"] == 319 and bres["manuscript"]["bytes"] == 54620
    and bres["manuscript"]["sha256"] == sha(MS), bres["manuscript"])

chk("S-01", "STROBE v1.2 exists 15,530 bytes sha c0f4d0c9",
    STROBE.stat().st_size == 15530 and sha(STROBE).startswith("c0f4d0c9d96ac37d"))
st = read(STROBE)
chk("S-02", "STROBE v1.2 has 34 rows 33 Reported 1 N/A and v1.2 pointer",
    st.count("| Reported |") == 33 and st.count("| Not applicable |") == 1
    and "Manuscript_en_v1_2_JAS.md" in st and "Manuscript_en_v1_1_JAS.md" not in st
    and "33/33 (100%)" in st and "33/34 (97.1%)" in st)
chk("S-03", "STROBE v1.2 corrects abstract to 182 words and 199 words gone",
    "182 words" in st and "199 words" not in st)
chk("S-04", "STROBE v1.2 carries v1.2 SHA-256 and no v1.1 SHA-256",
    "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6" in st
    and "aea4b9f6dc2a56d5" not in st)

chk("P-01", "Supplementary v1.2 exists 27,989 bytes sha 415ead9a",
    SUPP.stat().st_size == 27989 and sha(SUPP).startswith("415ead9ae746e955"))
su = read(SUPP)
chk("P-02", "Supplementary v1.2 header points to v1.2 and no v1.1 pointer remains",
    "`Manuscript_en_v1_2_JAS.md` (319 lines, 54,620 bytes, SHA-256 1daebc32" in su
    and "Manuscript_en_v1_1_JAS.md" not in su)
chk("P-03", "Supplementary v1.2 keeps all six tables and key values",
    all(x in su for x in ["## Supplementary Table S1.", "## Supplementary Table S2.",
                          "## Supplementary Table S3.", "## Supplementary Table S4.",
                          "## Supplementary Table S5.", "## Supplementary Table S6.",
                          "22,597,776", "22,754,436", "156,660", "1.0069325", "0.6885%"])
    and all(f"| {y} |" in su for y in range(1998, 2026)))

m = json.loads(read(META))
chk("G-01", "Gate A v1.2 DOCX/PDF exist with recorded hashes",
    (DOCX.stat().st_size, sha(DOCX)) == (m["outputs"]["docx"]["bytes"], m["outputs"]["docx"]["sha256"])
    and (PDF.stat().st_size, sha(PDF)) == (m["outputs"]["pdf"]["bytes"], m["outputs"]["pdf"]["sha256"])
    and DOCX.stat().st_size == 1693210 and PDF.stat().st_size == 818879)
vres = json.loads(read(VERIFY_RES))
chk("G-02", "Gate A verifier PASS 95/95 failed 0",
    vres["all_pass"] is True and vres["checks_total"] == 95 and vres["checks_failed"] == 0,
    (vres["checks_total"], vres["checks_failed"]))
pb = vres["summary"]["page_breakdown"]
chk("G-03", "Gate A v1.2 31 pages and page breakdown p1-20 body refs 21 tables 25 figures 29",
    vres["summary"]["pdf_pages"] == 31 and pb["conclusions_page"] == 20
    and pb["declarations_start_page"] == 20 and pb["references_start_page"] == 21
    and pb["tables_start_page"] == 25 and pb["figure_legends_start_page"] == 29
    and pb["meets_20_page_guidance_double_spaced"] is True, pb)
chk("G-04", "Gate A v1.2 line numbers 2..614, 4 tables 216 cells, 3 figure pages 29-31",
    vres["summary"]["line_numbers"] == {"count": 613, "min": 2, "max": 614}
    and vres["summary"]["tables"] == 4 and vres["summary"]["nonempty_cells"] == 216
    and vres["summary"]["figure_pages"] == [29, 30, 31] and vres["summary"]["overflow_spans"] == 0)

chk("D-01", "Gate A record exists 7,237 bytes sha bfdeeb6e",
    RECORD.stat().st_size == 7237 and sha(RECORD).startswith("bfdeeb6ead7f164e"))
chk("D-02", "U14 summary exists 4,564 bytes sha 87e4034b",
    SUMMARY.stat().st_size == 4564 and sha(SUMMARY).startswith("87e4034bf63e38f6"))
rc = read(RECORD)
sm = read(SUMMARY)
chk("D-03", "both docs carry 新版手册已读 and U14 facts",
    all("新版手册已读（2026-12-30）" in x for x in [rc, sm])
    and "95 项断言" in rc and "112 项断言" in sm and "31 页" in rc and "31 页" in sm)

AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("R-01", "论证链自检 U14 note appended with 新版手册已读 and no full-width semicolon",
    "第③步 U14" in AG and "新版手册已读（2026-12-30）" in AG
    and "build_u14_strobe_supp_v1_2_JAS.py" in AG and "；" not in AG)
chk("R-02", "AI使用记录 U14 note appended", "2026-12-31 U14" in AI and "verify_gate_a_proof_korea_v1_2_JAS.py" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("E-01", "lane progress has U14 entry starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 04:28 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 U14" in PROG)
chk("E-02", "task pool has U14 sub-bullet under R-07",
    "  - 2026-12-31 04:28 新版手册已读（2026-12-30），已完成第③步 U14" in POOL
    and "build_u14_strobe_supp_v1_2_JAS.py" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if l.startswith("  - 2026-12-31 04:28 "))
chk("E-03", "U14 sub-bullet follows U13 sub-bullet and R-07 stays open",
    lines[idx - 1].startswith("  - 2026-12-31 04:20 ") and any(l.startswith("- [ ] R-07") for l in lines))

chk("U-01", "v1.1 manuscript unchanged 54,407 bytes sha aea4b9f6",
    (S3 / "Manuscript_en_v1_1_JAS.md").stat().st_size == 54407
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a56d5"))
chk("U-02", "v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))
chk("U-03", "STROBE v1.1, Supplementary v1.1 and Gate A v1.1 unchanged",
    (S3 / "STROBE_checklist_en_v1_1_JAS.md").stat().st_size == 15530
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md").stat().st_size == 27989
    and (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx").stat().st_size == 1693064
    and (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf").stat().st_size == 818368)

meta = json.loads(read(LOGS / "U14_gate_runs.json"))
tags = ["GateA_record_v1_2", "U14_summary", "manuscript_v1_2", "STROBE_v1_2", "Supp_v1_2",
        "argument_chain", "AI_record"]
chk("Q-01", "all U14 writing gate runs exit 0",
    all(v["exit"] == 0 for tag in tags for v in meta[tag].values()),
    {tag: {k: v["exit"] for k, v in meta[tag].items()} for tag in tags})
wc = read(LOGS / "U14_gate_text_GateA_record_v1_2.txt") + read(LOGS / "U14_gate_text_U14_summary.txt")
chk("Q-02", "gate_text FAIL 0 on both new docs", wc.count("FAIL 0") >= 2)
chk("Q-03", "quality gates exit 0 (correspondence PASS, paper_quality_gate PASS)",
    meta["quality"]["check_correspondence_email"]["exit"] == 0
    and meta["quality"]["paper_quality_gate"]["exit"] == 0)
pq = read(LOGS / "U14_paper_quality_gate.txt")
chk("Q-04", "paper_quality_gate report PASS 100/100", "100/100" in pq and "PASS" in pq)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U14 v1.2 STROBE, supplementary tables and Gate A independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "strobe": {"file": STROBE.name, "bytes": STROBE.stat().st_size, "sha256": sha(STROBE)},
        "supplementary": {"file": SUPP.name, "bytes": SUPP.stat().st_size, "sha256": sha(SUPP)},
        "gate_a_docx": {"file": DOCX.name, "bytes": DOCX.stat().st_size, "sha256": sha(DOCX)},
        "gate_a_pdf": {"file": PDF.name, "bytes": PDF.stat().st_size, "sha256": sha(PDF)},
        "gate_a_record": {"file": RECORD.name, "bytes": RECORD.stat().st_size, "sha256": sha(RECORD)},
        "u14_summary": {"file": SUMMARY.name, "bytes": SUMMARY.stat().st_size, "sha256": sha(SUMMARY)},
        "build_result": {"file": BUILD_RES.name, "bytes": BUILD_RES.stat().st_size, "sha256": sha(BUILD_RES)},
        "verify_result": {"file": VERIFY_RES.name, "bytes": VERIFY_RES.stat().st_size, "sha256": sha(VERIFY_RES)},
        "argument_chain": {"bytes": (S3 / "论证链自检.md").stat().st_size, "sha256": sha(S3 / "论证链自检.md")},
        "ai_record": {"bytes": (S3 / "AI使用记录.md").stat().st_size, "sha256": sha(S3 / "AI使用记录.md")},
        "progress": {"bytes": (PIPE / "退稿处理车道进度.md").stat().st_size, "sha256": sha(PIPE / "退稿处理车道进度.md")},
        "task_pool": {"bytes": (PIPE / "退稿处理任务池.md").stat().st_size, "sha256": sha(PIPE / "退稿处理任务池.md")},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("status", out["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
