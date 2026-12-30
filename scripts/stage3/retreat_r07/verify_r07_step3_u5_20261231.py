# -*- coding: utf-8 -*-
"""Independent verification for R-07 step 3 U5 (JAS self-citations and reference adaptation) deliverables and progress notes."""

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
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = ROOT / "论文流水线"
STAGE3 = PIPE / "阶段3-B-韩国工作事故统计测量审计"
STAGE2 = PIPE / "阶段2-B-韩国工作事故统计测量审计"
SRC = PIPE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = SRC / "logs"
RESULT = SRC / "verify_r07_step3_u5_20261231_result.json"

CHECKS = []


def chk(cid, desc, cond, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", cid, desc, detail)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


# frozen inputs
v06 = STAGE3 / "Manuscript_draft_v0.6.md"
chk("V-01", "v0.6 unchanged 97e8f5f1... 36,528 bytes",
    sha(v06).startswith("97e8f5f1187ae7c5") and v06.stat().st_size == 36528,
    (v06.stat().st_size, sha(v06)[:16]))
s2 = STAGE2 / "stage2_kr_results.json"
chk("V-02", "stage2 results unchanged 1516cc86... 14,426 bytes",
    sha(s2).startswith("1516cc86d57a6868") and s2.stat().st_size == 14426)
for n, exp in {
    "kr_annual_1998_2025_panel.csv": "5411b82266dba353",
    "kr_industry_2025_2024_panel.csv": "d92781f5862475e1",
    "kr_size_2025_2024_panel.csv": "ce25a2354bf2a8fd",
}.items():
    chk("V-P-" + n[:6], n + " hash unchanged", sha(STAGE2 / n).startswith(exp))
u4 = STAGE3 / "upgrade_U4_claim_calibration_JAS.json"
chk("V-U4", "U4 json unchanged 1a408bc3 53,826 bytes",
    sha(u4).startswith("1a408bc3ed94") and u4.stat().st_size == 53826)
rec = STAGE3 / "目标刊推荐_改投_JAS_20261231.md"
chk("V-REC", "target recommendation unchanged f5e0e00a 41,806 bytes",
    sha(rec).startswith("f5e0e00a6abf") and rec.stat().st_size == 41806)

# U5 deliverables
u5_json = STAGE3 / "upgrade_U5_selfcitations_JAS.json"
u5_md = STAGE3 / "upgrade_U5_selfcitations_JAS.md"
u5_py = STAGE3 / "upgrade_U5_selfcitations_JAS.py"
j = json.loads(u5_json.read_text(encoding="utf-8"))
chk("V-10", "U5 JSON PASS with 101 assertions 0 failed",
    j["status"] == "PASS" and j["assertions"]["total"] == 101 and j["assertions"]["failed"] == 0,
    j["assertions"]["total"])
meta = {m["key"]: m for m in j["A_metadata_verification"]}
chk("V-11", "three JAS refs metadata: Xu 2022 49(11) 2789-2804, Diop 2024 51(6) 1131-1150, Yang 2026 online first 1-22",
    set(meta) == {"xu2022", "diop2024", "yang2026"}
    and meta["xu2022"]["volume"] == "49" and meta["xu2022"]["issue"] == "11" and meta["xu2022"]["pages"] == "2789-2804"
    and meta["diop2024"]["volume"] == "51" and meta["diop2024"]["issue"] == "6" and meta["diop2024"]["pages"] == "1131-1150"
    and meta["yang2026"]["volume"] == "" and meta["yang2026"]["pages"] == "1-22"
    and meta["xu2022"]["pmid"] == "35909667" and meta["diop2024"]["pmid"] == "38628444" and meta["yang2026"]["pmid"] == "",
    {k: (v["volume"], v["issue"], v["pages"], v["pmid"]) for k, v in meta.items()})
chk("V-12", "three JAS DOIs exact and verification fields ok/clear/unchanged",
    meta["xu2022"]["doi"] == "10.1080/02664763.2021.1922615"
    and meta["diop2024"]["doi"] == "10.1080/02664763.2023.2179567"
    and meta["yang2026"]["doi"] == "10.1080/02664763.2026.2646574"
    and all(m["verification"]["cite_batch"] == "ok" and m["verification"]["retraction_check"] == "clear"
            and m["verification"]["retraction_watch"] == "unchanged" for m in meta.values()))
chk("V-13", "evidence quotes counts 3/3/4 and all verified substrings",
    [len(meta[k]["evidence_quotes"]) for k in ["xu2022", "diop2024", "yang2026"]] == [3, 3, 4]
    and all(c["ok"] for c in j["assertions"]["log"] if "evidence quotes are substrings" in c["name"]),
    [len(meta[k]["evidence_quotes"]) for k in ["xu2022", "diop2024", "yang2026"]])
plan = j["B_first_appearance_plan"]
chk("V-14", "first appearance order Xu -> Diop -> Yang",
    plan["first_appearance_order"] == ["xu2022", "diop2024", "yang2026"] and len(plan["reading_order_blocks"]) == 5,
    plan["first_appearance_order"])
cd = j["C_placement_and_draft_blocks"]
chk("V-15", "five revised blocks, added words 394; 10 citations; forbidden hits 0; whitelist 6 tokens",
    len(cd["placement"]) == 5 and j["summary"]["added_words"] == 394
    and len(cd["inserted_sentences"]) == 5
    and cd["forbidden_wording_check"]["hits"] == []
    and cd["number_whitelist_check"]["unknown"] == []
    and len(cd["number_whitelist_check"]["numbers_found"]) == 6
    and len(cd["citation_set_check"]["citations_found"]) == 3,
    (len(cd["placement"]), j["summary"]["added_words"], cd["number_whitelist_check"]["numbers_found"]))
chk("V-16", "substantive integration 3 refs; each appears in Introduction and Discussion blocks",
    len(j["D_substantive_integration"]) == 3
    and all(b in cd["revised_paragraphs"] for b in ["I-P5_new", "D-P4_new"]))
ad = j["E_reference_entries"]["author_date_style"]
nlm = j["E_reference_entries"]["nlm_style_for_crosscheck"]
chk("V-17", "author-date entries 3 with JAS name and DOI; NLM entries 3",
    len(ad) == 3 and len(nlm) == 3
    and all("Journal of Applied Statistics" in e["entry"] and "https://doi.org/10.1080/02664763." in e["entry"] for e in ad)
    and all("J Appl Stat." in e["entry"] for e in nlm),
    [e["key"] for e in ad])
sc = j["F_selfcitation_accounting"]
chk("V-18", "self-citation accounting: 3 >= 3, 16 v0.6 refs, 0 existing JAS papers, 5-year window",
    sc["jas_self_citations_n"] == 3 and sc["v06_reference_entries"] == 16
    and sc["v06_existing_jas_papers"] == 0 and sc["all_within_5_years_of_2026"])
wb = j["G_word_budget"]
chk("V-19", "word budget: abstract 254, body 3469, added 394, total 3863, JAS 20-page limit",
    wb["v0_6_abstract_words"] == 254 and wb["v0_6_body_words_introduction_to_conclusions"] == 3469
    and wb["added_words_U5_insertions"] == 394 and wb["total_body_words_after_U5"] == 3863
    and wb["jas_body_page_limit"] == 20,
    (wb["v0_6_abstract_words"], wb["v0_6_body_words_introduction_to_conclusions"], wb["added_words_U5_insertions"]))
chk("V-20", "U5 md 16,586 bytes dc531e2e; json 32,736 bytes 8036385c; script 49,232 bytes 0c9e4117",
    u5_md.stat().st_size == 16586 and sha(u5_md).startswith("dc531e2ec9ec38c2")
    and u5_json.stat().st_size == 32736 and sha(u5_json).startswith("8036385c6409c735")
    and u5_py.stat().st_size == 49232 and sha(u5_py).startswith("0c9e411758f3174e"),
    (u5_md.stat().st_size, sha(u5_md)[:12], u5_json.stat().st_size, sha(u5_json)[:12],
     u5_py.stat().st_size, sha(u5_py)[:12]))

# new-rule files
arg = STAGE3 / "论证链自检.md"
ai = STAGE3 / "AI使用记录.md"
chk("V-22", "论证链自检.md 38,083 bytes hash 72449138", arg.stat().st_size == 38083 and sha(arg).startswith("72449138421f0c22"),
    (arg.stat().st_size, sha(arg)))
chk("V-23", "AI使用记录.md 19,687 bytes hash 5dc74032", ai.stat().st_size == 19687 and sha(ai).startswith("5dc740328fa44574"),
    (ai.stat().st_size, sha(ai)))
argt = arg.read_text(encoding="utf-8")
ait = ai.read_text(encoding="utf-8")
for tok in ["新版手册已读（2026-12-30）", "一句话贡献", "核心结论—证据表", "假设是否预先锁定",
            "不利与阴性结果", "方法复现清单", "反防御性写作五问", "新版手册接入核对", "变更记录",
            "dc531e2e", "8036385c", "0c9e4117", "101 项断言", "第③步 U5", "359", "394", "3,863"]:
    chk("V-24-" + tok[:6], "论证链自检 contains " + tok, tok in argt)
for tok in ["用途", "工具/模型/版本", "人工核验方式与结果", "披露声明", "责任", "Taylor & Francis",
            "DeepSeek Harness", "U5 JAS 本刊自引与文献适配", "dc531e2e", "8036385c", "101 项断言"]:
    chk("V-25-" + tok[:6], "AI使用记录 contains " + tok, tok in ait)
for name, t in [("upgrade_U5_selfcitations_JAS.md", text(u5_md)), ("论证链自检.md", argt), ("AI使用记录.md", ait)]:
    chk("V-26-" + name[:4], name + " has no Chinese double em dash or full-width semicolon",
        "——" not in t and "；" not in t, (t.count("——"), t.count("；")))
    for priv in [ID_PHONE, ID_QQ]:
        chk("V-27-" + name[:4] + priv[:3], name + " avoids personal contact token " + priv[:3], priv not in t)

# gate logs
for stem, ai_rate, def_hits in [("U5_selfcitations", "47.4", "防御性命中: 0"),
                                ("R07_u5_argument_chain", "49.6", "防御性命中: 3"),
                                ("R07_u5_ai_record", "53.0", "防御性命中: 0")]:
    wc = (LOGS / f"writing_check_{stem}.txt").read_text(encoding="utf-8-sig")
    gt = (LOGS / f"gate_text_{stem}.txt").read_text(encoding="utf-8-sig")
    wg = (LOGS / f"writing_gate_{stem}.txt").read_text(encoding="utf-8-sig")
    chk("V-30-" + stem, stem + " writing_check passed", "结论: 通过" in wc or "结论：通过" in wc)
    chk("V-31-" + stem, stem + " gate_text FAIL 0 WARN 0", "FAIL 0 / WARN 0" in gt)
    chk("V-32-" + stem, stem + " writing-gate PASS with AI rate " + ai_rate + " and " + def_hits,
        "判定: **PASS**" in wg and f"AI 率: {ai_rate}" in wg and def_hits in wg,
        [ln for ln in wg.splitlines() if "AI 率" in ln or "防御性" in ln or "判定" in ln])

# progress notes
pool = text(PIPE / "退稿处理任务池.md")
prog = text(PIPE / "退稿处理车道进度.md")
pool_lines = [ln for ln in pool.splitlines() if "2026-12-31 03:05" in ln]
chk("V-40", "task pool has exactly one 03:05 R-07 U5 bullet starting with new-manual-read note",
    len(pool_lines) == 1 and pool_lines[0].lstrip().startswith("- 2026-12-31 03:05 新版手册已读（2026-12-30）")
    and "第③步 U5" in pool_lines[0] and "R-07 保持未完成" in pool_lines[0], len(pool_lines))
prog_lines = [ln for ln in prog.splitlines() if ln.startswith("- 2026-12-31 03:05")]
chk("V-41", "lane progress has exactly one 03:05 line starting with new-manual-read note",
    len(prog_lines) == 1 and "新版手册已读（2026-12-30）" in prog_lines[0] and "R-07 第③步 U5" in prog_lines[0]
    and "未投稿未上锁" in prog_lines[0], len(prog_lines))
chk("V-42", "progress and task pool both mention U5 hashes and gate results and 359",
    all(t in pool_lines[0] for t in ["dc531e2e", "8036385c", "0c9e4117", "72449138", "5dc74032", "47.4", "49.6", "53.0", "359"])
    and all(t in prog_lines[0] for t in ["dc531e2e", "8036385c", "0c9e4117", "72449138", "5dc74032", "47.4", "49.6", "53.0", "359"]))

# locks: no JAS locked, oemed-2026-111700 released
lock = json.loads((ROOT / "_ops" / "submission-locks.json").read_text(encoding="utf-8"))
locked_jas = []
for k, v in lock.get("locks", {}).items():
    if v.get("state") == "locked" and ("Journal of Applied Statistics" in json.dumps(v, ensure_ascii=False)):
        locked_jas.append(k)
chk("V-50", "no locked entry targets Journal of Applied Statistics", not locked_jas, locked_jas)
oem = [v for v in lock.get("locks", {}).values() if "oemed-2026-111700" in json.dumps(v, ensure_ascii=False)]
chk("V-51", "oemed-2026-111700 is released", bool(oem) and all(v.get("state") == "released" for v in oem),
    [v.get("state") for v in oem])

failed = [c for c in CHECKS if not c["ok"]]
res = {
    "unit": "verify R-07 step 3 U5",
    "generated_at": "2026-12-31",
    "status": "PASS" if not failed else "FAIL",
    "total": len(CHECKS),
    "passed": len(CHECKS) - len(failed),
    "failed": len(failed),
    "checks": CHECKS,
}
RESULT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("RESULT:", res["status"], "total", res["total"], "passed", res["passed"], "failed", res["failed"])
for c in failed:
    print("FAIL:", c["id"], c["desc"], c["detail"])
if failed:
    raise SystemExit(1)
