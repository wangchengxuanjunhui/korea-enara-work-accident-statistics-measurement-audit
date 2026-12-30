# -*- coding: utf-8 -*-
"""Independent verification of R-07 step 3 v1.2 revision round (2026-12-31).

Checks the v1.2 manuscript, build and check results, revision record, new-rule
files, task pool and lane progress entries, and that v1.1, v1, v0.6 and the
v1.1 companion files (STROBE, supplementary, Gate A proof) are unchanged.
"""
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
OUT = R07 / "verify_r07_step3_v1_2_20261231_result.json"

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
MS11 = S3 / "Manuscript_en_v1_1_JAS.md"
REC = S3 / "修订记录_en_v1.2_JAS_2026-12-31.md"
BUILD_META = R07 / "build_en_v1_2_JAS_meta.json"
CHECK_RES = R07 / "check_en_v1_2_JAS_result.json"

t = read(MS)
raw = MS.read_bytes()

# manuscript facts
chk("M-01", "v1.2 manuscript 54,620 bytes, 319 lines, sha 1daebc32",
    len(raw) == 54620 and len(t.splitlines()) == 319
    and sha(MS) == "1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6",
    (len(raw), len(t.splitlines()), sha(MS)[:16]))
m_ab = re.search(r"^## Abstract\n(.*?)^Keywords:", t, re.S | re.M)
ab = " ".join(m_ab.group(1).split())
chk("M-02", "abstract 182 words and 156,660 once", len(ab.split()) == 182 and ab.count("156,660") == 1, len(ab.split()))
body = t[t.index("## 1. Introduction"):t.index("## Declarations")]
t2c = t[:t.index("## Declarations")]
chk("M-03", "body 5,522 words, title to Conclusions 5,735 words (<= v1.1 5,736)",
    len(body.split()) == 5522 and len(t2c.split()) == 5735, (len(body.split()), len(t2c.split())))
chk("M-04", "v1.2 keywords, 4 tables, 3 figures and 20 references retained",
    "Keywords: measurement audit; rounding intervals; reporting breaks; official statistics; data quality; occupational injuries" in t
    and all(f"### Table {i}." in t for i in [1, 2, 3, 4])
    and t.count("![Figure ") == 3
    and len([x for x in t[t.index("## References"):t.index("## Tables")].strip().split("\n\n") if x.strip()][1:]) == 20)

# build and check results
bm = json.loads(read(BUILD_META))
cm = json.loads(read(CHECK_RES))
chk("R-01", "build meta PASS 61/61 and source v1.1 hash aea4b9f6",
    bm["status"] == "PASS" and bm["assertions"] == {"total": 61, "passed": 61, "failed": 0}
    and bm["source"]["sha256"].startswith("aea4b9f6dc2a56d5")
    and bm["output"]["sha256"] == sha(MS))
chk("R-02", "check_en v1.2 PASS 304/304", cm["status"] == "PASS" and cm["assertions"]["failed"] == 0
    and cm["assertions"]["total"] == 304, cm["assertions"])
chk("R-03", "v1.1 source unchanged 54,407 bytes and sha aea4b9f6",
    MS11.stat().st_size == 54407 and sha(MS11).startswith("aea4b9f6dc2a56d5"))
chk("R-04", "v1 and v0.6 manuscripts unchanged",
    (S3 / "Manuscript_en_v1_JAS.md").stat().st_size == 65033 and sha(S3 / "Manuscript_en_v1_JAS.md").startswith("40fafacb1fc0e6ae")
    and (S3 / "Manuscript_draft_v0.6.md").stat().st_size == 36528 and sha(S3 / "Manuscript_draft_v0.6.md").startswith("97e8f5f1187ae7c5"))

# revision record
rt = read(REC)
chk("D-01", "revision record starts with 新版手册已读 and lists P1 A-D and P2",
    "新版手册已读（2026-12-30）" in rt and all(x in rt for x in [
        "admissible rounding bound", "P1", "0.0939", "0.1178", "descriptive trend bounds",
        "non-inferential", "not Cohen's kappa", "approximately the printed 10.9%",
        "133 printed recomputable cells", "g = 156,660/22,754,436 = 0.6885%"]))
chk("D-02", "revision record states P2-4 partial acceptance and next steps",
    "P2-4" in rt and "部分接受" in rt and "门 B v1.2 复评" in rt)
chk("D-03", "record sha 9d2c996f", sha(REC).startswith("9d2c996fd198119771988b5a8f5f5ac0"))

# new-rule files and logs
AG = read(S3 / "论证链自检.md")
AI = read(S3 / "AI使用记录.md")
chk("N-01", "论证链自检 v1.2 note appended and 新版手册已读",
    "2026-12-31（第③步 v1.2 修订）" in AG and "Manuscript_en_v1_2_JAS.md" in AG and "新版手册已读（2026-12-30）" in AG)
chk("N-02", "AI使用记录 v1.2 note appended", "2026-12-31 v1.2 修订" in AI and "check_en_v1_2_JAS.py" in AI)

PROG = read(PIPE / "退稿处理车道进度.md")
POOL = read(PIPE / "退稿处理任务池.md")
chk("P-01", "lane progress has v1.2 entry starting with 新版手册已读（2026-12-30）",
    "- 2026-12-31 04:16 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in PROG
    and "第③步 v1.2 修订" in PROG)
chk("P-02", "task pool has v1.2 sub-bullet under R-07",
    "  - 2026-12-31 04:16 新版手册已读（2026-12-30），已完成第③步 v1.2 修订" in POOL
    and "Manuscript_en_v1_2_JAS.md" in POOL)
lines = POOL.split("\n")
idx = next(i for i, l in enumerate(lines) if l.startswith("  - 2026-12-31 04:16 "))
chk("P-03", "v1.2 sub-bullet follows the Gate B v1.1 sub-bullet and R-07 stays open",
    lines[idx - 1].startswith("  - 2026-12-31 04:08 ") and any(l.startswith("- [ ] R-07") for l in lines))

# unmodified companion v1.1 files
chk("U-01", "STROBE v1.1 and Supplementary v1.1 unchanged",
    (S3 / "STROBE_checklist_en_v1_1_JAS.md").stat().st_size == 15530
    and (S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md").stat().st_size == 27989)
chk("U-02", "Gate A v1.1 proof files unchanged",
    (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.docx").stat().st_size == 1693064
    and (S3 / "GateA_proof_Manuscript_en_v1_1_JAS.pdf").stat().st_size == 818368)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 v1.2 revision independent verification (2026-12-31)",
    "generated_at": "2026-12-31",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "lines": len(t.splitlines()), "sha256": sha(MS)},
        "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "build_meta": {"file": BUILD_META.name, "status": bm["status"], "assertions": bm["assertions"]},
        "check_result": {"file": CHECK_RES.name, "status": cm["status"], "assertions": cm["assertions"]},
    },
    "assertions": {"total": len(checks), "passed": passed, "failed": failed},
    "checks": checks,
    "status": "PASS" if failed == 0 else "FAIL",
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("status", res["status"], "total", len(checks), "passed", passed, "failed", failed)
sys.exit(0 if failed == 0 else 1)
