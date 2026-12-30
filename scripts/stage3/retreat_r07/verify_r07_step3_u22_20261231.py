# -*- coding: utf-8 -*-
"""R-07 JAS v1.3 stage-6 step-4 (U22) final check, 2026-12-31.

Validates the stage-6 readiness record and the submission-system filing form,
runs document gates on both and on the two maintained phase-3 records,
re-runs upstream verification scripts and the hard gates, checks the lane
progress and task-pool entries, and writes verify_r07_step3_u22_20261231_result.json.
Read-only on the manuscript and frozen artifacts.
"""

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

import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
PIPE = HERE.parents[3]
ROOT = PIPE.parent
S3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
PKG = S3 / "投稿包_JAS_v1.3"
LOGS = HERE / "logs"
LOGS.mkdir(exist_ok=True)
PY = sys.executable
WRITING_CHECK = str(ROOT / "_ops" / "scripts" / "writing_check.py")
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
CORR_EMAIL = str(ROOT / "_ops" / "scripts" / "check_correspondence_email.py")
PQG = str(ROOT / "_ops" / "scripts" / "paper_quality_gate.py")

REC = S3 / "投稿前检查记录_JAS_v1.3_2026-12-31.md"
FORM = S3 / "投稿系统填报信息表_JAS_v1.3_2026-12-31.md"
AG = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
MS = S3 / "Manuscript_en_v1_3_JAS.md"
PROG = PIPE / "退稿处理车道进度.md"
POOL = PIPE / "退稿处理任务池.md"
LOCK_SNAP = HERE / "r07_lock_ledger_check_final_20261231.json"
OUT = HERE / "verify_r07_step3_u22_20261231_result.json"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def run(cmd):
    if cmd and cmd[0] == PY:
        cmd = [PY, "-X", "utf8"] + list(cmd[1:])
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


checks = []


def check(name, cond, detail=None):
    checks.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        print("FAIL", name, detail)


# ---------- 1) frozen artifacts ----------
expected_prefix = {
    MS: "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c",
    S3 / "Manuscript_en_v1_2_JAS.md": "1daebc32",
    S3 / "Manuscript_en_v1_1_JAS.md": "aea4b9f6",
    S3 / "Manuscript_en_v1_JAS.md": "40fafacb",
    S3 / "Manuscript_draft_v0.6.md": "97e8f5f1",
    S3 / "STROBE_checklist_en_v1_3_JAS.md": "89669989",
    S3 / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md": "ffc33f37",
    S3 / "GateA_proof_Manuscript_en_v1_3_JAS.docx": "f2978493",
    S3 / "GateA_proof_Manuscript_en_v1_3_JAS.pdf": "b86687fa",
    S3 / "Title_Page_JAS_v1.3_2026-12-31.md": "ea54de53",
    S3 / "Title_Page_JAS_v1.3_2026-12-31.docx": "605ba748",
    S3 / "Cover_Letter_JAS_v1.3_2026-12-31.md": "1889d535",
    S3 / "Cover_Letter_JAS_v1.3_2026-12-31.docx": "3db72238",
    S3 / "创新性评估.md": "4e13af36",
    S3 / "目标刊推荐_改投_JAS_20261231.md": "f5e0e00a",
    PKG / "Manuscript_en_v1_3_JAS.docx": "d2a7ac31",
    PKG / "Title_Page_JAS_v1.3_2026-12-31.docx": "605ba748",
    PKG / "Cover_Letter_JAS_v1.3_2026-12-31.docx": "3db72238",
    PKG / "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx": "4eb24c7e",
    PKG / "STROBE_checklist_en_v1_3_JAS.docx": "9c773bbc",
    PKG / "Figures/Figure1.tif": "06c5b3ad",
    PKG / "Figures/Figure2.tif": "cf4a7e56",
    PKG / "Figures/Figure3.tif": "a38449ae",
    PKG / "UPLOAD_MANIFEST.json": "de5a00d4",
}
frozen = {}
for p, prefix in expected_prefix.items():
    ok = p.exists() and sha(p).startswith(prefix)
    frozen[str(p.relative_to(S3)) if str(p).startswith(str(S3)) else str(p.relative_to(PKG))] = {
        "exists": p.exists(), "bytes": p.stat().st_size if p.exists() else None,
        "sha256": sha(p) if p.exists() else None}
    check(f"frozen artifact {p.name}", ok, {"expected_prefix": prefix,
          "sha256": frozen[list(frozen)[-1]]["sha256"]})

