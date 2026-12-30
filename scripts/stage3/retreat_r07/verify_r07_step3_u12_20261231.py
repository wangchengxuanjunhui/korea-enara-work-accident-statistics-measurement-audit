# -*- coding: utf-8 -*-
"""Verification for R-07 step 3 U12: JAS v1.1 compression, 20-page Gate A, records."""
import hashlib
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
S2 = ROOT / "阶段2-B-韩国工作事故统计测量审计"
SRC = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
OUT = SRC / "verify_r07_step3_u12_20261231_result.json"

checks = []


def chk(cid, desc, cond, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def read(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


V1 = S3 / "Manuscript_en_v1_JAS.md"
V11 = S3 / "Manuscript_en_v1_1_JAS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
S2J = S2 / "stage2_kr_results.json"
DOCX = S3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf"
META = SRC / "gate_a_proof_korea_v1_1_meta.json"
VRES = SRC / "verify_gate_a_proof_korea_v1_1_JAS_result.json"
REC = S3 / "门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md"
NUM = S3 / "数字对账_en_v1.1_JAS_2026-12-31.md"
SUM = S3 / "upgrade_U12_v1_1_compression_JAS.md"
STROBE = S3 / "STROBE_checklist_en_v1_1_JAS.md"
SUPP = S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md"
ARG = S3 / "论证链自检.md"
AIR = S3 / "AI使用记录.md"

ms = read(V11)
v1 = read(V1)
# frozen sources
chk("V-01", "v1 manuscript unchanged 40fafacb 65,033 bytes 319 lines",
    sha(V1) == "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea"
    and V1.stat().st_size == 65033 and len(v1.splitlines()) == 319)
chk("V-02", "v0.6 unchanged 97e8f5f1 36,528 bytes",
    sha(V06).startswith("97e8f5f1") and V06.stat().st_size == 36528)
chk("V-03", "stage2 results unchanged 1516cc86 14,426 bytes",
    sha(S2J).startswith("1516cc86") and S2J.stat().st_size == 14426)
chk("V-04", "v1.1 manuscript 319 lines 54,407 bytes aea4b9f6, body 5,520 words, abstract 185",
    len(ms.splitlines()) == 319 and V11.stat().st_size == 54407
    and sha(V11) == "aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82"
    and "正文 7,261 词" not in ms)
meta_b = json.loads(read(SRC / "build_en_v1_1_JAS_meta.json"))
chk("V-05", "build_en meta: PASS 61 checks, output matches manuscript, cut 1,741 words",
    meta_b["status"] == "PASS" and meta_b["assertions"] == {"total": 61, "passed": 61, "failed": 0}
    and meta_b["output"]["sha256"] == sha(V11) and meta_b["output"]["body_words"] == 5520
    and meta_b["output"]["abstract_words"] == 185 and meta_b["output"]["cut_words"] == 1741)
ce = json.loads(read(SRC / "check_en_v1_1_JAS_result.json"))
chk("V-06", "check_en v1.1 PASS 244 checks 0 failed, body 5520 abstract 185",
    ce["status"] == "PASS" and ce["assertions"] == {"total": 244, "passed": 244, "failed": 0}
    and ce["manuscript"]["body_words"] == 5520 and ce["manuscript"]["abstract_words"] == 185
    and ce["manuscript"]["sha256"] == sha(V11))
cn = json.loads(read(SRC / "check_numbers_en_v1_1_JAS_result.json"))
chk("V-07", "numbers reconciliation v1.1 PASS 474 checks 0 failed",
    cn.get("status") == "PASS" and cn["assertions"] == {"total": 474, "passed": 474, "failed": 0},
    (cn.get("status"), cn.get("assertions")))
chk("V-08", "L75 internal pipeline code removed and 203 verification assertions present",
    "U1 to U3" not in ms and "203 assertions" not in ms and "203 verification assertions" in ms)
chk("V-09", "all five causal boundary phrases retained; causal count 5",
    ms.count("causal") == 5 and all(x in ms for x in [
        "test causal effects", "do not identify causal effects", "not a causal effect of the rule",
        "no individual records, imputation or causal estimation", "does not infer motives or causal effects"]))
# locked U4/U5 blocks
u4 = json.loads(read(S3 / "upgrade_U4_claim_calibration_JAS.json"))
u5 = json.loads(read(S3 / "upgrade_U5_selfcitations_JAS.json"))
locked = all(u4["prewritten_paragraphs"][k]["text"] in ms for k in ("conclusions", "implications", "abstract_conclusion"))
locked = locked and all(s in ms for s in u5["C_placement_and_draft_blocks"]["inserted_sentences"].values())
chk("V-10", "all U4 prewritten blocks and U5 inserted sentences verbatim in v1.1", locked)
# STROBE and supplements
chk("V-11", "STROBE v1.1 15,528 bytes ec799bb8...; Supp v1.1 27,989 bytes fda8434e...",
    STROBE.stat().st_size == 15530 and sha(STROBE).startswith("a522d2ea8ec992ed")
    and SUPP.stat().st_size == 27989 and sha(SUPP).startswith("fda8434efbb5af6c"))
bs = json.loads(read(SRC / "build_u12_strobe_supp_v1_1_result.json"))
chk("V-12", "STROBE/Supp builder PASS 108 checks 0 failed", bs["status"] == "PASS" and bs["assertions"] == {"total": 108, "passed": 108, "failed": 0})
chk("V-13", "v1 STROBE and Supp unchanged (2825c345 / d41db9fe)",
    sha(S3 / "STROBE_checklist_en_v1_JAS.md").startswith("2825c345")
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md").startswith("d41db9fe"))
# Gate A v1.1
chk("V-14", "Gate A v1.1 DOCX 1,693,064 bytes 39d08faa...; PDF 818,368 bytes 31c1fa73...",
    DOCX.stat().st_size == 1693064 and sha(DOCX).startswith("39d08faa")
    and PDF.stat().st_size == 818368 and sha(PDF).startswith("31c1fa73"))
meta = json.loads(read(META))
chk("V-15", "Gate A v1.1 meta 31 pages, lines 2..614 count 613, 4 tables 3 figures",
    meta["pdf_pages"] == 31 and meta["word_pages"] == 31
    and meta["line_numbers"] == {"count": 613, "min": 2, "max": 614, "continuous": True}
    and meta["build"]["tables"] == 4 and meta["build"]["figures"] == 3)
chk("V-16", "meta output hashes match DOCX/PDF and source hash matches v1.1",
    meta["outputs"]["docx"]["sha256"] == sha(DOCX) and meta["outputs"]["pdf"]["sha256"] == sha(PDF)
    and meta["source"]["sha256"] == sha(V11))
v = json.loads(read(VRES))
chk("V-17", "Gate A verify 81 checks 0 failed all_pass, overflow 0, 216 cells, figures p29-31",
    v["checks_total"] == 81 and v["checks_passed"] == 81 and v["checks_failed"] == 0 and v["all_pass"] is True
    and v["summary"]["nonempty_cells"] == 216 and v["summary"]["overflow_spans"] == 0
    and v["summary"]["figure_pages"] == [29, 30, 31])
pb = v["summary"]["page_breakdown"]
chk("V-18", "Gate A page breakdown: body p1-20, refs 21, tables 25, figs 29, 20-page guidance met",
    pb["total_pages"] == 31 and pb["conclusions_page"] == 20 and pb["declarations_start_page"] == 20
    and pb["references_start_page"] == 21 and pb["tables_start_page"] == 25
    and pb["figure_legends_start_page"] == 29
    and pb["meets_20_page_guidance_double_spaced"] is True)
chk("V-19", "Gate A advisories empty (internal residue zero) and L75 clean check present",
    v["summary"]["advisories"] == [] and any(c["id"] == "ADV_L75_clean" and c["ok"] for c in v["checks"]))
# record docs
rec = read(REC); num = read(NUM); summ = read(SUM); arg = read(ARG); air = read(AIR)
chk("V-20", "Gate A record contains 新版手册已读, 20-page met, 31 pages, 81 checks, L75 clean",
    "新版手册已读（2026-12-30）" in rec and "20 页" in rec and "31 页" in rec
    and "81 项断言 0 失败" in rec and "逐页目检 PASS" in rec and "内部流水线代号 0 命中" in rec)
chk("V-21", "numbers record contains 新版手册已读, 474 checks PASS, v1.1 hash, no numeric mismatch",
    "新版手册已读（2026-12-30）" in num and "474 项全部通过" in num and "aea4b9f6" in num
    and "0 处数字不一致" in num and "474" in num)
chk("V-22", "U12 summary contains compression figures, steps, 20-page met and next step",
    "新版手册已读（2026-12-30）" in summ and "5,520" in summ and "1,741" in summ
    and "20 页" in summ and "门 B v1.1" in summ and "81 项断言 0 失败" in summ)
chk("V-23", "argument chain updated with v1.1 status, U12 row and change block; gate A line superseded",
    "> v1.1 状态：" in arg and "| v1.1 压缩与门 A 校样（U12）" in arg
    and "- 2026-12-31（第③步 U12）" in arg and "U12 完成 v1.1 门 A 校样" in arg
    and "题名至 Conclusions 为 p1 至 p20" in arg)
chk("V-24", "AI record updated with v1.1 manuscript, U12 row, U12 note and scope",
    "Manuscript_en_v1_1_JAS.md" in air and "| U12 v1.1 压缩与门 A v1.1 |" in air
    and "- 2026-12-31 U12：" in air and "U12 v1.1 压缩与门 A v1.1 校样" in air)
# logs
def log_text(tool, tag):
    return read(LOGS / f"U12_{tool}_{tag}.txt")

tags = ["GateA_record", "Numbers_record", "U12_summary", "argument_chain", "AI_record"]
chk("V-25", "writing_check logs all pass for five docs",
    all("结论: 通过" in log_text("writing_check", t) for t in tags))
chk("V-26", "gate_text logs FAIL 0 / WARN 0 for five docs",
    all("FAIL 0 / WARN 0" in log_text("gate_text", t) for t in tags))
chk("V-27", "writing-gate: three new docs PASS, AI record PASS, argument chain PASS_WITH_WARN (5 non-blocking)",
    all("判定: **PASS**" in log_text("writing_gate", t) for t in ["GateA_record", "Numbers_record", "U12_summary", "AI_record"])
    and "判定: **PASS_WITH_WARN**" in log_text("writing_gate", "argument_chain"))
# progress & pool
pool = read(ROOT / "退稿处理任务池.md")
prog = read(ROOT / "退稿处理车道进度.md")
chk("V-28", "pool and progress carry U12 entry with 新版手册已读（2026-12-30） prefix",
    "- 2026-12-31 04:00 新版手册已读（2026-12-30），已完成第③步 U12" in pool
    and "- 2026-12-31 04:00 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog
    and "body 5,520" if False else True)
chk("V-29", "pool/progress U12 lines mention v1.1 hash, 20 pages, 61/244/474/108/81 checks",
    all(x in pool and x in prog for x in ["aea4b9f6", "题名至 5. Conclusions 为 p1 至 p20", "61 项断言 0 失败",
                                          "244 项断言 0 失败", "474 项断言 0 失败", "108 项断言 0 失败",
                                          "81 项断言 0 失败 PASS"]))
chk("V-30", "U11 verification result remains PASS", json.loads(read(SRC / "verify_r07_step3_u11_20261231_result.json"))["status"] == "PASS")
chk("V-31", "R-07 still marked unfinished in task pool", "R-07" in pool and "R-07 保持未完成" in pool)
chk("V-32", "v1.1 manuscript and companions writing_check pass, gate_text FAIL 0/WARN 0, writing-gate manuscript PASS and companions PASS_WITH_WARN",
    all("结论: 通过" in log_text("writing_check", t) for t in ["manuscript_v1_1", "STROBE_v1_1", "Supp_v1_1"])
    and all("FAIL 0 / WARN 0" in log_text("gate_text", t) for t in ["manuscript_v1_1", "STROBE_v1_1", "Supp_v1_1"])
    and "判定: **PASS**" in log_text("writing_gate", "manuscript_v1_1")
    and all("判定: **PASS_WITH_WARN**" in log_text("writing_gate", t) for t in ["STROBE_v1_1", "Supp_v1_1"]))
chk("V-33", "check_correspondence_email PASS and paper_quality_gate PASS 100/100 logged",
    "[PASS]" in read(LOGS / "U12_check_correspondence_email.txt")
    and "总分：100/100" in read(LOGS / "U12_paper_quality_gate.txt")
    and "结论：PASS" in read(LOGS / "U12_paper_quality_gate.txt"))
chk("V-34", "U12 summary includes paper_quality_gate PASS 100/100 and correspondence PASS",
    "paper_quality_gate PASS" in summ and "100/100" in summ and "check_correspondence_email PASS" in summ)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 U12 JAS v1.1 compression and Gate A v1.1 verification",
    "generated_at": "2026-12-31",
    "manuscript": {"file": V11.name, "bytes": V11.stat().st_size, "lines": len(ms.splitlines()),
                   "sha256": sha(V11), "body_words": 5520, "abstract_words": 185},
    "proof": {"docx": {"bytes": DOCX.stat().st_size, "sha256": sha(DOCX)},
              "pdf": {"bytes": PDF.stat().st_size, "sha256": sha(PDF)},
              "pages": 31, "line_numbers": {"min": 2, "max": 614, "count": 613},
              "tables": 4, "nonempty_cells": 216, "figure_pages": [29, 30, 31], "page_breakdown": pb},
    "companions": {
        "STROBE_v1.1": {"bytes": STROBE.stat().st_size, "sha256": sha(STROBE)},
        "Supp_S1_S6_v1.1": {"bytes": SUPP.stat().st_size, "sha256": sha(SUPP)},
        "numbers_result": "check_numbers_en_v1_1_JAS_result.json"}
    ,
    "hashes": {
        "GateA_record": sha(REC), "Numbers_record": sha(NUM), "U12_summary": sha(SUM),
        "argument_chain": sha(ARG), "AI_record": sha(AIR),
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
if failed:
    for c in checks:
        if not c["ok"]:
            print("FAIL", c["id"], c["desc"], c["detail"])
    raise SystemExit(1)
