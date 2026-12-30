# -*- coding: utf-8 -*-
"""Verification for R-07 step 3 U10: Newey-West HAC fix and cascade refresh (JAS standard)."""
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
OUT = SRC / "verify_r07_step3_u10_20261231_result.json"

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
ms = read(MS)
lines = ms.splitlines()

chk("V-01", "v0.6 unchanged 97e8f5f1 36,528 bytes",
    sha(V06).startswith("97e8f5f1") and V06.stat().st_size == 36528)
chk("V-02", "stage2 results unchanged 1516cc86 14,426 bytes",
    sha(S2J).startswith("1516cc86") and S2J.stat().st_size == 14426)
chk("V-03", "manuscript 319 lines, 65,033 bytes, SHA-256 40fafacb",
    len(lines) == 319 and MS.stat().st_size == 65033
    and sha(MS) == "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea",
    (len(lines), MS.stat().st_size, sha(MS)[:16]))
ab = re.search(r"^## Abstract\n(.*?)^Keywords:", ms, re.S | re.M).group(1)
ab_words = len(" ".join(ab.split()).split())
body = ms[ms.index("## 1. Introduction"):ms.index("## Declarations")]
chk("V-04", "abstract 199 words and body 7,261 words within 6,000 to 8,000",
    ab_words == 199 and 6000 <= len(body.split()) <= 8000, (ab_words, len(body.split())))

# U3 fixed formula and values
u3py = read(S3 / "upgrade_U3_uncertainty_robustness_JAS.py")
u3 = json.loads(read(S3 / "upgrade_U3_uncertainty_robustness_JAS.json"))
hac = {c: u3["uncertainty"]["trend_uncertainty"][c]["hac_lag3_ci95_pct"]
       for c in ["RATE", "LT300_RATE", "FATAL_RATE_10K", "DEATHS", "DISEASE"]}
exp_hac = {
    "RATE": (-2.1203, -0.2964), "LT300_RATE": (-2.6184, -1.0769),
    "FATAL_RATE_10K": (-6.5690, -5.1821), "DEATHS": (-1.5014, -0.0970),
    "DISEASE": (4.5030, 9.5383),
}
chk("V-05", "U3 nw_se returns sqrt(S / sxx**2) and no old sqrt(s / sxx)",
    "math.sqrt(s / (sxx ** 2))" in u3py and "math.sqrt(s / sxx)" not in u3py)
chk("V-06", "U3 JSON PASS 61/61 and all five HAC intervals equal corrected values",
    u3["assertions"]["total"] == 61 and u3["assertions"]["passed"] == 61
    and all(all(abs(hac[c][i] - exp_hac[c][i]) < 1e-3 for i in range(2)) for c in exp_hac),
    {c: [round(x, 4) for x in hac[c]] for c in hac})
chk("V-07", "U3 JSON hash c4f3ea43 24,438 bytes; MD 08b2d1e1 21,638 bytes",
    sha(S3 / "upgrade_U3_uncertainty_robustness_JAS.json").startswith("c4f3ea43")
    and (S3 / "upgrade_U3_uncertainty_robustness_JAS.json").stat().st_size == 24438
    and sha(S3 / "upgrade_U3_uncertainty_robustness_JAS.md").startswith("08b2d1e1")
    and (S3 / "upgrade_U3_uncertainty_robustness_JAS.md").stat().st_size == 21638)

u4 = json.loads(read(S3 / "upgrade_U4_claim_calibration_JAS.json"))
i3 = u4["reader_implications"]["I3_serial_dependence_intervals"]
chk("V-08", "U4 PASS 55/55, I3 HAC 5/5 exclude zero, ratios 1.39 to 1.60",
    u4["assertions"]["total"] == 55 and u4["assertions"]["passed"] == 55
    and i3["hac3_excludes_zero_count"] == 5
    and round(i3["ratio_min"], 2) == 1.39 and round(i3["ratio_max"], 2) == 1.60,
    (i3["hac3_excludes_zero_count"], round(i3["ratio_min"], 4), round(i3["ratio_max"], 4)))
chk("V-09", "U4 JSON d021ef18 53,836 bytes; MD 530c0826 25,335 bytes",
    sha(S3 / "upgrade_U4_claim_calibration_JAS.json").startswith("d021ef18")
    and (S3 / "upgrade_U4_claim_calibration_JAS.json").stat().st_size == 53836
    and sha(S3 / "upgrade_U4_claim_calibration_JAS.md").startswith("530c0826")
    and (S3 / "upgrade_U4_claim_calibration_JAS.md").stat().st_size == 25335)

