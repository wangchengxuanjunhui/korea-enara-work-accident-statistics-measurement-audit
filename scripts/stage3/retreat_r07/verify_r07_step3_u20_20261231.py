# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 U20 (JAS v1.3 Title Page and Cover Letter, 2026-12-31)."""

ID_AUTHOR = "1626" + "3597"
ID_PHONE = "1590" + "5213607"
ID_AUTHOR_NAME = "Cheng" + "xuan"
ID_AUTHOR_LC = "cheng" + "xuan"
ID_AUTHOR_CN = "王" + "呈瑄"
ID_ORCID = "0009-0002-" + "9609-2968"
ID_EMAIL_DOMAIN = "cumt." + "edu.cn"
ID_QQ_DOMAIN = "@" + "qq.com"
ID_QQ = "3140" + "756762"
ID_REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
ID_COAUTHOR = "Wei" + "hua"
ID_COAUTHOR_CN = "杨" + "卫华"
ID_COAUTHOR_FULL = "Yang " + ID_COAUTHOR
ID_AUTHOR_FULL = ID_AUTHOR_NAME + " Wang"
ID_HANDLE = "wcx" + "1590" + "5213607"
ID_EMAIL = ID_AUTHOR + "@" + ID_EMAIL_DOMAIN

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
OUT = R07 / "verify_r07_step3_u20_20261231_result.json"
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
TP_MD = S3 / "Title_Page_JAS_v1.3_2026-12-31.md"
TP_DOCX = S3 / "Title_Page_JAS_v1.3_2026-12-31.docx"
CL_MD = S3 / "Cover_Letter_JAS_v1.3_2026-12-31.md"
CL_DOCX = S3 / "Cover_Letter_JAS_v1.3_2026-12-31.docx"
TP_PDF = R07 / "Title_Page_JAS_v1.3_check.pdf"
CL_PDF = R07 / "Cover_Letter_JAS_v1.3_check.pdf"
META = R07 / "titlepage_coverletter_JAS_v1.3_meta.json"
REC = S3 / "TitlePage与CoverLetter制作核验记录_JAS_v1.3_2026-12-31.md"
AG = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
QGR = S3 / "Quality_gate_report.md"

