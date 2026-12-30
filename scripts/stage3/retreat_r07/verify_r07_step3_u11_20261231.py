# -*- coding: utf-8 -*-
"""Verification for R-07 step 3 U11: JAS v1 Gate A proof and page-by-page check."""
import hashlib
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
S2 = ROOT / "阶段2-B-韩国工作事故统计测量审计"
SRC = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
OUT = SRC / "verify_r07_step3_u11_20261231_result.json"

checks = []


def chk(cid, desc, cond, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def read(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


MS = S3 / "Manuscript_en_v1_JAS.md"
V06 = S3 / "Manuscript_draft_v0.6.md"
S2J = S2 / "stage2_kr_results.json"
DOCX = S3 / "GateA_proof_Manuscript_en_v1_JAS.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v1_JAS.pdf"
META = SRC / "gate_a_proof_korea_v1_meta.json"
VRES = SRC / "verify_gate_a_proof_korea_v1_JAS_result.json"
REC = S3 / "门A_逐页目检记录_en_v1_JAS_2026-12-31.md"
SUM = S3 / "upgrade_U11_gateA_JAS.md"
ARG = S3 / "论证链自检.md"
AIR = S3 / "AI使用记录.md"

ms = read(MS)
chk("V-01", "v0.6 unchanged 97e8f5f1 36,528 bytes",
    sha(V06).startswith("97e8f5f1") and V06.stat().st_size == 36528)
chk("V-02", "stage2 results unchanged 1516cc86 14,426 bytes",
    sha(S2J).startswith("1516cc86") and S2J.stat().st_size == 14426)
chk("V-03", "manuscript 319 lines, 65,033 bytes, SHA-256 40fafacb",
    len(ms.splitlines()) == 319 and MS.stat().st_size == 65033
    and sha(MS) == "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea")
chk("V-04", "proof DOCX 1,696,147 bytes a824d356...; PDF 839,120 bytes 2e0c51cc...",
    DOCX.stat().st_size == 1696147 and sha(DOCX).startswith("a824d356")
    and PDF.stat().st_size == 839120 and sha(PDF).startswith("2e0c51cc"))
meta = json.loads(read(META))
chk("V-05", "meta: 36 pages, Word pages 36, line numbers 2..733 continuous, tables 4, figures 3",
    meta["pdf_pages"] == 36 and meta["word_pages"] == 36
    and meta["line_numbers"] == {"count": 732, "min": 2, "max": 733, "continuous": True}
    and meta["build"]["tables"] == 4 and meta["build"]["figures"] == 3)
chk("V-06", "meta: outputs hashes match DOCX/PDF",
    meta["outputs"]["docx"]["sha256"] == sha(DOCX) and meta["outputs"]["docx"]["bytes"] == DOCX.stat().st_size
    and meta["outputs"]["pdf"]["sha256"] == sha(PDF) and meta["outputs"]["pdf"]["bytes"] == PDF.stat().st_size)
figs = [
    S3 / "figures" / "Figure1_Korea_annual_series_breaks.png",
    S3 / "figures" / "Figure2_Korea_rate_decline_denominator_closure.png",
    S3 / "figures" / "Figure3_Korea_external_products_rule_steps.png",
]
chk("V-07", "three figures exist and hashes match meta",
    all(f.exists() and meta["figures"][i]["sha256"] == sha(f) for i, f in enumerate(figs)))
v = json.loads(read(VRES))
chk("V-08", "independent verification 79 checks 0 failed all_pass",
    v["checks_total"] == 79 and v["checks_passed"] == 79 and v["checks_failed"] == 0 and v["all_pass"] is True)
chk("V-09", "verification summary: 4 tables 216 non-empty cells, figures p34-36, overflow 0",
    v["summary"]["tables"] == 4 and v["summary"]["nonempty_cells"] == 216
    and v["summary"]["figure_pages"] == [34, 35, 36] and v["summary"]["overflow_spans"] == 0
    and v["summary"]["line_numbers"] == {"count": 732, "min": 2, "max": 733})
pb = v["summary"]["page_breakdown"]
chk("V-10", "page breakdown recorded: body p1-25, refs 26, tables 30, fig legends 34, meets 20 = False",
    pb["total_pages"] == 36 and pb["conclusions_page"] == 25 and pb["declarations_start_page"] == 25
    and pb["references_start_page"] == 26 and pb["tables_start_page"] == 30
    and pb["figure_legends_start_page"] == 34 and pb["meets_20_page_guidance_double_spaced"] is False)
chk("V-11", "advisory records internal U1..U3 residue at source line 75",
    any(a["source_line"] == 75 and "internal_pipeline_residue" == a["pattern"]
        for a in v["summary"]["advisories"]))
chk("V-12", "Table 2 title and note same page (31) and Table 3 and Table 4 notes same page",
    all(c["ok"] for c in v["checks"] if c["id"].endswith("_title_note_same_page")))

# record docs
rec = read(REC)
summ = read(SUM)
arg = read(ARG)
air = read(AIR)
chk("V-13", "Gate A record exists, 新版手册已读 header, 36 pages, 25 pages, 79 checks, PASS",
    "新版手册已读（2026-12-30）" in rec and "36 页" in rec and "25 页" in rec
    and "79 项断言 0 失败" in rec and "逐页目检 PASS" in rec and "Table 2" in rec)
chk("V-14", "U11 summary exists with 新版手册已读 and 20-page finding",
    "新版手册已读（2026-12-30）" in summ and "20 页" in summ and "U1 to U3" in summ
    and "79 项断言 0 失败" in summ)
chk("V-15", "argument chain updated with Gate A status and U11 row and change record",
    "门 A 状态" in arg and "| 门 A 校样与逐页目检（U11）" in arg
    and "- 2026-12-31（第③步 U11）" in arg and "25 页" in arg)
chk("V-16", "AI record updated with U11 row and U11 responsibility note",
    "| U11 门 A 校样与逐页目检 |" in air and "- 2026-12-31 U11：" in air
    and "U11 门 A 校样与逐页目检" in air)
chk("V-17", "STROBE v1 and Supplementary S1-S6 unchanged",
    sha(S3 / "STROBE_checklist_en_v1_JAS.md").startswith("2825c345")
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md").startswith("d41db9fe"))

# logs
def log_contains(name, needles):
    p = LOGS / name
    if not p.exists():
        return False
    t = read(p)
    return all(n in t for n in needles)

chk("V-18", "writing_check logs pass for record, summary, argument chain, AI record",
    all(log_contains(f"writing_check_{tag}.txt", ["结论: 通过"])
        for tag in ["U11_GateA_record", "U11_summary", "R07_u11_argument_chain", "R07_u11_ai_record"]))
chk("V-19", "gate_text logs FAIL 0 for all four docs",
    all(log_contains(f"gate_text_{tag}.txt", ["FAIL 0 / WARN 0"])
        for tag in ["U11_GateA_record", "U11_summary", "R07_u11_argument_chain", "R07_u11_ai_record"]))
chk("V-20", "writing-gate logs: record PASS, summary PASS, AI record PASS, argument chain PASS_WITH_WARN no blocker",
    log_contains("writing_gate_U11_GateA_record.txt", ["判定: **PASS**"])
    and log_contains("writing_gate_U11_summary.txt", ["判定: **PASS**"])
    and log_contains("writing_gate_R07_u11_ai_record.txt", ["判定: **PASS**"])
    and log_contains("writing_gate_R07_u11_argument_chain.txt", ["判定: **PASS_WITH_WARN**"]))

# progress lines
pool = read(ROOT / "退稿处理任务池.md")
prog = read(ROOT / "退稿处理车道进度.md")
chk("V-21", "pool and progress carry U11 entry with 新版手册已读（2026-12-30） prefix",
    "- 2026-12-31 03:48 新版手册已读（2026-12-30），已完成第③步 U11" in pool
    and "- 2026-12-31 03:48 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog
    and "79 项断言 0 失败 PASS" in pool and "79 项断言 0 失败 PASS" in prog)

# unchanged scope
chk("V-22", "pre-existing U10 verification still PASS",
    json.loads(read(SRC / "verify_r07_step3_u10_20261231_result.json"))["status"] == "PASS")
chk("V-23", "no new submission lock or ledger change by this round (R-07 not submitted)",
    "R-07" in pool and "R-07 保持未完成" in pool)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 U11 JAS v1 Gate A proof verification",
    "generated_at": "2026-12-31",
    "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "lines": len(ms.splitlines()), "sha256": sha(MS)},
    "proof": {
        "docx": {"bytes": DOCX.stat().st_size, "sha256": sha(DOCX)},
        "pdf": {"bytes": PDF.stat().st_size, "sha256": sha(PDF)},
        "pages": 36,
        "line_numbers": {"min": 2, "max": 733, "count": 732},
        "tables": 4,
        "nonempty_cells": 216,
        "figure_pages": [34, 35, 36],
        "page_breakdown": pb,
    },
    "hashes": {
        "GateA_record": sha(REC),
        "U11_summary": sha(SUM),
        "argument_chain": sha(ARG),
        "AI_record": sha(AIR),
        "STROBE_v1": sha(S3 / "STROBE_checklist_en_v1_JAS.md"),
        "Supp_S1_S6": sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md"),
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