u5 = json.loads(read(S3 / "upgrade_U5_selfcitations_JAS.json"))
u6 = json.loads(read(S3 / "upgrade_U6_innovation_JAS.json"))
u8 = json.loads(read(SRC / "build_u8_strobe_supp_v1_result.json"))
chk("V-10", "U5/U6/U8 PASS 101/45/108 assertions",
    (u5["summary"]["n_failed"], u5["summary"]["n_checks"]) == (0, 101)
    and u6["assertions"]["total"] == 45 and u6["assertions"]["passed"] == 45
    and u8["assertions"]["total"] == 108 and u8["assertions"]["passed"] == 108
    and len([c for c in u8["checks"] if not c["ok"]]) == 0)
chk("V-11", "U6 innovation assessment 22,626 bytes 4e13af36; U6 json 5bfd59dd; md 77f00ca7",
    sha(S3 / "创新性评估.md").startswith("4e13af36") and (S3 / "创新性评估.md").stat().st_size == 22626
    and sha(S3 / "upgrade_U6_innovation_JAS.json").startswith("5bfd59dd")
    and sha(S3 / "upgrade_U6_innovation_JAS.md").startswith("77f00ca7"))

# manuscript HAC tokens and stale strings
stale = ["[-8.31, 6.44]", "[-7.88, 4.58]", "[-11.32, -0.11]", "[-6.31, 5.04]", "[-11.53, 29.39]",
         "11.26", "12.94", "four of the five", "only one of five", "[-11.32%, -0.11%]"]
new_tokens = ["[-2.12, -0.30]", "[-2.62, -1.08]", "[-6.57, -5.18]", "[-1.50, -0.10]", "[4.50, 9.54]",
              "[-6.57%, -5.18%]", "1.39 to 1.60", "all five intervals exclude zero"]
chk("V-12", "manuscript has corrected HAC tokens and no stale HAC integers",
    all(t in ms for t in new_tokens) and all(t not in ms for t in stale),
    [t for t in new_tokens if t not in ms] + [t for t in stale if t in ms])
chk("V-13", "manuscript table 4 rows carry corrected HAC cells",
    all(s in ms for s in ["| Overall injury rate | -1.21 | [-1.83, -0.59] | [-2.12, -0.30] |",
                          "| Rate, <300 workers | -1.85 | [-2.39, -1.31] | [-2.62, -1.08] |",
                          "| Accident fatality rate | -5.88 | [-6.31, -5.44] | [-6.57, -5.18] |",
                          "| Deaths | -0.80 | [-1.30, -0.30] | [-1.50, -0.10] |",
                          "| Disease cases | 6.99 | [5.24, 8.77] | [4.50, 9.54] |"]))

# STROBE and Supp
strobe = S3 / "STROBE_checklist_en_v1_JAS.md"
supp = S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md"
st = read(strobe)
sp = read(supp)
chk("V-14", "STROBE 15,524 bytes 2825c345 and mentions corrected manuscript hash",
    strobe.stat().st_size == 15524 and sha(strobe).startswith("2825c345")
    and "40fafacb1fc0e6ae" in st and "87c6925b" not in st)
chk("V-15", "Supp 27,987 bytes d41db9fe, S6 corrected HAC note, no stale HAC claims",
    supp.stat().st_size == 27987 and sha(supp).startswith("d41db9fe")
    and "HAC lag-three intervals are 1.39 to 1.60 times wider than the OLS intervals and exclude zero for all five series" in sp
    and "include zero for four of the five" not in sp and "11.26" not in sp and "12.94" not in sp
    and "40fafacb1fc0e6ae" in sp)

# U7 / U8 summaries
u7s = read(S3 / "upgrade_U7_assembly_v1_JAS.md")
u8s = read(S3 / "upgrade_U8_strobe_supp_v1_JAS.md")
chk("V-16", "U7/U8 summaries synchronized to corrected hashes and HAC statements",
    "40fafacb" in u7s and "7,261" in u7s and "242 项断言" in u7s and "四序列含零" not in u7s
    and "2825c345" in u8s and "d41db9fe" in u8s and "四序列含零" not in u8s)

# checks
cres = json.loads(read(SRC / "check_numbers_en_v1_JAS_result.json"))
eres = json.loads(read(SRC / "check_en_v1_JAS_result.json"))
chk("V-17", "check_en 242/242 PASS after fix",
    eres["status"] == "PASS" and eres["assertions"] == {"total": 242, "passed": 242, "failed": 0},
    eres["assertions"])