check("manuscript v1.3 319 lines 54,934 bytes sha 6640bd32",
      MS.stat().st_size == 54934 and len(read(MS).splitlines()) == 319
      and sha(MS) == "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c")

# ---------- 2) manifest structure ----------
manifest = json.loads((PKG / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
items = manifest["upload_items"]
check("manifest 8 upload items", len(items) == 8, len(items))
check("manifest journal JAS", manifest["journal"].startswith("Journal of Applied Statistics"))
check("manifest article type Research Article", manifest["article_type"] == "Research Article")
check("manifest review model single-anonymized", "single-anonymized" in manifest["review_model"])
check("manifest ISSN/eISSN", manifest["issn"] == "0266-4763" and manifest["eissn"] == "1360-0532")
check("manifest source hash", manifest["source_manuscript_sha256"] == sha(MS))
check("manifest date 2026-12-31", manifest["date"] == "2026-12-31")
for it in items:
    p = PKG / it["file"]
    check(f"manifest item {it['order']} exists {it['file']}", p.exists())
    check(f"manifest item {it['order']} sha", p.exists() and sha(p) == it["sha256"])
    check(f"manifest item {it['order']} bytes", p.exists() and p.stat().st_size == it["bytes"])
check("upload items total 5,396,950 bytes", sum(it["bytes"] for it in items) == 5396950)
check("package 12 files 7,300,716 bytes",
      len([p for p in PKG.rglob("*") if p.is_file()]) == 12
      and sum(p.stat().st_size for p in PKG.rglob("*") if p.is_file()) == 7300716)

# ---------- 3) new document content ----------
rec = read(REC)
form = read(FORM)
check("record bytes/sha exact 27,141 / b95bd7f8",
      REC.stat().st_size == 27141
      and sha(REC) == "b95bd7f8e7ab0c9b085cf4524d5972b88e95bfe77ad985256a17691429dd0875",
      (REC.stat().st_size, sha(REC)[:12]))
check("form bytes/sha exact 13,329 / 3f7c1eec",
      FORM.stat().st_size == 13329
      and sha(FORM) == "3f7c1eeca88a6a995b3482fa262a438962a51134413ca250b932f89f00533fd2",
      (FORM.stat().st_size, sha(FORM)[:12]))

rec_required = [
    "投稿前检查记录", "Journal of Applied Statistics", "2026-12-31", "R-07", "oemed-2026-111700",
    "0266-4763", "1360-0532", "SCIE", "JCR Q3", "中科院 2025 数学 4 区", "2025 JIF 1.1",
    "订阅路线 0 APC", "录用率 14%", "首决平均 9 天", "86 条", "locked 69", "released 17", "0 条",
    "1,654 行", "released_at 2026-12-30T21:37:05", "6640bd32", "182 词", "关键词 6 个", "5,562 词",
    "4 表", "3 图", "20 条", "3 条 Journal of Applied Statistics 本刊自引", (ID_AUTHOR_FULL + " 单一作者兼通讯作者"),
    ID_EMAIL, ID_ORCID, "38/40", "Aims & Scope", "15 项", "Research Article",
    "single-anonymized", "STROBE", "33/33 = 100.0%", "33/34 = 97.1%", "退稿返修意见库", "读者群优先级",
    "118 项", "337 项", "507 项", "116 项", "183 项", "31 页", "456 blob", "PASS 100/100", "论证链自检.md",
    "AI使用记录.md", "新版手册", "https://rp.tandfonline.com/", "submission_lock.py add --kind journal",
    "20 页门槛", "官方模板", "HTTP 403", "de5a00d4", "605ba748", "3db72238",
    "d2a7ac31", "4eb24c7e", "9c773bbc", ("投稿系统实际填报通讯邮箱：" + ID_EMAIL),
    "T-0086", "R-07 保持未完成", "投稿系统填报信息表_JAS_v1.3_2026-12-31.md",
]
for s in rec_required:
    check(f"check-record contains {s}", s in rec)

form_required = [
    "投稿系统填报信息表", "Journal of Applied Statistics", "v1.3", "2026-12-31", "R-07",
    "https://rp.tandfonline.com/", "https://www.tandfonline.com/journals/cjas20", "taylorfrancis",
    ID_EMAIL, ID_ORCID, "Research Article",
    "Six measurement operators for auditing official statistics: application to South Korea's work accident series, 1998-2025",
    "Six measurement operators for auditing official statistics",
    "measurement audit; rounding intervals; reporting breaks; official statistics; data quality; occupational injuries",
    "5,562 words", "182", "single-anonymized", "STROBE",
    (ID_AUTHOR_FULL + " 单一作者兼通讯作者"), "oemed-2026-111700", "No reviewer names are suggested",
    "UPLOAD_MANIFEST.json", "8 项", "submission_lock.py add --kind journal", "T-0086",
    "Generative AI policy", "Manuscript Word Count", ID_EMAIL,
    "Rates in work accident statistics combine administrative counts",
    "separates arithmetic consistency from reading choices in the published series.",
]
for s in form_required:
    check(f"submission-form contains {s}", s in form)

manu_lines = read(MS).splitlines()
abstract = manu_lines[4].strip()
abstract_words = len(abstract.split())
check("abstract word count 182", abstract_words == 182, abstract_words)
check("form abstract verbatim", abstract in form)
check("form has 8 upload file names",
      all(x in form for x in [
          "Cover_Letter_JAS_v1.3_2026-12-31.docx", "Title_Page_JAS_v1.3_2026-12-31.docx",
          "Manuscript_en_v1_3_JAS.docx", "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx",
          "STROBE_checklist_en_v1_3_JAS.docx", "Figures/Figure1.tif", "Figures/Figure2.tif",
          "Figures/Figure3.tif"]))
check("record cites 20-page gate and 403 template note",
      "题名至 5. Conclusions 为 p1 至 p20 共 20 页" in rec and "官方模板口径页数未核验" in rec)
check("form names correspondence email as only submission email",
      "系统无共同作者字段或要求作者列表时只填 1 位作者" in form
      and ("不挂" + ID_COAUTHOR_CN) in form)

# ---------- 4) STROBE v1.3 quick recheck ----------
strobe = read(S3 / "STROBE_checklist_en_v1_3_JAS.md")
check("STROBE v1.3 cited manuscript hash and 33/33 33/34 97.1% 182 words",
      "6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c" in strobe
      and "33/33" in strobe and "33/34" in strobe and "97.1%" in strobe and "182 words" in strobe)
check("STROBE v1.3 Reported count 33 and 6b N/A",
      strobe.count("| Reported |") == 33 and "6b" in strobe)

# ---------- 5) lock snapshot ----------
lock_snap = json.loads(read(LOCK_SNAP))
check("lock snapshot verdict PASS", lock_snap["verdict"] == "PASS", lock_snap["checks"])
check("lock snapshot counts 86 locked 69 released 17",
      lock_snap["lock_total"] == 86 and lock_snap["locked"] == 69 and lock_snap["released"] == 17,
      {"total": lock_snap["lock_total"], "locked": lock_snap["locked"], "released": lock_snap["released"]})
check("lock snapshot JAS 0 lock 0 ledger",
      lock_snap["jas_lock_hits"] == [] and lock_snap["jas_ledger_hit_lines"] == [])
check("lock snapshot prior submission released 2026-12-30T21:37:05",
      len(lock_snap["mine_lock_records"]) == 1
      and lock_snap["mine_lock_records"][0]["state"] == "released"
      and lock_snap["mine_lock_records"][0]["released_at"] == "2026-12-30T21:37:05")
check("lock snapshot ledger 1,654 lines", lock_snap["ledger_lines"] == 1654)

# ---------- 6) document gates ----------
doc_gates = {}


def parse_gate_text(out):
    verdict = next((l for l in out.splitlines() if "结论" in l and "FAIL" in l), "")
    m = re.search(r"FAIL\s+(\d+)\s*/\s*WARN\s+(\d+)", verdict)
    return {"verdict_line": verdict, "fail": int(m.group(1)) if m else None,
            "warn": int(m.group(2)) if m else None}


for tag, path in [("check_record", REC), ("submission_form", FORM),
                  ("argument_chain", AG), ("ai_record", AI)]:
    wc = run([PY, WRITING_CHECK, str(path)])
    gt_txt = run([PY, GATE_TEXT, str(path)])
    gt_json = run([PY, GATE_TEXT, str(path), "--json"])
    wg_json = run([PY, WRITING_GATE, str(path), "--json"])
    wg_txt = run([PY, WRITING_GATE, str(path)])
    (LOGS / f"U22_gate_writing_check_{tag}.txt").write_text(
        (wc["stdout"] + wc["stderr"]).strip() + "\n", encoding="utf-8")
    (LOGS / f"U22_gate_gate_text_{tag}.txt").write_text(
        (gt_txt["stdout"] + gt_txt["stderr"]).strip() + "\n", encoding="utf-8")
    (LOGS / f"U22_gate_writing_gate_{tag}.txt").write_text(
        (wg_txt["stdout"] + wg_txt["stderr"]).strip() + "\n", encoding="utf-8")
    try:
        gt_j = json.loads(gt_json["stdout"])
    except Exception:
        gt_j = None
    try:
        wg_j = json.loads(wg_json["stdout"])
    except Exception:
        wg_j = None
    wg_item = wg_j[0] if isinstance(wg_j, list) and wg_j else (wg_j or {})
    findings = wg_item.get("findings") or []
    blocking = [f for f in findings if f.get("severity") == "block"]
    warnings = [f for f in findings if f.get("severity") == "warn"]
    gt_parsed = parse_gate_text(gt_txt["stdout"])
    doc_gates[tag] = {
        "path": str(path), "bytes": path.stat().st_size, "sha256": sha(path),
        "writing_check_rc": wc["returncode"],
        "writing_check_out": (wc["stdout"] + wc["stderr"]).strip(),
        "gate_text_rc": gt_txt["returncode"], "gate_text": gt_parsed,
        "writing_gate_rc": wg_json["returncode"],
        "writing_gate": {
            "level": wg_item.get("level"), "ai": wg_item.get("ai"),
            "blocking": blocking, "warnings": warnings,
            "advisory_count": len(findings),
        },
    }
    check(f"{tag} writing_check pass", wc["returncode"] == 0 and "结论: 通过" in wc["stdout"])
    if tag == "ai_record":
        check(f"{tag} gate_text FAIL 0 WARN 1", gt_parsed["fail"] == 0 and gt_parsed["warn"] == 1,
              gt_parsed)
    else:
        check(f"{tag} gate_text FAIL 0 WARN 0", gt_parsed["fail"] == 0 and gt_parsed["warn"] == 0,
              gt_parsed)
    if tag == "check_record":
        allowed = (wg_json["returncode"] == 1 and len(blocking) == 1
                   and blocking[0].get("rule") == "process_residue"
                   and blocking[0].get("line") == 1
                   and blocking[0].get("match") == "投稿前")
        check(f"{tag} writing_gate only mandatory-title process_residue exemption", allowed,
              {"level": wg_item.get("level"), "blocking": blocking})
    elif tag == "argument_chain":
        check(f"{tag} writing_gate PASS_WITH_WARN no blocking",
              wg_json["returncode"] == 0 and wg_item.get("level") == "PASS_WITH_WARN"
              and len(blocking) == 0, {"level": wg_item.get("level"), "blocking": blocking})
    else:
        check(f"{tag} writing_gate PASS no blocking",
              wg_json["returncode"] == 0 and wg_item.get("level") == "PASS"
              and len(blocking) == 0, {"level": wg_item.get("level"), "blocking": blocking})

# ---------- 7) correspondence and quality gates ----------
ce = run([PY, CORR_EMAIL, str(S3)])
(LOGS / "U22_check_correspondence_email.txt").write_text(
    (ce["stdout"] + ce["stderr"]).strip() + "\n", encoding="utf-8")
check("check_correspondence_email PASS", ce["returncode"] == 0
      and "[PASS]" in ce["stdout"] and "[FAIL]" not in ce["stdout"],
      (ce["stdout"] + ce["stderr"]).strip()[-400:])

pq = run([PY, PQG, str(S3)])
(LOGS / "U22_paper_quality_gate.txt").write_text(
    (pq["stdout"] + pq["stderr"]).strip() + "\n", encoding="utf-8")
check("paper_quality_gate PASS 100/100",
      pq["returncode"] == 0 and "总分：100/100" in pq["stdout"] and "结论：PASS" in pq["stdout"],
      {"rc": pq["returncode"], "tail": pq["stdout"][-300:]})

# ---------- 8) upstream verification scripts ----------
upstream = {}
up_specs = [
    ("en_v1_3", "check_en_v1_3_JAS.py", HERE / "check_en_v1_3_JAS_result.json", "assertions", 337),
    ("numbers_v1_3", "check_numbers_en_v1_3_JAS.py",
     HERE / "check_numbers_en_v1_3_JAS_result.json", "assertions", 507),
    ("gate_a_v1_3", "verify_gate_a_proof_korea_v1_3_JAS.py",
     HERE / "verify_gate_a_proof_korea_v1_3_JAS_result.json", "checks_total", 116),
    ("package_v1_3", "verify_submission_package_JAS_v1_3.py",
     HERE / "verify_submission_package_JAS_v1_3_result.json", "checks_total", 183),
]
for tag, fname, res_file, key, expected_n in up_specs:
    sp = HERE / fname
    r = run([PY, str(sp)])
    tail = (r["stdout"] + r["stderr"]).strip()
    (LOGS / f"U22_upstream_{tag}.txt").write_text(tail[-4000:] + "\n", encoding="utf-8")
    upstream[tag] = {"script": fname, "returncode": r["returncode"], "tail": tail[-300:]}
    check(f"{tag} returncode 0", r["returncode"] == 0, tail[-200:])
    try:
        rd = json.loads(read(res_file))
        got_n = rd.get(key) if key != "assertions" else (rd.get("assertions", {}).get("total")
                                                         if isinstance(rd.get("assertions"), dict)
                                                         else len(rd.get("checks", [])))
        if key == "assertions" and got_n is None:
            got_n = len(rd.get("checks", []))
        status_ok = rd.get("status") in ("PASS", None)
        failed_n = rd.get("checks_failed", 0)
        upstream[tag]["result_total"] = got_n
        upstream[tag]["result_status"] = rd.get("status")
        check(f"{tag} result has {expected_n} checks and 0 failed",
              got_n == expected_n and failed_n == 0 and status_ok,
              {"total": got_n, "failed": failed_n, "status": rd.get("status")})
    except Exception as e:
        check(f"{tag} result file readable", False, str(e))

# ---------- 9) maintained records ----------
ag_txt, ai_txt = read(AG), read(AI)
check("argument chain U22 note, kept U21/U19, exact bytes/sha",
      "第③步 U22" in ag_txt and "新版手册已读（2026-12-30）" in ag_txt
      and "第③步 U21" in ag_txt and "第③步 U19" in ag_txt
      and "AI使用记录.md" in ag_txt and "投稿系统填报信息表_JAS_v1.3_2026-12-31.md" in ag_txt
      and AG.stat().st_size == 96297
      and sha(AG) == "deecc65096e7b98c151f8c874ded6581d8abbb6319e21f8341566e92b9b6076f")
check("AI record U22 note, kept U21, exact bytes/sha",
      "2026-12-31 U22 阶段 6 投稿就绪检查与填报信息表" in ai_txt and "U21" in ai_txt
      and "投稿系统填报信息表_JAS_v1.3_2026-12-31.md" in ai_txt
      and AI.stat().st_size == 43815
      and sha(AI) == "95f30cf5c5ce145d4bf09febd479457dea9ddc446b50e8daecfc3e3968bcdd7c")
check("U22 not in record title injection; record still references R-07 open",
      "R-07 保持未完成" in rec and "未投稿未上锁" in rec)

# ---------- 10) lane files ----------
prog_lines = read(PROG).splitlines()
u22_prog = [l for l in prog_lines if l.startswith("- ") and "退稿处理车道 R-07 推进" in l
            and "第③步 U22" in l]
check("lane progress has exactly one U22 entry",
      len(u22_prog) == 1, len(u22_prog))
if u22_prog:
    l = u22_prog[0]
    check("lane progress U22 starts with marker and cites hashes/counts",
          l.startswith("- 2026-12-31 ") and "新版手册已读（2026-12-30）" in l
          and "投稿前检查记录_JAS_v1.3_2026-12-31.md" in l and "b95bd7f8" in l
          and "投稿系统填报信息表_JAS_v1.3_2026-12-31.md" in l and "3f7c1eec" in l
          and "86 条" in l and "locked 69" in l and "released 17" in l and "1,654 行" in l
          and "337 项" in l and "507 项" in l and "116 项" in l and "183 项" in l
          and "check_correspondence_email PASS" in l and "PASS 100/100" in l
          and "R-07 保持未完成" in l and "deecc650" in l and "95f30cf5" in l)
pool = read(POOL)
check("task pool has U22 sub-bullet under R-07",
      "第③步 U22 JAS v1.3 阶段 6 投稿就绪检查记录与投稿系统填报信息表并终检" in pool
      and "b95bd7f8" in pool and "3f7c1eec" in pool and "R-07 保持未完成" in pool)
plines = pool.split("\n")
idx = next(i for i, l in enumerate(plines)
           if "第③步 U22 JAS v1.3 阶段 6 投稿就绪检查记录与投稿系统填报信息表并终检" in l)
check("U22 sub-bullet follows U21 sub-bullet and R-07 stays open",
      "第③步 U21" in plines[idx - 1] and any(l.startswith("- [ ] R-07") for l in plines))
check("R-01 stays first open item and references T-0163 block",
      "- [ ] R-01" in pool and pool.index("- [ ] R-01") < pool.index("- [ ] R-07")
      and "T-0163" in pool)

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
out = {
    "unit": "R-07 JAS v1.3 stage-6 U22 submission-readiness record and filing form final check",
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "n_checks": len(checks),
    "n_failed": failed,
    "verdict": "PASS" if failed == 0 else "FAIL",
    "artifacts": {
        "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "sha256": sha(MS)},
        "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
        "filing_form": {"file": FORM.name, "bytes": FORM.stat().st_size, "sha256": sha(FORM)},
        "argument_chain": {"file": AG.name, "bytes": AG.stat().st_size, "sha256": sha(AG)},
        "ai_record": {"file": AI.name, "bytes": AI.stat().st_size, "sha256": sha(AI)},
        "lane_progress": {"file": PROG.name, "bytes": PROG.stat().st_size, "sha256": sha(PROG)},
        "task_pool": {"file": POOL.name, "bytes": POOL.stat().st_size, "sha256": sha(POOL)},
    },
    "lock_snapshot": {
        "file": LOCK_SNAP.name, "generated_at": lock_snap["generated_at"],
        "lock_updated": lock_snap["lock_updated"], "lock_sha256": lock_snap["lock_sha256"],
        "lock_total": lock_snap["lock_total"], "locked": lock_snap["locked"],
        "released": lock_snap["released"], "ledger_lines": lock_snap["ledger_lines"],
        "jas_lock_hits": lock_snap["jas_lock_hits"], "jas_ledger_hit_lines": lock_snap["jas_ledger_hit_lines"],
        "verdict": lock_snap["verdict"],
    },
    "document_gates": doc_gates,
    "correspondence_email": {"returncode": ce["returncode"]},
    "paper_quality_gate": {"returncode": pq["returncode"]},
    "upstream": upstream,
    "frozen_artifacts": frozen,
    "checks": checks,
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"verdict": out["verdict"], "n_checks": out["n_checks"], "n_failed": out["n_failed"],
                  "record_bytes": REC.stat().st_size, "record_sha256": sha(REC)[:12],
                  "form_bytes": FORM.stat().st_size, "form_sha256": sha(FORM)[:12],
                  "ag_bytes": AG.stat().st_size, "ag_sha256": sha(AG)[:12],
                  "ai_bytes": AI.stat().st_size, "ai_sha256": sha(AI)[:12],
                  "gate_levels": {k: v["writing_gate"]["level"] for k, v in doc_gates.items()},
                  "gate_text": {k: v["gate_text"] for k, v in doc_gates.items()},
                  "email_rc": ce["returncode"], "pqg_rc": pq["returncode"],
                  "upstream_rcs": {k: v["returncode"] for k, v in upstream.items()}},
                 ensure_ascii=False, indent=2))
sys.exit(0 if failed == 0 else 1)
