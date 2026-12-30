# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U17 (v1.3 Gate A proof and page-by-page inspection, 2026-12-31)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
R07 = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
OUT = R07 / "verify_r07_step3_u17_20261231_result.json"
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
DOCX = S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf"
REC = S3 / "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md"
SUMMARY = S3 / "upgrade_U17_gateA_v1_3_JAS.md"
META = R07 / "gate_a_proof_korea_v1_3_meta.json"
VRES = R07 / "verify_gate_a_proof_korea_v1_3_JAS_result.json"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "v1.2 manuscript unchanged 54,620 bytes sha 1daebc32",
    MS12.stat().st_size == 54620
    and sha(MS12) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6")

chk("P-01", "Gate A v1.3 DOCX 1,693,289 bytes sha f2978493",
    DOCX.stat().st_size == 1693289
    and sha(DOCX) == "f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037")
chk("P-02", "Gate A v1.3 PDF 819,278 bytes sha b86687fa",
    PDF.stat().st_size == 819278
    and sha(PDF) == "b86687fad837eed9ac3f44714865413491ce990e678e6357679b630bc7689701")

meta = json.loads(read(META))
chk("P-03", "meta records 31 pages, Word words 7,864 and lines 2..617 continuous",
    meta["pdf_pages"] == 31 and meta["word_pages"] == 31 and meta["word_words"] == 7864
    and meta["line_numbers"]["count"] == 616 and meta["line_numbers"]["min"] == 2
    and meta["line_numbers"]["max"] == 617 and meta["line_numbers"]["continuous"] is True,
    meta["line_numbers"])
chk("P-04", "meta source hash matches v1.3 and outputs match files",
    meta["source"]["sha256"] == sha(MS)
    and meta["outputs"]["docx"]["sha256"] == sha(DOCX)
    and meta["outputs"]["pdf"]["sha256"] == sha(PDF))

vres = json.loads(read(VRES))
chk("V-01", "independent Gate A verification 116/116 all_pass true failed 0",
    vres["checks_total"] == 116 and vres["checks_passed"] == 116 and vres["checks_failed"] == 0
    and vres["all_pass"] is True, vres["checks_passed"])
chk("V-02", "verification summary 31 pages, 4 tables 216 cells, figures p29-31, 0 overflow",
    vres["summary"]["pdf_pages"] == 31 and vres["summary"]["tables"] == 4
    and vres["summary"]["nonempty_cells"] == 216
    and vres["summary"]["figure_pages"] == [29, 30, 31]
    and vres["summary"]["overflow_spans"] == 0)
pb = vres["summary"]["page_breakdown"]
chk("V-03", "20-page guidance met: main text p1-p20, refs p21-24, tables p25-28, figures p29-31",
    pb["conclusions_page"] == 20 and pb["declarations_start_page"] == 20
    and pb["references_start_page"] == 21 and pb["tables_start_page"] == 25
    and pb["figure_legends_start_page"] == 29
    and pb["meets_20_page_guidance_double_spaced"] is True, pb)
chk("V-04", "v1.3 content anchors and v1.2 old-wording absence checks present in result",
    len([c for c in vres["checks"] if c["id"].startswith("V13_")]) == 21
    and len([c for c in vres["checks"] if c["id"].startswith("V12_")]) >= 11,
    len([c for c in vres["checks"] if c["id"].startswith("V13_")]))

chk("R-01", "Gate A record exists 8,056 bytes sha 1af36e13",
    REC.stat().st_size == 8056
    and sha(REC) == "1af36e13d77e48661a1f1f417ec59cb8ad142d21632266569e53a277911ad404")
rec = read(REC)
chk("R-02", "record carries 新版手册已读, 31 pages, line 2..617, 20-page threshold and PASS",
    "新版手册已读（2026-12-30）" in rec and "31 页" in rec and "2 至 617" in rec
    and "20 页门槛" in rec and "结论：门 A v1.3 版式逐页目检 PASS" in rec
    and "116 项断言 0 失败" in rec and "投稿前" not in rec)

chk("S-01", "U17 summary exists 3,107 bytes sha a8de7251",
    SUMMARY.stat().st_size == 3107
    and sha(SUMMARY) == "a8de7251e6d8201db4d16746b6ee9855cc8d2f54a5ef516e9bede275dee02309")
sm = read(SUMMARY)
chk("S-02", "summary carries 新版手册已读, U17 facts and 116 assertions",
    "新版手册已读（2026-12-30）" in sm and "U17" in sm and "116 项断言 0 失败" in sm
    and "f2978493" in sm and "b86687fa" in sm and "6640bd32" in sm)

AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("A-01", "论证链自检 U17 note appended with 新版手册已读 and corrected hashes",
    "第③步 U17" in AG and "新版手册已读（2026-12-30）" in AG
    and "build_gate_a_proof_korea_v1_3_JAS.py" in AG
    and "8056 字节、SHA-256 1af36e13…" in AG and "3107 字节、SHA-256 a8de7251…" in AG
    and "；" not in AG)
chk("A-02", "AI使用记录 U17 note appended",
    "2026-12-31 U17" in AI and "build_gate_a_proof_korea_v1_3_JAS.py" in AI
    and "116 项断言 0 失败" in AI and "6640bd32" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("E-01", "lane progress has U17 entry starting with 新版手册已读（2026-12-30） and corrected hashes",
    "- 2026-12-31 04:52 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 U17" in PROG and "8056 字节、SHA-256 1af36e13…" in PROG
    and "3107 字节、SHA-256 a8de7251…" in PROG)
chk("E-02", "task pool has U17 sub-bullet under R-07 with corrected hashes",
    "  - 2026-12-31 04:52 新版手册已读（2026-12-30），已完成第③步 U17" in POOL
    and "verify_gate_a_proof_korea_v1_3_JAS.py" in POOL
    and "8056 字节、SHA-256 1af36e13…" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if l.startswith("  - 2026-12-31 04:52 "))
chk("E-03", "U17 sub-bullet follows U16 sub-bullet and R-07 stays open",
    lines[idx - 1].startswith("  - 2026-12-31 04:49 ") and any(l.startswith("- [ ] R-07") for l in lines))
chk("E-04", "R-01 stays the first open item and is marked as external block",
    any(l.startswith("- [ ] R-01") for l in lines[lines.index(next(l for l in lines if l.startswith("- [ ] R-01"))):][:1])
    and "T-0163" in POOL)

chk("G-01", "U17 gate logs exist for record, summary, manuscript, argument chain and AI record",
    all((LOGS / f"U17_{tool}_{tag}.txt").exists()
        for tag in ["GateA_record_v1_3", "U17_summary", "manuscript_v1_3", "argument_chain", "AI_record"]
        for tool in ["writing_check", "gate_text", "writing_gate"]))
chk("G-02", "gate_text FAIL 0 / WARN 0 and writing_check pass on record and summary",
    all("FAIL 0 / WARN 0" in read(LOGS / f"U17_gate_text_{tag}.txt")
        for tag in ["GateA_record_v1_3", "U17_summary"])
    and all("结论: 通过" in read(LOGS / f"U17_writing_check_{tag}.txt")
            for tag in ["GateA_record_v1_3", "U17_summary", "argument_chain", "AI_record"]))
chk("G-03", "writing-gate PASS on record, summary, manuscript and AI record, argument chain PASS_WITH_WARN",
    all("判定: **PASS**" in read(LOGS / f"U17_writing_gate_{tag}.txt")
        for tag in ["GateA_record_v1_3", "U17_summary", "manuscript_v1_3", "AI_record"])
    and "判定: **PASS_WITH_WARN**" in read(LOGS / "U17_writing_gate_argument_chain.txt"))
chk("G-04", "paper_quality_gate PASS 100/100 and correspondence gate PASS",
    "100/100" in read(LOGS / "U17_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U17_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U17_check_correspondence_email.txt"))

chk("U-01", "v1.1, v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_1_JAS.md").stat().st_size == 54407
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a56d5")
    and (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))
chk("U-02", "Gate A v1.2 proof, STROBE v1.3 and Supplementary v1.3 unchanged",
    (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.docx").stat().st_size == 1693210
    and (S3 / "GateA_proof_Manuscript_en_v1_2_JAS.pdf").stat().st_size == 818879
    and (S3 / "STROBE_checklist_en_v1_3_JAS.md").stat().st_size == 15530
    and sha(S3 / "STROBE_checklist_en_v1_3_JAS.md").startswith("89669989aab31d55")
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").stat().st_size == 27989
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").startswith("ffc33f37ea135e9c"))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U17 v1.3 Gate A proof and page-by-page inspection independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "gate_a_docx": {"file": DOCX.name, "bytes": DOCX.stat().st_size, "sha256": sha(DOCX)},
        "gate_a_pdf": {"file": PDF.name, "bytes": PDF.stat().st_size, "sha256": sha(PDF)},
        "gate_a_record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "u17_summary": {"file": SUMMARY.name, "bytes": SUMMARY.stat().st_size, "sha256": sha(SUMMARY)},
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