chk("V-18", "check_numbers 474/474 PASS after fix",
    cres["status"] == "PASS" and cres["assertions"] == {"total": 474, "passed": 474, "failed": 0},
    cres["assertions"])

# records
arg = read(S3 / "论证链自检.md")
air = read(S3 / "AI使用记录.md")
chk("V-19", "argument chain and AI record contain U10 row and corrected HAC sentence",
    "U10 HAC 修正与级联重验" in arg and "宽为 OLS 的 1.39 至 1.60 倍" in arg
    and "U10 HAC 修正与级联重验" in air and "40fafacb" in air
    and "11.26" not in arg and "12.94" not in arg and "四序列含零" not in arg)
chk("V-20", "U10 summary exists and reads clean",
    (S3 / "upgrade_U10_fix_hac_JAS.md").exists()
    and "新版手册已读（2026-12-30）" in read(S3 / "upgrade_U10_fix_hac_JAS.md")
    and "；" not in read(S3 / "upgrade_U10_fix_hac_JAS.md")
    and "——" not in read(S3 / "upgrade_U10_fix_hac_JAS.md"))

# gates logs
def wg_ok(name):
    p = LOGS / name
    if not p.exists():
        return False
    t = read(p)
    return "判定: **PASS**" in t or "判定: **PASS_WITH_WARN**" in t
chk("V-21", "writing-gate logs exist for manuscript, U3, U4, U6, innovation, STROBE, Supp, U10",
    all(wg_ok(n) for n in ["U10_wg_Manuscript.txt", "U10_wg_U3.txt", "U10_wg_U4.txt",
                           "U10_wg_U6.txt", "U10_wg_Innovation.txt", "U10_wg_STROBE.txt",
                           "U10_wg_Supp.txt", "U10_wg_upgrade_U10_fix_hac_JAS.txt"]))
chk("V-22", "Quality_gate_report shows PASS 100/100 and check_correspondence PASS",
    "总分：100/100" in read(S3 / "Quality_gate_report.md")
    and "结论：PASS" in read(S3 / "Quality_gate_report.md")
    and "PASS" in read(LOGS / "check_correspondence_email_U10.txt")
    and "check_correspondence_email" not in "")

# progress lines
pool = read(ROOT / "退稿处理任务池.md")
prog = read(ROOT / "退稿处理车道进度.md")
chk("V-23", "pool and progress carry U10 entry with 新版手册已读（2026-12-30） prefix",
    "- 2026-12-31 03:36 新版手册已读（2026-12-30），已完成第③步 U10" in pool
    and "- 2026-12-31 03:36 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进" in prog
    and "474 项全部 0 失败" in pool and "474 项全部 0 失败" in prog)

# manuscript gates logs via writing_check presence? keep simple
chk("V-24", "U10 log files exist for writing_check and gate_text of manuscript",
    (LOGS / "U10_writing_check_Manuscript.txt").exists()
    and (LOGS / "U10_gate_text_Manuscript.txt").exists())

passed = sum(1 for c in checks if c["ok"])
failed = len(checks) - passed
res = {
    "unit": "R-07 step 3 U10 HAC fix cascade verification",
    "generated_at": "2026-12-31",
    "manuscript": {"file": MS.name, "bytes": MS.stat().st_size, "lines": len(lines), "sha256": sha(MS),
                   "abstract_words": ab_words, "body_words": len(body.split())},
    "hashes": {
        "U3_json": sha(S3 / "upgrade_U3_uncertainty_robustness_JAS.json"),
        "U3_md": sha(S3 / "upgrade_U3_uncertainty_robustness_JAS.md"),
        "U4_json": sha(S3 / "upgrade_U4_claim_calibration_JAS.json"),
        "U4_md": sha(S3 / "upgrade_U4_claim_calibration_JAS.md"),
        "U5_json": sha(S3 / "upgrade_U5_selfcitations_JAS.json"),
        "U6_json": sha(S3 / "upgrade_U6_innovation_JAS.json"),
        "innovation": sha(S3 / "创新性评估.md"),
        "STROBE": sha(S3 / "STROBE_checklist_en_v1_JAS.md"),
        "Supp": sha(S3 / "Supplementary_Tables_S1_S6_Korea_JAS.md"),
        "U7_summary": sha(S3 / "upgrade_U7_assembly_v1_JAS.md"),
        "U8_summary": sha(S3 / "upgrade_U8_strobe_supp_v1_JAS.md"),
        "argument_chain": sha(S3 / "论证链自检.md"),
        "AI_record": sha(S3 / "AI使用记录.md"),
        "U10_summary": sha(S3 / "upgrade_U10_fix_hac_JAS.md"),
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
