# -*- coding: utf-8 -*-
"""Gate C mechanical check + writing-gate + paper_quality_gate verification
for R-07 Journal of Applied Statistics v1.3 (2026-12-31).

Covers:
  - frozen SHA-256 of v1.3 deliverables (manuscript, STROBE v1.3, supplementary S1-S6 v1.3,
    Gate A proof docx/pdf, numbers v1.3, Gate A record v1.3, Gate B record v1.2,
    innovation assessment, target-journal recommendation, retreat record R-07,
    Gate C record, 论证链自检.md, AI使用记录.md)
  - prior frozen versions unchanged (v1.2, v1.1, v1, v0.6)
  - gate_text logs: 12 files FAIL 0 / WARN 0
  - writing-gate logs: 9 files PASS with no blocking, 3 files PASS_WITH_WARN with no blocking
  - writing_check logs: 11 markdown files pass (破折号 0 / 分号 0 / 省略号 0)
  - Gate C record self-gate logs pass
  - updated new-rule records gate logs pass
  - paper_quality_gate PASS 100/100 dated 2026-12-31 04:52
  - manuscript structure: 319 lines / 54,611 chars / 54,934 bytes, abstract 182 words,
    keywords 6, body 5,562, 4 tables + 3 figures, 20 references incl. 3 JAS self-citations,
    S1-S6 cited, single-author statements, no identity tokens or Chinese characters
  - linked verifications: check_en_v1_3 337 / numbers 507 / build_u16 115 / Gate A 116 /
    Gate B v1.2 3 vendors
  - new-rule files updated (Gate C status present)
Writes check_gateC_en_v1_3_JAS_result.json.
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

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
R07 = ROOT / "_src" / "round027_korea" / "stage3" / "retreat_r07"
LOGS = R07 / "logs"
OUT = R07 / "check_gateC_en_v1_3_JAS_result.json"

checks = []


def ck(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)[:400]})


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


EXPECT = {
    "Manuscript_en_v1_3_JAS.md": ("6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c", 54934),
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md": ("ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b", 27989),
    "STROBE_checklist_en_v1_3_JAS.md": ("89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc", 15530),
    "GateA_proof_Manuscript_en_v1_3_JAS.docx": ("f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037", 1693289),
    "GateA_proof_Manuscript_en_v1_3_JAS.pdf": ("b86687fad837eed9ac3f44714865413491ce990e678e6357679b630bc7689701", 819278),
    "数字对账_en_v1.3_JAS_2026-12-31.md": ("78dc26d0334f7cfd965f03127bda16b1370d72ea87b2a957eb0effac70ef394b", 7628),
    "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md": ("1af36e13d77e48661a1f1f417ec59cb8ad142d21632266569e53a277911ad404", 8056),
    "对抗自审_JAS_v1.2_20261231.md": ("bc87cb0727885a579cf31e2dcf8ab91e04c548ba3a37ccedf405e078d4a09e91", 14309),
    "创新性评估.md": ("4e13af364cea8c0a1ec6aa0b12c8a0fb7c85cd69f85aebb35f6dbfa0d778a30b", 22626),
    "目标刊推荐_改投_JAS_20261231.md": ("f5e0e00a6abfdde5f25de53c108bbc145133f60014511938c896e0c15cd27beb", 41806),
    "退稿处理记录_R-07_20261231.md": ("f47281a86b67a5bb9c3e8074d8e68738cef412aa6da589ff4fdc6a2bb1e79a7c", 7459),
    "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md": ("bf56704a6f8e867c15cdfbe183e9a06b946ac2638c39982fedb8afa4c6a0e53f", 8655),
    "论证链自检.md": ("c31166ac53a30da27144cd6cd2800c8aabfec893504ae540e56e5e5de48ed2e5", 89055),
    "AI使用记录.md": ("ffe1beb79b51291c6cb04133b81fef0b8de397041ae074e9ae827b2384137864", 40974),
}

FROZEN_PRIOR = {
    "Manuscript_en_v1_2_JAS.md": ("1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6", 54620),
    "Manuscript_en_v1_1_JAS.md": ("aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82", 54407),
    "Manuscript_en_v1_JAS.md": ("40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea", 65033),
    "Manuscript_draft_v0.6.md": ("97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696", 36528),
    "STROBE_checklist_en_v1_2_JAS.md": ("c0f4d0c9d96ac37d5ffb59563492a2d401f3b61fccaa504b67abc0db221d7cb0", 15530),
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md": ("415ead9ae746e955c50536d5113ede8e9afb44b29a5217fe58370f8a6e629c97", 27989),
    "GateA_proof_Manuscript_en_v1_2_JAS.docx": ("8d8f81bce4225b51b8ea5ee91d9411614829876034b07af45b843fc145c64b85", 1693210),
}

for name, (h, sz) in EXPECT.items():
    p = D3 / name
    ck("H:" + name, "SHA-256 and bytes match frozen v1.3 value",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

for name, (h, sz) in FROZEN_PRIOR.items():
    p = D3 / name
    ok = p.exists() and p.stat().st_size == sz and sha(p).startswith(h[:16])
    ck("FP:" + name, "prior frozen version unchanged",
       ok, f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

SHORT = {
    "Manuscript_en_v1_3_JAS.md": "manuscript",
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md": "supplementary",
    "STROBE_checklist_en_v1_3_JAS.md": "strobe",
    "GateA_proof_Manuscript_en_v1_3_JAS.docx": "gateA_docx",
    "数字对账_en_v1.3_JAS_2026-12-31.md": "numbers",
    "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md": "gateA_record",
    "对抗自审_JAS_v1.2_20261231.md": "gateB_record",
    "创新性评估.md": "innovation",
    "目标刊推荐_改投_JAS_20261231.md": "journal_rec",
    "退稿处理记录_R-07_20261231.md": "retreat_record",
    "论证链自检.md": "argument_chain",
    "AI使用记录.md": "ai_record",
}

# gate_text: all 12 FAIL 0 / WARN 0
for name, key in SHORT.items():
    p = LOGS / f"gate_text_gateC_v1.3_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("GT:" + key, "gate_text FAIL 0 / WARN 0 and deliverable",
       "FAIL 0 / WARN 0" in t and "结论：可交付" in t, t[-100:])

# writing-gate: 9 PASS, 3 PASS_WITH_WARN, no blocking
WG_EXPECT_PASS = [
    ("manuscript", "25.6"),
    ("gateA_docx", "20.1"),
    ("numbers", "51.8"),
    ("gateA_record", "57.2"),
    ("gateB_record", "52.3"),
    ("innovation", "45.4"),
    ("journal_rec", "54.3"),
    ("retreat_record", "53.9"),
    ("ai_record", "52.9"),
]
for key, ai in WG_EXPECT_PASS:
    p = LOGS / f"writing_gate_gateC_v1.3_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WG:" + key, f"writing-gate PASS / AI rate {ai} low / AI 腔 0",
       "判定: **PASS**" in t and f"AI 率: {ai}（low）" in t and "AI 腔命中: 0" in t, t[:300])

WG_EXPECT_WARN = [
    ("supplementary", "65.3（medium）"),
    ("strobe", "60.7（low）"),
    ("argument_chain", "50.2（low）"),
]
for key, ai in WG_EXPECT_WARN:
    p = LOGS / f"writing_gate_gateC_v1.3_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WGw:" + key, f"writing-gate PASS_WITH_WARN / AI rate {ai} / no blocking",
       "判定: **PASS_WITH_WARN**" in t and f"AI 率: {ai}" in t and "AI 腔命中: 0" in t
       and "## 阻断项" not in t, t[:300])
tac = (LOGS / "writing_gate_gateC_v1.3_argument_chain.txt").read_text(encoding="utf-8")
ck("WGw:argument_chain_warn_count", "argument_chain has 5 limitation_marker warnings (non-blocking)",
   len([l for l in tac.splitlines() if "[limitation_marker]" in l]) == 5,
   len([l for l in tac.splitlines() if "[limitation_marker]" in l]))
tsup = (LOGS / "writing_gate_gateC_v1.3_supplementary.txt").read_text(encoding="utf-8")
tst = (LOGS / "writing_gate_gateC_v1.3_strobe.txt").read_text(encoding="utf-8")
ck("WGw:ai_rate_warn_kind", "supplementary and strobe warnings are AI-rate warnings only",
   "AI 率 65.3 偏高" in tsup and "AI 率 60.7 偏高" in tst)

# writing_check: 11 markdown files pass with 破折号 0 / 分号 0 / 省略号 0
WC_KEYS = [k for n, k in SHORT.items() if n.endswith(".md")]
for key in WC_KEYS:
    p = LOGS / f"writing_check_gateC_v1.3_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WC:" + key, "writing_check pass, 破折号 0 / 分号 0 / 省略号 0",
       "结论: 通过" in t and "破折号: 0" in t and "分号: 0" in t and "省略号: 0" in t, t.strip()[-80:])
ck("WC:docx_na", "Gate A docx is binary and writing_check is not applicable",
   "UnicodeDecodeError" in (LOGS / "writing_check_gateC_v1.3_gateA_docx.txt").read_text(encoding="utf-8"))

# Gate C record self-gate
rt = (LOGS / "U18_gate_text_GateC_record_v1_3.txt").read_text(encoding="utf-8")
wc1 = (LOGS / "U18_writing_check_GateC_record_v1_3.txt").read_text(encoding="utf-8")
wg1 = (LOGS / "U18_writing_gate_GateC_record_v1_3.txt").read_text(encoding="utf-8")
ck("REC:gate_text", "Gate C record gate_text FAIL 0 / WARN 0", "FAIL 0 / WARN 0" in rt and "结论：可交付" in rt)
ck("REC:writing_check", "Gate C record writing_check pass", "结论: 通过" in wc1 and "破折号: 0" in wc1 and "分号: 0" in wc1)
ck("REC:writing_gate", "Gate C record writing-gate PASS_WITH_WARN, no blocking (AI 60.9 low)",
   "判定: **PASS_WITH_WARN**" in wg1 and "AI 率: 60.9（low）" in wg1 and "## 阻断项" not in wg1)

# updated new-rule records gate logs
for tag, fname in [("argument_chain", "U18_writing_check_argument_chain.txt"),
                   ("argument_chain", "U18_gate_text_argument_chain.txt"),
                   ("argument_chain", "U18_writing_gate_argument_chain.txt"),
                   ("AI_record", "U18_writing_check_AI_record.txt"),
                   ("AI_record", "U18_gate_text_AI_record.txt"),
                   ("AI_record", "U18_writing_gate_AI_record.txt")]:
    t = (LOGS / fname).read_text(encoding="utf-8")
    if "writing_check" in fname:
        ck("NW:" + tag + ":wc", "updated record writing_check pass", "结论: 通过" in t and "分号: 0" in t)
    elif "gate_text" in fname:
        ck("NW:" + tag + ":gt", "updated record gate_text FAIL 0 / WARN 0", "FAIL 0 / WARN 0" in t and "结论：可交付" in t)
    else:
        ck("NW:" + tag + ":wg", "updated record writing-gate PASS or PASS_WITH_WARN, no blocking",
           ("判定: **PASS**" in t or "判定: **PASS_WITH_WARN**" in t) and "## 阻断项" not in t)

# paper_quality_gate
pgt = (LOGS / "paper_quality_gate_v1.3.txt").read_text(encoding="utf-8")
ck("PQG:log", "paper_quality_gate PASS 100/100 (innovation 40, academic 30, quality 30)",
   "创新性：40/40" in pgt and "学术性：30/30" in pgt and "论文质量：30/30" in pgt
   and "总分：100/100" in pgt and "结论：PASS" in pgt)
qg = (D3 / "Quality_gate_report.md").read_text(encoding="utf-8")
ck("PQG:report", "Quality_gate_report.md PASS 100/100 dated 2026-12-31 04:52",
   "总分：100/100" in qg and "结论：PASS" in qg and "时间：2026-12-31 04:52" in qg)

# ---------------------------------------------------------------- structure
raw = (D3 / "Manuscript_en_v1_3_JAS.md").read_bytes()
doc = raw.decode("utf-8").replace("\r\n", "\n")

ck("S1", "319 lines, LF chars 54,611, bytes 54,934",
   len(doc.splitlines()) == 319 and len(doc) == 54611 and len(raw) == 54934,
   f"{len(doc.splitlines())}/{len(doc)}/{len(raw)}")

for sec in ["## Abstract", "## 1. Introduction", "## 2. Methods", "## 3. Results",
            "## 4. Discussion", "## 5. Conclusions", "## Declarations", "## References",
            "## Tables", "## Figure legends"]:
    ck("S-sec:" + sec.replace("## ", "")[:30], f"Section present once: {sec}", doc.count(sec) == 1, doc.count(sec))

ck("S-title", "Title names six measurement operators, South Korea and 1998-2025",
   doc.startswith("# Six measurement operators for auditing official statistics") and "South Korea" in doc.splitlines()[0]
   and "1998-2025" in doc.splitlines()[0])

m_ab = re.search(r"## Abstract\n\n(.*?)\n\nKeywords: ([^\n]+)", doc, re.S)
ab = m_ab.group(1).strip() if m_ab else ""
ck("S-abs", "Unstructured abstract 182 words, no structural headings or citations",
   m_ab is not None and len(ab.split()) == 182 and "\n" not in ab
   and "Objectives" not in ab and "et al." not in ab and "**" not in ab,
   len(ab.split()) if ab else None)
kw = [x.strip() for x in m_ab.group(2).split(";")] if m_ab else []
ck("S-kw", "Keywords count 6", len(kw) == 6, len(kw))

body = doc[doc.index("## 1. Introduction"):doc.index("## Declarations")]
ck("S-body", "Body 5,562 words", len(body.split()) == 5562, len(body.split()))
ck("S-title2concl", "Title to Conclusions 5,775 words", len(doc[:doc.index("## Declarations")].split()) == 5775,
   len(doc[:doc.index("## Declarations")].split()))

n_tables = len(re.findall(r"^### Table \d\.", doc, re.M))
n_figs = len(re.findall(r"^\*\*Figure \d\.\*\*", doc[doc.index("## Figure legends"):], re.M))
ck("S-display", "4 tables + 3 figures", n_tables == 4 and n_figs == 3, {"tables": n_tables, "figures": n_figs})

refs_block = doc[doc.index("## References"):doc.index("## Tables")]
ref_lines = [l.strip() for l in refs_block.splitlines() if l.strip() and not l.startswith("#")]
ck("S-refs", "20 author-year references", len(ref_lines) == 20, len(ref_lines))
jas_refs = [l for l in ref_lines if "*Journal of Applied Statistics*" in l]
ck("S-selfcite", "3 JAS self-citations (>=3 required) incl. Xu, Diop and Yang",
   len(jas_refs) == 3 and all(x in refs_block for x in ["Xu, H.", "Diop, M. L.", "Yang, Y."]), len(jas_refs))
ck("S-cited", "JAS self-citations substantively cited in body",
   all(x in body for x in ["Xu et al., 2022", "Diop and Kengne, 2024", "Yang et al., 2026"]))
ck("S-supp", "Supplementary Tables S1-S6 all present and cited in main text",
   all(re.search(rf"\bS{i}\b", doc) for i in range(1, 7)) and "S7" not in doc)

forbidden = [ID_AUTHOR_NAME, ID_COAUTHOR, ID_AUTHOR, ID_EMAIL_DOMAIN, "ORCID", ID_REPO_OWNER,
             "China University of Mining", "Xuzhou", "Key messages", "U1 to U3", "203 assertions"]
for tok in forbidden:
    ck("S-noid:" + tok[:16], f"Identity/old token absent: {tok}", tok not in doc)
ck("S-nozh", "No Chinese characters in manuscript", not re.search(r"[\u4e00-\u9fff]", doc))
ck("S-single", "Single-author statements present, co-author phrases absent",
   "**Authors' contributions** The author designed the study" in doc
   and "the authors are responsible" not in doc and "The first author" not in doc)
ck("S-causal", "Causal wording only in negated boundary statements (causal count 5)",
   doc.count("causal") == 5 and "causes " not in doc.lower() and "caused " not in doc.lower())
ck("S-ai", "AI use disclosure, contributions, data/code availability, funding, competing interests present",
   all(k in doc for k in ["**Use of artificial intelligence**", "**Authors' contributions**",
                          "**Data availability**", "**Code availability**",
                          "**Funding**", "**Competing interests**"]))
ck("S-nodash", "No em dash in manuscript", "\u2014" not in doc)
ck("S-nosemi", "No Chinese semicolon in manuscript", "\uff1b" not in doc)

# ---------------------------------------------------------------- linked verifications
vj = json.loads((R07 / "check_en_v1_3_JAS_result.json").read_text(encoding="utf-8"))
ck("L:check_en", "check_en_v1_3_JAS.py 337 checks 0 failed",
   vj["assertions"]["total"] == 337 and vj["assertions"]["failed"] == 0 and vj["status"] == "PASS")
nj = json.loads((R07 / "check_numbers_en_v1_3_JAS_result.json").read_text(encoding="utf-8"))
ck("L:numbers", "check_numbers_en_v1_3_JAS.py 507 checks 0 failed",
   nj["assertions"]["total"] == 507 and nj["assertions"]["failed"] == 0 and nj["status"] == "PASS")
bj = json.loads((R07 / "build_u16_strobe_supp_v1_3_result.json").read_text(encoding="utf-8"))
ck("L:strobe", "build_u16_strobe_supp_v1_3_JAS.py 115 checks 0 failed",
   bj["assertions"]["total"] == 115 and bj["assertions"]["failed"] == 0 and bj["status"] == "PASS")
aj = json.loads((R07 / "verify_gate_a_proof_korea_v1_3_JAS_result.json").read_text(encoding="utf-8"))
ck("L:gateA", "verify_gate_a_proof_korea_v1_3_JAS.py 116 checks 0 failed",
   aj.get("checks_total") == 116 and aj.get("checks_failed") == 0 and aj.get("all_pass") is True)
gm = json.loads((D3 / "gateB_kr_v1_2_JAS_meta.json").read_text(encoding="utf-8"))
ck("L:gateB", "Gate B v1.2 meta: 3 vendors ok and finish stop",
   all(gm[k]["ok"] is True and gm[k]["finish"] == "stop"
       for k in ("deepseek", "glm", "seed")),
   {k: (gm[k].get("ok"), gm[k].get("finish")) for k in ("deepseek", "glm", "seed")})

# ---------------------------------------------------------------- new-rule files
ac = (D3 / "论证链自检.md").read_text(encoding="utf-8")
ar = (D3 / "AI使用记录.md").read_text(encoding="utf-8")
ck("N1", "论证链自检.md records Gate C status and record filename",
   "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md" in ac and "第③步 U18" in ac
   and "paper_quality_gate PASS 100/100" in ac and "gate_text 12 件均 FAIL 0 与 WARN 0" in ac)
ck("N2", "AI使用记录.md records Gate C row and status",
   "2026-12-31 U18" in ar and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md" in ar
   and "paper_quality_gate PASS 100/100" in ar)
pool = (ROOT / "退稿处理任务池.md").read_text(encoding="utf-8")
prog = (ROOT / "退稿处理车道进度.md").read_text(encoding="utf-8")
ck("N3", "Task pool has U18 sub-bullet under R-07 after U17",
   "第③步 U18" in pool and "第③步 U17" in pool and pool.index("第③步 U17") < pool.index("第③步 U18"))
ck("N4", "Progress has U18 entry starting with 新版手册已读（2026-12-30）",
   re.search(r"- 2026-12-31 \d\d:\d\d ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进", prog) is not None
   and "第③步 U18" in prog and "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md" in prog)
ck("N5", "R-01 stays the first open item and R-07 stays open",
   "- [ ] R-01" in pool and "- [ ] R-07" in pool and pool.index("- [ ] R-01") < pool.index("- [ ] R-07"))

fails = [c for c in checks if c["status"] == "FAIL"]
res = {"checks_total": len(checks), "checks_failed": len(fails),
       "status": "PASS" if not fails else "FAIL", "checks": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "checks_failed": len(fails), "status": res["status"]},
                 ensure_ascii=False))
for f in fails:
    print("FAIL:", f["id"], f["claim"], f["detail"])
