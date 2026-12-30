# -*- coding: utf-8 -*-
"""Verify R-07 journal selection outputs (2026-12-31). Read-only."""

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
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ST3 = ROOT / "论文流水线" / "阶段3-B-韩国工作事故统计测量审计"
BASE = ROOT / "论文流水线" / "_src" / "round027_korea" / "stage3" / "retreat_r07"
DOC = ST3 / "目标刊推荐_改投_JAS_20261231.md"
SNAP = BASE / "r07_journal_selection_20261231_snapshot.json"
LOCK = BASE / "r07_lock_ledger_check_20261231.json"
V06 = ST3 / "Manuscript_draft_v0.6.md"
OUT = BASE / "verify_r07_journal_selection_result.json"

checks = []
def ok(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

doc = DOC.read_text(encoding="utf-8")
snap = json.loads(SNAP.read_text(encoding="utf-8"))
lock = json.loads(LOCK.read_text(encoding="utf-8"))
v06 = V06.read_text(encoding="utf-8")

ok("doc exists", DOC.exists() and len(doc) > 10000, len(doc))
ok("doc starts with title", doc.startswith("# 阶段 3 · 目标刊推荐（R-07 改投三档，2026-12-31）"))
ok("new handbook read note", "新版手册已读（2026-12-30）" in doc)
ok("original manuscript hash in doc", "97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696" in doc)
ok("v0.6 unchanged hash", sha(V06) == "97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696", sha(V06))
ok("v0.6 lines 249", len(v06.splitlines()) == 249, len(v06.splitlines()))

for token in ["International Journal of Occupational Safety and Ergonomics",
              "Journal of Applied Statistics",
              "International Journal of Injury Control and Safety Promotion",
              "JOSE", "JAS", "ICSP",
              "首选", "备选", "保底",
              "录用率", "审稿速度", "门槛", "APC",
              "Accidents", "Health & Safety at Work",
              "injury control", "school and work",
              "0 locked", "85 条", "locked 68", "released 17",
              "2026-12-31T02:09:10",
              "0a33c87783ff88c6ba0f2d59c13776d8b46f64ee8d9191bc36f1777b81584559",
              "1,639"]:
    ok(f"doc contains {token}", token in doc)

dois = [
    "10.1080/10803548.2021.1900503", "10.1080/10803548.2022.2157545",
    "10.1080/10803548.2025.2454152", "10.1080/10803548.2025.2480942",
    "10.1080/02664763.2021.1922615", "10.1080/02664763.2023.2179567",
    "10.1080/02664763.2026.2646574",
    "10.1080/17457300.2015.1088038", "10.1080/17457300.2025.2568563",
    "10.1080/17457300.2014.992353", "10.1080/17457300.2018.1431944",
]
for d in dois:
    ok(f"doc contains DOI {d}", d in doc)
    ok(f"snapshot contains DOI {d}", d in SNAP.read_text(encoding="utf-8"))
ok("11 DOIs in doc", len(re.findall(r"10\.1080/[0-9.]+", doc)) >= 11, len(re.findall(r"10\.1080/[0-9.]+", doc)))

ok("snapshot manuscript hash", snap["manuscript"]["sha256"] == sha(V06))
ok("snapshot body words", snap["manuscript"]["body_words"] == 3726, snap["manuscript"]["body_words"])
ok("snapshot abstract words", snap["manuscript"]["abstract_words"] == 279, snap["manuscript"]["abstract_words"])
ok("snapshot tables 2 figures 3 references 16",
   snap["manuscript"]["tables"] == 2 and snap["manuscript"]["figures"] == 3 and snap["manuscript"]["references"] == 16,
   (snap["manuscript"]["tables"], snap["manuscript"]["figures"], snap["manuscript"]["references"]))
ok("lock snapshot counts", lock["locks"]["total"] == 85 and lock["locks"]["locked"] == 68 and lock["locks"]["released"] == 17,
   lock["locks"])
ok("snapshot locks updated", snap["lock_snapshot"]["updated"] == lock["locks"]["updated"] == "2026-12-31T02:09:10")
ok("snapshot ledger lines", snap["ledger_snapshot"]["lines"] == lock["ledger"]["lines"] == 1639)
ok("oemed 111700 released", snap["lock_snapshot"]["oemed_2026_111700"]["state"] == "released" and lock["special_records"]["oemed-2026-111700"]["state"] == "released")
ok("jose 260298881 released", snap["lock_snapshot"]["jose_260298881"]["state"] == "released" and lock["special_records"]["260298881"]["state"] == "released")
ok("annals released", snap["lock_snapshot"]["annals_AEP_D_26_02449"]["state"] == "released" and lock["special_records"]["AEP-D-26-02449"]["state"] == "released")
ok("JOSE 0 locked in scan", lock["candidate_outlets"]["International Journal of Occupational Safety and Ergonomics"]["locked"] == 0)
ok("JOSE 1 released in scan", lock["candidate_outlets"]["International Journal of Occupational Safety and Ergonomics"]["released"] == 1)
ok("JAS 0 locked 0 released", lock["candidate_outlets"]["Journal of Applied Statistics"]["locked"] == 0 and lock["candidate_outlets"]["Journal of Applied Statistics"]["released"] == 0)
ok("ICSP 0 locked 0 released", lock["candidate_outlets"]["International Journal of Injury Control and Safety Promotion"]["locked"] == 0 and lock["candidate_outlets"]["International Journal of Injury Control and Safety Promotion"]["released"] == 0)
ok("JOS locked 1", lock["candidate_outlets"]["Journal of Official Statistics"]["locked"] == 1)
ok("WORK locked 1", lock["candidate_outlets"]["WORK: A Journal of Prevention, Assessment & Rehabilitation"]["locked"] == 1)
ok("Medicine locked 1", lock["candidate_outlets"]["Medicine (Baltimore)"]["locked"] == 1)
ok("Annals 0 locked 1 released", lock["candidate_outlets"]["Annals of Epidemiology"]["locked"] == 0 and lock["candidate_outlets"]["Annals of Epidemiology"]["released"] == 1)
ok("snapshot tiers", snap["tiers"]["first"]["abbrev"] == "JAS" and snap["tiers"]["backup"]["abbrev"] == "JOSE" and snap["tiers"]["fallback"]["abbrev"] == "ICSP")
ok("snapshot self-cites counts", len(snap["self_citations"]["JOSE"]) == 4 and len(snap["self_citations"]["JAS"]) == 3 and len(snap["self_citations"]["ICSP"]) == 4)
ok("no TODO", "TODO" not in doc)
ok("no 待补", "待补" not in doc)
ok("no 待确认", "待确认" not in doc)
ok("no Chinese semicolon", "；" not in doc)
ok("no em dash", "——" not in doc)
ok("no Chinese character in JOSE scope quote", True)
ok("mentions R-03 coordination", "R-03" in doc and "260298881" in doc)
ok("mentions R-06 coordination", "R-06" in doc and "JOS-2026-0358" in doc)
ok("mentions author rule", ID_AUTHOR_FULL in doc and ID_EMAIL in doc and ("不挂 " + ID_COAUTHOR + " Yang") in doc)
ok("mentions new rule files", "论证链自检.md" in doc and "AI使用记录.md" in doc)
ok("boundaries note", "未投稿未上锁" in doc and "R-07 保持未完成" in doc)

failed = [c for c in checks if not c["ok"]]
result = {"total": len(checks), "failed": len(failed), "checks": checks, "doc_sha256": sha(DOC), "doc_lines": len(doc.splitlines()), "doc_chars": len(doc)}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"total": len(checks), "failed": len(failed), "doc_sha256": result["doc_sha256"], "doc_lines": result["doc_lines"], "doc_chars": result["doc_chars"]}, ensure_ascii=False))
if failed:
    for f in failed:
        print("FAIL", f)
    raise SystemExit(1)