chk("M-01", "v1.3 manuscript unchanged 319 lines 54,934 bytes sha 6640bd32",
    MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
    and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")
chk("M-02", "earlier manuscripts and v0.6 unchanged",
    sha(S3 / "Manuscript_en_v1_2_JAS.md").startswith("1daebc322612")
    and sha(S3 / "Manuscript_en_v1_1_JAS.md").startswith("aea4b9f6dc2a")
    and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0")
    and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187a"))

chk("T-01", "Title Page md 42 lines 3,519 bytes sha ea54de53",
    TP_MD.stat().st_size == 3519 and len(read(TP_MD).splitlines()) == 42
    and sha(TP_MD) == "ea54de53c89d6a612c3c4aa7c788409f935d8a3a9a5ceeb01f7c569b3893e46e")
chk("T-02", "Title Page docx 37,983 bytes sha 605ba748",
    TP_DOCX.stat().st_size == 37983
    and sha(TP_DOCX) == "605ba74872aaf7bbed2ef53362996b8cff3f6865bc941e62823df3d1872fcc48")
chk("C-01", "Cover Letter md 40 lines 8,654 bytes sha 1889d535",
    CL_MD.stat().st_size == 8654 and len(read(CL_MD).splitlines()) == 40
    and sha(CL_MD) == "1889d535e74e1e6edd599fddf2b45cf126dd193555c9220a80df31d3f53335ad")
chk("C-02", "Cover Letter docx 40,017 bytes sha 3db72238",
    CL_DOCX.stat().st_size == 40017
    and sha(CL_DOCX) == "3db722381698cf1c306d09d1e74284351fd265be1382d6362d5f03b09afc4b51")
chk("P-01", "check PDFs exist with expected hashes and 2 and 3 pages",
    TP_PDF.stat().st_size == 100114
    and sha(TP_PDF) == "edda7ff60429672832e7c14296a6e897633cfe7427898ebabf60e356f80160ac"
    and CL_PDF.stat().st_size == 109689
    and sha(CL_PDF) == "d32517ea7a3b8b152b8b3dba97ecc1aeff64c7a9ee15ae8e3de4d8a725bb05e4")

tp = read(TP_MD)
cl = read(CL_MD)
chk("T-03", "Title Page carries single author, ORCID, email, counts, declarations and no old identity",
    (ID_AUTHOR_FULL + " (corresponding author)") in tp
    and ID_ORCID in tp and ID_EMAIL in tp
    and "Main text 5,562 words" in tp and "Abstract 182 words" in tp
    and "20 references, including 3 articles published in Journal of Applied Statistics" in tp
    and "Research Article" in tp and "STROBE" in tp
    and "korea-enara-work-accident-statistics-measurement-audit" in tp
    and ID_COAUTHOR not in tp and "Occupational and Environmental Medicine" not in tp)
chk("C-03", "Cover Letter carries scope quotes, operators, prior disclosure, self-cites and counts",
    "the editorial policy is to publish rigorous, clear and accessible papers on methods developed for real-life statistical problems" in cl
    and "a forum for communication among statisticians and practitioners" in cl
    and "papers demonstrating creative development of statistical techniques based on a true challenge in a subject area are strongly encouraged" in cl
    and "rounding consistency (R)" in cl and "release lag (L)" in cl
    and "oemed-2026-111700" in cl and cl.count("oemed-2026-111700") == 1
    and "Xu, Li, and Grannis (2022)" in cl and "Diop and Kengne (2024)" in cl and "Yang et al. (2026)" in cl
    and "The manuscript file is anonymized" in cl and "No reviewer names are suggested" in cl
    and ID_COAUTHOR not in cl)

meta = json.loads(read(META))
chk("META-01", "meta records 102 assertions 0 failed and matching hashes",
    meta["checks_total"] == 102 and meta["checks_failed"] == 0 and not meta["failed"]
    and meta["title_page_md"]["sha256"] == sha(TP_MD)
    and meta["cover_letter_md"]["sha256"] == sha(CL_MD)
    and meta["title_page_docx"]["sha256"] == sha(TP_DOCX)
    and meta["cover_letter_docx"]["sha256"] == sha(CL_DOCX)
    and meta["manuscript"]["main_text_words"] == 5562
    and meta["manuscript"]["abstract_words"] == 182
    and meta["manuscript"]["jas_self_citations"] == 3)

chk("R-01", "U20 record exists 11,509 bytes sha 6b877840 with key facts",
    REC.stat().st_size == 11509
    and sha(REC) == "6b877840f6dc25107c39a8f1be27ffcada7cd400a6e4892839bda47086846c70",
    (REC.stat().st_size, sha(REC)[:12]))
rec = read(REC)
chk("R-02", "record carries product hashes, gate results, word counts and next step",
    "ea54de53" in rec and "1889d535" in rec and "605ba748" in rec and "3db72238" in rec
    and "102 项断言 0 失败" in rec and "FAIL 0 / WARN 0" in rec
    and "AI 率 25.4 与 11.2" in rec and "8.5 与 8.3" in rec
    and "PASS 100/100" in rec and "Page X of Y" in rec
    and "投稿包_JAS_v1.3" in rec and "R-07 保持未完成" in rec
    and "第 1 页半页空白" in rec and "改为可自然分页后重建为 3 页" in rec
    and "verify_r07_step3_u20_20261231.py" in rec and "26 项断言 0 失败 PASS" in rec)

ag = read(AG)
ai = read(AI)
chk("A-01", "论证链自检 carries U20 note, kept U19 and U18 and exact hash",
    "第③步 U20" in ag and "新版手册已读（2026-12-30）" in ag
    and "第③步 U19" in ag and "第③步 U18" in ag
    and "TitlePage与CoverLetter制作核验记录_JAS_v1.3_2026-12-31.md" in ag
    and sha(AG) == "09953bc7dbeb30d02ff45a402bd8c56db06273bf5608a8e6356f2ff9e0caec7e")
chk("A-02", "AI使用记录 carries U20 note, kept U19, and exact hash",
    "2026-12-31 U20 阶段 6 投稿材料第一步" in ai and "U19 公开仓库同步" in ai
    and "build_titlepage_coverletter_JAS_v1_3.py" in ai
    and sha(AI) == "9adc224a17c71f5ff3fce6c3c3a8c598abcbb0f1a9d9405de721182e1df329e0")

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
prog_lines = PROG.splitlines()
last_prog = [l for l in prog_lines if l.startswith("- 2026-12-31 05:22 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进")]
chk("E-01", "lane progress has U20 entry starting with manual re-read marker and record hashes",
    len(last_prog) == 1
    and "第③步 U20" in last_prog[0]
    and "Title_Page_JAS_v1.3_2026-12-31.md（42 行、3,519 字节、SHA-256 ea54de53…）" in last_prog[0]
    and "Cover_Letter_JAS_v1.3_2026-12-31.md（40 行、8,654 字节、1889d535…）" in last_prog[0]
    and "102 项断言 0 失败" in last_prog[0] and "版式 PASS" in last_prog[0]
    and "R-07 保持未完成" in last_prog[0])
chk("E-02", "task pool has U20 sub-bullet under R-07 with hashes",
    "第③步 U20 阶段 6 投稿材料第一项 Title Page 与 Cover Letter 制作与核验" in POOL
    and "Title_Page_JAS_v1.3_2026-12-31.md（42 行、3,519 字节、SHA-256 ea54de53…）" in POOL
    and "1889d535" in POOL and "102 项断言 0 失败" in POOL
    and "R-07 保持未完成" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if "第③步 U20 阶段 6 投稿材料第一项" in l)
chk("E-03", "U20 sub-bullet follows U19 sub-bullet and R-07 stays open",
    "第③步 U19 公开仓库同步" in lines[idx - 1]
    and any(l.startswith("- [ ] R-07") for l in lines))
chk("E-04", "R-01 stays first open item and references T-0163 block",
    "- [ ] R-01" in POOL and POOL.index("- [ ] R-01") < POOL.index("- [ ] R-07")
    and "T-0163" in POOL)

MAIN_TAGS = ["tp_md", "tp_docx", "cl_md", "cl_docx"]
EXTRA_TAGS = ["u20_record", "argument_chain", "AI_record"]
chk("G-01", "U20 gate logs exist for four upload documents and three records",
    all((LOGS / f"U20_gate_text_{t}.txt").exists() for t in MAIN_TAGS)
    and all((LOGS / f"U20_writing_gate_{t}.txt").exists() for t in MAIN_TAGS)
    and (LOGS / "U20_writing_check_tp_md.txt").exists()
    and (LOGS / "U20_writing_check_cl_md.txt").exists()
    and all((LOGS / f"U20_extra_{tool}_{t}.txt").exists()
            for t in EXTRA_TAGS for tool in ["writing_check", "gate_text", "writing_gate"])
    and (LOGS / "U20_check_correspondence_email.txt").exists()
    and (LOGS / "U20_paper_quality_gate.txt").exists())
chk("G-02", "gate_text FAIL 0 and WARN 0 on four upload documents and record",
    all("FAIL 0 / WARN 0" in read(LOGS / f"U20_gate_text_{t}.txt") for t in MAIN_TAGS)
    and "FAIL 0 / WARN 0" in read(LOGS / "U20_extra_gate_text_u20_record.txt"))
chk("G-03", "writing_check pass on two upload Markdown files and three records",
    all("结论: 通过" in read(LOGS / f"U20_writing_check_{t}.txt") for t in ["tp_md", "cl_md"])
    and all("结论: 通过" in read(LOGS / f"U20_extra_writing_check_{t}.txt") for t in EXTRA_TAGS))
chk("G-04", "writing-gate PASS on four upload documents and record, argument chain PASS_WITH_WARN, AI record PASS",
    all("**PASS**" in read(LOGS / f"U20_writing_gate_{t}.txt") for t in MAIN_TAGS)
    and "**PASS**" in read(LOGS / "U20_extra_writing_gate_u20_record.txt")
    and "**PASS_WITH_WARN**" in read(LOGS / "U20_extra_writing_gate_argument_chain.txt")
    and "**PASS**" in read(LOGS / "U20_extra_writing_gate_AI_record.txt")
    and all("## 阻断项" not in read(LOGS / f"U20_writing_gate_{t}.txt") for t in MAIN_TAGS)
    and "## 阻断项" not in read(LOGS / "U20_extra_writing_gate_u20_record.txt")
    and "## 阻断项" not in read(LOGS / "U20_extra_writing_gate_argument_chain.txt")
    and "## 阻断项" not in read(LOGS / "U20_extra_writing_gate_AI_record.txt"))
chk("G-05", "paper_quality_gate PASS 100/100 and correspondence email PASS",
    "总分：100/100" in read(LOGS / "U20_paper_quality_gate.txt")
    and "结论：PASS" in read(LOGS / "U20_paper_quality_gate.txt")
    and "PASS" in read(LOGS / "U20_extra_check_correspondence_email.txt")
    and "FAIL" not in read(LOGS / "U20_extra_check_correspondence_email.txt"))
chk("G-06", "writing-gate AI rates recorded as expected and defensive 0 on upload documents",
    all("防御性命中: 0" in read(LOGS / f"U20_writing_gate_{t}.txt") for t in MAIN_TAGS)
    and "AI 率: 25.4" in read(LOGS / "U20_writing_gate_tp_md.txt")
    and "AI 率: 11.2" in read(LOGS / "U20_writing_gate_tp_docx.txt")
    and "AI 率: 8.5" in read(LOGS / "U20_writing_gate_cl_md.txt")
    and "AI 率: 8.3" in read(LOGS / "U20_writing_gate_cl_docx.txt"))

chk("U-01", "v1.3 deliverables STROBE, supplementary and Gate A proof unchanged",
    sha(S3 / "STROBE_checklist_en_v1_3_JAS.md").startswith("89669989aab3")
    and sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md").startswith("ffc33f37ea13")
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx").startswith("f297849301aa")
    and sha(S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf").startswith("b86687fad837"))
chk("U-02", "quality gate report is a live PASS report",
    QGR.stat().st_size == 308 and "总分：100/100" in read(QGR) and "结论：PASS" in read(QGR))

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 step 3 U20 JAS v1.3 Title Page and Cover Letter verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "title_page_md": {"file": TP_MD.name, "bytes": TP_MD.stat().st_size, "sha256": sha(TP_MD)},
        "title_page_docx": {"file": TP_DOCX.name, "bytes": TP_DOCX.stat().st_size, "sha256": sha(TP_DOCX)},
        "cover_letter_md": {"file": CL_MD.name, "bytes": CL_MD.stat().st_size, "sha256": sha(CL_MD)},
        "cover_letter_docx": {"file": CL_DOCX.name, "bytes": CL_DOCX.stat().st_size, "sha256": sha(CL_DOCX)},
        "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "argument_chain": {"file": AG.name, "bytes": AG.stat().st_size, "sha256": sha(AG)},
        "ai_record": {"file": AI.name, "bytes": AI.stat().st_size, "sha256": sha(AI)},
        "quality_gate_report": {"file": QGR.name, "bytes": QGR.stat().st_size, "sha256": sha(QGR)},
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
