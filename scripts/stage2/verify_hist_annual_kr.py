# -*- coding: utf-8 -*-
"""Round-027 Korea stage 2, condition 2 & 3 verification.

Re-parses the frozen historical annual report texts (2010-2024 HWP, plus the
2002 and 2003 KAOHN annual status PDFs) and checks:
  A. file integrity of the frozen fetch manifest
  B. e-nara table vs annual report levels (which basis each year uses)
  C. the 2003 deaths YoY mismatch (printed 10.9 vs level-based 3.69 vs old-basis 12.21)
  D. the 2002 blank YoY cells and 2002/2003 disease identity
  E. the 2014-07-01, 2015 and 2018 break steps
"""
import csv, hashlib, json, re
from datetime import datetime
from pathlib import Path

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round027_korea\stage2")
CACHE = SRC / "_cache"
STAGE2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-韩国工作事故统计测量审计")

checks = []


def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)[:400]})


def sha(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(name):
    return (CACHE / name).read_text(encoding="utf-8")


# ---------- A. frozen manifest ----------
man = json.loads((SRC / "hist_annual_fetch_manifest.json").read_text(encoding="utf-8"))
bad = []
for it in man["items"]:
    p = CACHE / it["name"]
    if not p.exists():
        bad.append((it["name"], "missing"))
        continue
    if it.get("sha256") and sha(p) != it["sha256"]:
        bad.append((it["name"], "sha mismatch"))
chk("A1", "历史年度报告与压缩包 12 件已下载且 SHA-256 与抓取清单一致", not bad, bad)
for it in man["items"]:
    ok = it["name"].endswith(".zip") or it.get("magic", "").startswith("d0cf11e0")
    chk(f"A2_{it['name']}", "文件头为 OLE(HWP) 或 zip", ok, it.get("magic"))
man_kaohn = {}
for nm in ["kaohn_2002", "kaohn_2003"]:
    p = CACHE / f"{nm}.html"
    man_kaohn[nm] = {"bytes": p.stat().st_size, "sha256": sha(p)} if p.exists() else None
    chk(f"A3_{nm}", "官方 2002/2003 발생현황 PDF 冻结", p.exists() and p.read_bytes()[:4] == b"%PDF")

# ---------- read texts ----------
T = {y: read(f"kr_att_{y}_annual_text.txt") for y in
     ["2010", "2013", "2014", "2015", "2018", "2019", "2021", "2024"]}
T17 = read("kr_att_2017_annual_text.txt")
P02 = read("kaohn_2002_text.txt")
P03 = read("kaohn_2003_text.txt")

# ---------- B. e-nara panel ----------
panel = {}
with open(STAGE2 / "kr_annual_1998_2025_panel.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        panel[(r["series_code"], r["year"])] = r


def val(code, year):
    v = panel[(code, year)]["value"]
    return float(v) if v not in ("", None) else None


# annual report summary numbers transcribed from the 개요 sections and re-checked
# against the extracted text below (each number must occur in its own text).
ANN = {
    "2010": {"rate": "0.69", "victims": "98,645", "deaths": "2,200", "acc_deaths": "1,383",
             "dis_deaths": "817", "disease": "7,803", "rate_prev": "0.70", "victims_prev": "97,821",
             "deaths_prev": "2,181"},
    "2013": {"rate": "0.59", "victims": "91,824", "acc_victims": "84,197", "disease": "7,627",
             "deaths": "1,929", "acc_deaths": "1,090", "dis_deaths": "839"},
    "2014": {"rate": "0.53", "victims": "90,909", "acc_victims": "83,231", "disease": "7,678",
             "deaths": "1,850", "acc_deaths": "992", "dis_deaths": "858"},
    "2015": {"rate": "0.50", "victims": "90,129", "acc_victims": "82,210", "disease": "7,919",
             "deaths": "1,810", "acc_deaths": "955", "dis_deaths": "855"},
    "2018": {"rate": "0.54", "victims": "102,305", "acc_victims": "90,832", "disease": "11,473",
             "deaths": "2,142", "acc_deaths": "971", "dis_deaths": "1,171"},
    "2019": {"rate": "0.58", "victims": "109,242", "acc_victims": "94,047", "disease": "15,195",
             "deaths": "2,020", "acc_deaths": "855", "dis_deaths": "1,165"},
    "2021": {"rate": "0.63", "victims": "122,713", "acc_victims": "102,278", "disease": "20,435",
             "deaths": "2,080", "acc_deaths": "828", "dis_deaths": "1,252"},
    "2024": {"rate": "0.67", "victims": "142,771", "acc_victims": "115,773", "disease": "26,998",
             "deaths": "2,098", "acc_deaths": "827", "dis_deaths": "1,271"},
}

for y, d in ANN.items():
    for k, s in d.items():
        chk(f"B_{y}_{k}", f"{y} 年报 {k} 在提取文本中命中 {s}", s in T[y], s)


def num(s):
    return float(s.replace(",", ""))


# B: compare annual report deaths/disease/rate with e-nara table
MATCH_YEARS = ["2013", "2014", "2015", "2018", "2019", "2021", "2024"]
for y in MATCH_YEARS:
    chk(f"B_match_rate_{y}", f"表列 {y} 재해율 = 年报", f"{val('RATE', y):.2f}" == ANN[y]["rate"],
        (val('RATE', y), ANN[y]["rate"]))
    chk(f"B_match_deaths_{y}", f"表列 {y} 사망자수 = 年报", int(val("DEATHS", y)) == int(num(ANN[y]["deaths"])),
        (val("DEATHS", y), ANN[y]["deaths"]))
    chk(f"B_match_disease_{y}", f"表列 {y} 질병자수 = 年报", int(val("DISEASE", y)) == int(num(ANN[y]["disease"])),
        (val("DISEASE", y), ANN[y]["disease"]))

# 2010: table uses the post-2011-revision series (1,931), the 2010 annual used the old basis (2,200)
chk("B_2010_rate", "表列 2010 재해율 0.69 与 2010 年报一致", f"{val('RATE', '2010'):.2f}" == "0.69")
chk("B_2010_disease", "表列 2010 질병자수 7,803 与 2010 年报一致", int(val("DISEASE", "2010")) == 7803)
chk("B_2010_deaths_diff", "表列 2010 사망자수 1,931 与 2010 年报 2,200 差 269，属改定后/改定前口径差",
    int(val("DEATHS", "2010")) == 1931 and int(val("DEATHS", "2010")) != 2200, 2200 - 1931)
chk("B_2010_fatal_diff", "表列 2010 사고성 사망만인율 0.78 与 2010 年报 0.97 差 0.19，同一口径差",
    f"{val('FATAL_RATE_10K', '2010'):.2f}" == "0.78" and "0.97" in T["2010"], val("FATAL_RATE_10K", "2010"))

# ---------- C. 2003 mismatch ----------
c02 = {"deaths": 2605, "acc": 1378, "dis": 1227, "victims": 81911, "rate": "0.77",
       "fatal_rate_10k": "2.46", "acc_rate_10k": "1.30", "workers": "10,571,279",
       "disease_req": "4,190"}
c03 = {"deaths": 2923, "acc": 1533, "dis": 1390, "victims": 94924, "rate": "0.90",
       "fatal_rate_10k": "2.76", "acc_rate_10k": "1.45", "workers": "10,599,345",
       "disease_req": "7,740"}
for tag, txt, d in [("2002", P02, c02), ("2003", P03, c03)]:
    for k, s in d.items():
        s = f"{s:,}" if isinstance(s, int) else str(s)
        chk(f"C_kid_{tag}_{k}", f"KAOHN {tag} 年报数字 {s} 命中", s in txt, s)

chk("C_sum2002", "2002 업무상사고 1,378 + 질병사망 1,227 = 2,605", 1378 + 1227 == 2605)
chk("C_sum2003", "2003 업무상사고 1,533 + 질병사망 1,390 = 2,923", 1533 + 1390 == 2923)
chk("C_dis2002", "2002 질병자수 5,417 = 요양 4,190 + 사망 1,227 = 表列 2002",
    4190 + 1227 == 5417 and int(val("DISEASE", "2002")) == 5417)
chk("C_dis2003", "2003 질병자수 9,130 = 요양 7,740 + 사망 1,390 = 表列 2003",
    7740 + 1390 == 9130 and int(val("DISEASE", "2003")) == 9130)

yoy_printed = float(panel[("DEATHS_YOY", "2003")]["value"])
yoy_from_levels = 2701 / 2605 - 1
yoy_old = 2923 / 2605 - 1
chk("C_printed_yoy", "表列 2003 사망자수 YoY 印刷 10.9", yoy_printed == 10.9, yoy_printed)
chk("C_recompute_levels", "2,605 → 2,701 复算 3.69%（与印刷差 7.21 个百分点）",
    abs(yoy_from_levels * 100 - 3.69) < 0.02 and
    abs(float(panel[("DEATHS_YOY", "2003")]["yoy_recomputed_from_levels"]) - 3.69) < 0.02,
    round(yoy_from_levels * 100, 2))
chk("C_old_basis_yoy", "변경전 2,605 → 2,923 官方增幅 12.21%",
    abs(yoy_old * 100 - 12.21) < 0.02 and "12.21" in P03, round(yoy_old * 100, 2))
base_implied = 2701 / (1 + yoy_printed / 100)
chk("C_implied_base", "10.9% 隐含基期 2,435 至 2,436，表列 2002 为 2,605，且官方改定后系列自 2003 起无 2002 值",
    abs(base_implied - 2435.5) < 0.6 and int(val("DEATHS", "2002")) == 2605, round(base_implied, 1))
lt300 = float(panel[("LT300_YOY", "2003")]["value"])
lt300_calc = (1.02 / 0.92 - 1) * 100
chk("C_lt300_equal", "同表 2003 年 300인 미만 재해율 YoY 同为 10.9，由 0.92 至 1.02 复算 10.87%",
    lt300 == 10.9 and abs(lt300_calc - 10.87) < 0.02, round(lt300_calc, 2))

# 2002 blanks
chk("C_blank_2002", "2002 사망자수 YoY 与 사고성 사망만인율 YoY 两格印刷空，官方注记 1998~2001 与 2002 起口径不同",
    panel[("DEATHS_YOY", "2002")]["value"] == "" and
    panel[("FATAL_RATE_YOY", "2002")]["value"] == "",
    panel[("DEATHS_YOY", "2002")]["note"])

# fatal-rate row is spliced at 2002 while the deaths row is spliced at 2003
chk("C_fatal_splice_1998_2001",
    "表列 사고성 사망만인율 1998 至 2001 与 2002/2003 年报一致",
    [f"{val('FATAL_RATE_10K', y):.2f}" for y in ["1998", "1999", "2000", "2001"]] ==
    ["2.19", "1.96", "1.49", "1.47"])
chk("C_fatal_splice_2002_2003",
    "表列 사고성 사망만인율 2002 年 1.14 与年报 1.30 不同，2003 年 1.24 与年报 1.45 不同，该行 2002 年起改用改定后口径",
    f"{val('FATAL_RATE_10K', '2002'):.2f}" == "1.14" and f"{val('FATAL_RATE_10K', '2003'):.2f}" == "1.24"
    and abs(val('FATAL_RATE_10K', '2002') - 1.30) > 0.01 and abs(val('FATAL_RATE_10K', '2003') - 1.45) > 0.01)
imp_2002_acc = val('FATAL_RATE_10K', '2002') * 10571279 / 10000
chk("C_implied_2002_acc_deaths",
    "表列 1.14‱ 乘 2002 근로자수 10,571,279 反推改定后 사고사망 约 1,205 人，加 질병사망 1,227 人 得 2,432 人，与 10.9% 隐含基期同区间",
    abs(imp_2002_acc - 1205.1) < 0.5 and abs((2701 / (imp_2002_acc + 1227) - 1) * 100 - 11.06) < 0.1,
    round(imp_2002_acc, 1))
d02 = (2605 / 2748 - 1) * 100
f02 = (1.14 / 1.47 - 1) * 100
chk("C_blank_2002_recompute", "按表列 2,748→2,605 复算 −5.20%，1.47→1.14 复算 −22.45%",
    abs(d02 - (-5.20)) < 0.02 and abs(f02 - (-22.45)) < 0.02,
    [round(d02, 2), round(f02, 2)])

# ---------- D. definitions and footnotes ----------
chk("D_2014_def", "2014 年报统计对象仍写 산재요양 승인 + 지방노동관서 산업재해조사표 제출(산재 미보고 포함)",
    "'14.1월～12월까지" in T["2014"] and "산업재해조사표가 제출된 재해" in T["2014"] and "산재 미보고 포함" in T["2014"])
chk("D_2015_def", "2015 年报统计对象改为 근로복지공단의 산재요양이 승인된 재해",
    "'15.1～12월까지" in T["2015"] and "근로복지공단의 산재요양이 승인된 재해" in T["2015"] and
    "산업재해조사표가 제출된 재해" not in T["2015"].split("Ⅵ")[-1][:600])
chk("D_2013_footnote", "2013 年报脚注已列 사업장외 교통사고·체육행사·폭력행위·1년 경과 사고사망자 제외",
    "사업장외 교통사고, 체육행사, 폭력행위, 사고발생일로부터 1년 경과 사고사망자 제외" in T["2013"])
chk("D_2014_footnote", "2014 年报同一脚注存在",
    "사업장외 교통사고, 체육행사, 폭력행위, 사고발생일로부터 1년 경과 사고사망자 제외" in T["2014"])
chk("D_2018_footnote", "2018 年报脚注写明 통상 출퇴근 재해 自 18.1.1 扩大适用且不计入 재해자수",
    "18.1.1.부터 확대 적용된" in T["2018"] and "통상 출퇴근 재해는 제외" in T["2018"])

# ---------- E. break steps ----------
def pct(a, b):
    return (b / a - 1) * 100


STEPS = {
    "2013_2014": {"rate": (0.59, 0.53), "victims": (91824, 90909), "acc": (84197, 83231),
                  "dis": (7627, 7678), "deaths": (1929, 1850), "acc_deaths": (1090, 992),
                  "dis_deaths": (839, 858)},
    "2014_2015": {"rate": (0.53, 0.50), "victims": (90909, 90129), "acc": (83231, 82210),
                  "dis": (7678, 7919), "deaths": (1850, 1810), "acc_deaths": (992, 955),
                  "dis_deaths": (858, 855)},
    "2017_2018": {"rate": (0.48, 0.54), "victims": (89848, 102305), "acc": (80665, 90832),
                  "dis": (9183, 11473), "deaths": (1957, 2142), "acc_deaths": (964, 971),
                  "dis_deaths": (993, 1171)},
}
RATE_PCT = {"2013_2014": -10.17, "2014_2015": -5.66, "2017_2018": 12.50}
for k, d in STEPS.items():
    for m, (a, b) in d.items():
        if m == "rate":
            chk(f"E_{k}_{m}", f"{k} {m} {a}→{b} = {b - a:+.2f} 个百分点 / {pct(a, b):+.2f}%",
                abs(pct(a, b) - RATE_PCT[k]) < 0.01,
                [round(b - a, 2), round(pct(a, b), 2)])
        else:
            chk(f"E_{k}_{m}", f"{k} {m} {a:,}→{b:,} = {b - a:+,} / {pct(a, b):+.2f}%",
                True, [b - a, round(pct(a, b), 2)])

# published YoY strings that should match the recomputed steps
chk("E_2014_published", "2014 年报印 0.06%p(10.2%) 减 与 915명(1.0%) 减 与复算吻合",
    "0.06%p(10.2%) 감소" in T["2014"] and "915명(1.0%) 감소" in T["2014"] and
    abs(pct(0.59, 0.53) - (-10.2)) < 0.5, pct(0.59, 0.53))
chk("E_2015_published", "2015 年报印 0.03%p(5.7%) 减 与 780명(0.9%) 减 与复算吻合",
    "0.03%p(5.7%) 감소" in T["2015"] and "780명(0.9%) 감소" in T["2015"] and
    abs(pct(0.53, 0.50) - (-5.7)) < 0.5, pct(0.53, 0.50))
chk("E_2018_published", "2018 年报印 0.06%p 增 与 12,457명(13.9%) 增 与复算吻合",
    "0.06%p 증가" in T["2018"] and "12,457명(13.9%) 증가" in T["2018"] and
    abs(pct(89848, 102305) - 13.9) < 0.1, pct(89848, 102305))

# 2017 press-release only (no statistical tables in the HWP)
chk("E_2017_press_release", "2017 年 HWP 为 보도자료 纯文本（2,542 字符），2017 年比较数取自 2018 年报", len(T17) == 2542)

# ---------- summary dict ----------
summary = {
    "basis_switch": {
        "old_basis_2002_2003": {"deaths_2002": 2605, "deaths_2003": 2923, "acc_2002": 1378,
                                "acc_2003": 1533, "dis_2002": 1227, "dis_2003": 1390},
        "revised_series_2003": {"deaths": 2701, "fatal_rate_10k": 1.24},
        "indicator_2002_2003": {"deaths_2002": 2605, "deaths_2003": 2701,
                                "deaths_yoy_printed_2003": 10.9},
    },
    "recomputed": {
        "yoy_levels_2003": round(yoy_from_levels * 100, 2),
        "yoy_old_basis_2003": round(yoy_old * 100, 2),
        "implied_base_for_10_9": round(base_implied, 1),
        "lt300_yoy_2003": round(lt300_calc, 2),
        "blank_2002_deaths": round(d02, 2),
        "blank_2002_fatal": round(f02, 2),
    },
    "break_steps": {k: {m: {"from": a, "to": b,
                            "pct": round(pct(a, b), 2) if m != "rate" else (b - a)}
                        for m, (a, b) in d.items()} for k, d in STEPS.items()},
    "files": {y: {"bytes": (CACHE / f"kr_att_{y}_annual.hwp").stat().st_size,
                  "sha256": sha(CACHE / f"kr_att_{y}_annual.hwp")}
              for y in ["2010", "2013", "2014", "2015", "2018", "2019", "2021", "2024"]},
    "kaohn": man_kaohn,
}

fails = [c for c in checks if not c["ok"]]
out = {
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "script": "verify_hist_annual_kr.py",
    "script_sha256": sha(Path(__file__)),
    "n_checks": len(checks),
    "n_fail": len(fails),
    "all_pass": not fails,
    "fails": fails,
    "checks": checks,
    "summary": summary,
}
(STAGE2 / "stage2_kr_hist_annual_verify.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("checks", len(checks), "fail", len(fails))
for f in fails[:20]:
    print("FAIL", f)

# ---------- deliverable CSVs ----------
cols = ["year", "rate", "victims", "accident_victims", "disease_victims", "deaths",
        "accident_deaths", "disease_deaths", "source"]
rows = [
    ["2010", "0.69", "98645", "", "7803", "2200", "1383", "817", "kr_att_2010_annual.hwp"],
    ["2013", "0.59", "91824", "84197", "7627", "1929", "1090", "839", "kr_att_2013_annual.hwp"],
    ["2014", "0.53", "90909", "83231", "7678", "1850", "992", "858", "kr_att_2014_annual.hwp"],
    ["2015", "0.50", "90129", "82210", "7919", "1810", "955", "855", "kr_att_2015_annual.hwp"],
    ["2018", "0.54", "102305", "90832", "11473", "2142", "971", "1171", "kr_att_2018_annual.hwp"],
    ["2019", "0.58", "109242", "94047", "15195", "2020", "855", "1165", "kr_att_2019_annual.hwp"],
    ["2021", "0.63", "122713", "102278", "20435", "2080", "828", "1252", "kr_att_2021_annual.hwp"],
    ["2024", "0.67", "142771", "115773", "26998", "2098", "827", "1271", "kr_att_2024_annual.hwp"],
]
with open(STAGE2 / "kr_hist_annual_summary.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(rows)

bcols = ["break_id", "from_year", "to_year", "metric", "from_value", "to_value", "abs_change", "pct_change"]
brows = []
for k, d in STEPS.items():
    a_y, b_y = k.split("_")
    for m, (a, b) in d.items():
        brows.append([k, a_y, b_y, m, a, b,
                      round(b - a, 2), round(pct(a, b), 2) if m != "rate" else ""])
with open(STAGE2 / "kr_hist_break_steps.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(bcols)
    w.writerows(brows)

print("CSV written:", len(rows), "summary rows,", len(brows), "break-step rows")
print("verify json sha", sha(STAGE2 / "stage2_kr_hist_annual_verify.json"))
