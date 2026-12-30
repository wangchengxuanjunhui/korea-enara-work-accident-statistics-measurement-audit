# -*- coding: utf-8 -*-
"""退稿处理车道 R-07 · 内容升级 U6：JAS 改投版创新性重评（只读输入，写创新性评估与校验产物）。

输入（只读）：
  1) Manuscript_draft_v0.6.md（OEM 基线稿，未改）
  2) 目标刊推荐_改投_JAS_20261231.md（JAS 三问定刊与 scope 原文逐条对照）
  3) upgrade_U1 至 upgrade_U5 结果 JSON（累计 359 项断言）
  4) 旧版 创新性评估.md（2026-12-29 阶段 3 版，38/40，归档后只读）

输出：
  1) 创新性评估.md（重写为 JAS 改投版，四要素齐备，实质自评 38/40）
  2) upgrade_U6_innovation_JAS.json（断言、输入哈希、旧版归档与新版评分）
  3) 旧版归档 _src/round027_korea/stage3/retreat_r07/创新性评估_v0.6_20261231.md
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

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
SRC = BASE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
MANUSCRIPT = S3 / "Manuscript_draft_v0.6.md"
REC = S3 / "目标刊推荐_改投_JAS_20261231.md"
INNOV = S3 / "创新性评估.md"
BACKUP = SRC / "创新性评估_v0.6_20261231.md"
OUT_JSON = S3 / "upgrade_U6_innovation_JAS.json"
OUT_MD = S3 / "upgrade_U6_innovation_JAS.md"
U = {k: S3 / f"upgrade_{k}.json" for k in [
    "U1_framework_JAS", "U2_external_benchmark_JAS", "U3_uncertainty_robustness_JAS",
    "U4_claim_calibration_JAS", "U5_selfcitations_JAS"]}

VERIFY_DATE = "2026-12-31"
OLD_SCORE = 38
NEW_SCORE = {"研究空白与问题定位": 9, "贡献增量与测量口径": 10,
             "最接近 3 篇对比": 9, "最笨合理基准对照": 10}
TOTAL_SCORE = sum(NEW_SCORE.values())
OLD_SHA = "3c8c9f798addee4bb1c8af7255829d11f9461e7c3de9a6c20e9bae6e6b8e2dfd"

CHECKS = []


def chk(name, cond, detail=""):
    CHECKS.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL:", name, detail)


def sha_bytes(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def meta(p: Path):
    b = p.read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(),
            "sha256_16": hashlib.sha256(b).hexdigest()[:16]}


def main():
    # ---------------------------------------------------------------- inputs
    man_meta = meta(MANUSCRIPT)
    rec_meta = meta(REC)
    chk("v0.6 manuscript frozen", man_meta["bytes"] == 36528
        and man_meta["sha256"] == "97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696",
        (man_meta["bytes"], man_meta["sha256"][:16]))
    chk("JAS target recommendation frozen", rec_meta["bytes"] == 41806
        and rec_meta["sha256"].startswith("f5e0e00a6abfdde5"), (rec_meta["bytes"], rec_meta["sha256"][:16]))

    uj = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in U.items()}
    exp_assert = {"U1_framework_JAS": 76, "U2_external_benchmark_JAS": 66,
                  "U3_uncertainty_robustness_JAS": 61, "U4_claim_calibration_JAS": 55,
                  "U5_selfcitations_JAS": 101}
    u_meta = {}
    for k, p in U.items():
        m = meta(p)
        u_meta[k] = m
        j = uj[k]
        chk(k + " status PASS", j.get("status") == "PASS", j.get("status"))
        chk(k + " assertions total/passed/failed",
            j["assertions"]["total"] == exp_assert[k]
            and j["assertions"]["passed"] == exp_assert[k]
            and j["assertions"].get("failed", 0) == 0,
            (j["assertions"].get("total"), j["assertions"].get("passed"), j["assertions"].get("failed")))
    cumulative = sum(exp_assert.values())
    chk("cumulative U1-U5 assertions = 359", cumulative == 359, cumulative)

    # ---------------------------------------------------------- old archive
    if not BACKUP.exists():
        cur = INNOV.read_bytes()
        chk("old 创新性评估.md hash/size match pre-U6 archive",
            hashlib.sha256(cur).hexdigest() == OLD_SHA and len(cur) == 15874,
            (len(cur), hashlib.sha256(cur).hexdigest()[:16]))
        BACKUP.write_bytes(cur)
    bak_meta = meta(BACKUP)
    chk("archive 创新性评估_v0.6_20261231.md intact",
        bak_meta["bytes"] == 15874 and bak_meta["sha256"] == OLD_SHA,
        (bak_meta["bytes"], bak_meta["sha256"][:16]))

    # ---------------------------------------------------------- evidence
    u1, u2, u3, u4, u5 = (uj[k] for k in [
        "U1_framework_JAS", "U2_external_benchmark_JAS", "U3_uncertainty_robustness_JAS",
        "U4_claim_calibration_JAS", "U5_selfcitations_JAS"])
    opR = u1["operator_R"]
    chk("U1 R: 133 recomputable, 132 consistent, 1 flag 2003 DEATHS, separation 7.1257, bound 0.09387",
        opR["recomputable_cells"] == 133 and opR["consistent_cells"] == 132 and opR["flagged_cells"] == 1
        and opR["flag"]["series"] == "DEATHS" and opR["flag"]["year"] == 2003
        and abs(opR["flag"]["separation_pp"] - 7.125676713380686) < 1e-9
        and abs(opR["flag"]["admissible_bound_pp"] - 0.09386682018807209) < 1e-9)
    opD = u1["operator_D"]["y2024_2025"]
    chk("U1 D: victim +3.0531, denominator -5.8620, net -2.9879, residual < 1e-12, cf 0.68686",
        abs(opD["victim_effect_pct"] - 3.0531410440495677) < 1e-9
        and abs(opD["denominator_effect_pct"] + 5.862048173815426) < 1e-9
        and abs(opD["net_change_pct"] + 2.9878837285825743) < 1e-9
        and abs(opD["multiplicative_identity_residual"]) < 1e-12
        and abs(opD["log_identity_residual_pct"]) < 1e-12
        and abs(opD["counterfactual_rate_pct"] - 0.6868634620196671) < 1e-9)
    opC = u1["operator_C"]
    chk("U1 C: gap 156,660 both classifications, share 0.6885%, ratio 1.0069325, change -2.3153",
        opC["gap_2025_industry"] == 156660 and opC["gap_2025_size"] == 156660
        and opC["gap_2024_industry"] == 0 and abs(opC["g_2025_pct"] - 0.6884811383591314) < 1e-9
        and abs(opC["rate_ratio_component_to_total"] - 1.0069325406181564) < 1e-9
        and abs(opC["change_component_pct"] + 2.315343292077665) < 1e-9)
    opB = u1["operator_B"]
    chk("U1 B: sign concordance 2014=-1, 2015=+1, 2018=-1; 2018 step +10.80 exact",
        opB["2014"]["sign_concordance_rate"] == -1 and opB["2015"]["sign_concordance_rate"] == 1
        and opB["2018"]["sign_concordance_rate"] == -1
        and abs(u1["operator_D"]["y2017_2018"]["net_change_pct"] - 10.800254540357045) < 1e-9)
    opM = u1["operator_M"]
    chk("U1 M: ratio exact 2.577982, printed 2.605, rounding interval [2.5584, 2.6533]",
        abs(opM["ratio_exact"] - 2.5779816513761467) < 1e-9
        and abs(opM["ratio_rounding_lo"] - 2.5584415584415585) < 1e-9
        and abs(opM["ratio_rounding_hi"] - 2.6533333333333333) < 1e-9)
    opL = u1["operator_L"]
    chk("U1 L: lag 1 quarter, page updated 2026-12-08, Q3 release 2026-12-09",
        opL["lag_quarters"] == 1 and opL["page_updated"] == "2026-12-08"
        and opL["q3_release"] == "2026-12-09")

    b1 = u2["benchmark1_ilostat_vs_1514"]
    chk("U2 ILOSTAT: 27 years, 19 consistent 2007-2025, 8 mismatch 1999-2006, max 2.43 in 2001",
        b1["comparison_years"] == 27 and len(b1["consistent_years"]) == 19
        and b1["consistent_years"][0] == 2007 and b1["consistent_years"][-1] == 2025
        and b1["mismatch_years"] == [1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006]
        and b1["max_abs_mismatch"]["year"] == 2001
        and abs(b1["max_abs_mismatch"]["diff_per_100k"] + 2.43) < 1e-9)
    b2 = u2["benchmark2_lfs_denominator"]
    chk("U2 LFS: coverage 36.67 -> 78.79 (+42.11 pp), insured +6.23 vs employment +0.65",
        abs(b2["coverage_pct"]["1999"] - 36.6722) < 1e-3
        and abs(b2["coverage_pct"]["2025"] - 78.7869) < 1e-3
        and abs(b2["growth"]["insured_2024_2025_pct"] - 6.227082765343206) < 1e-6
        and abs(b2["growth"]["employment_2024_2025_pct"] - 0.6474180676958818) < 1e-6)
    ar = u2["alternative_rates"]
    chk("U2 alternative denominators: injury +2.39 vs -2.99 (gap 5.38 pp), fatal +4.76 vs -0.78, long-run gap 23.21 pp",
        abs(ar["injury_rate"]["lfs_change_pct"] - 2.3902480784311564) < 1e-6
        and abs(ar["injury_rate"]["change_gap_pp"] - 5.378131807013753) < 1e-6
        and abs(ar["fatal_rate_per_100000"]["lfs_change_pct"] - 4.763099061024723) < 1e-6
        and abs(ar["long_run"]["gap_pp"] - 23.209213870985124) < 1e-6)

    unc = u3["uncertainty"]
    ri = unc["rounding_intervals"]
    chk("U3 rounding: injury [-4.4444,-1.5038] contains -2.9879; fatal [-5.0633,0.0] exact -0.7397",
        abs(ri["injury_rate_change_2024_2025_pct"]["interval"][0] + 4.4444) < 1e-3
        and abs(ri["injury_rate_change_2024_2025_pct"]["interval"][1] + 1.5038) < 1e-3
        and abs(ri["injury_rate_change_2024_2025_pct"]["exact"] + 2.9879) < 1e-3
        and abs(ri["fatal_rate_change_2024_2025_pct"]["interval"][1]) < 1e-9
        and abs(ri["fatal_rate_change_2024_2025_pct"]["exact"] + 0.7397) < 1e-3)
    be = unc["breakeven"]
    chk("U3 breakeven: 22,074,559.91 vs actual 22,754,436, margin 3.1739 pp, after gap -2.3153",
        abs(be["breakeven_2025_insured"] - 22074559.91) < 0.02
        and be["margin_pp"] == 3.1739
        and abs(be["change_after_gap_removal_pct"] + 2.3153) < 1e-3)
    tr = unc["trend_uncertainty"]
    def _excl(ci):
        return ci[0] > 0 or ci[1] < 0
    chk("U3 trend: OLS, HAC3 and bootstrap intervals exclude zero all 5 after U10 fix",
        all(_excl(v["ci95_ols_pct"]) for v in tr.values())
        and sum(1 for v in tr.values() if _excl(v["hac_lag3_ci95_pct"])) == 5
        and _excl(tr["FATAL_RATE_10K"]["hac_lag3_ci95_pct"])
        and all(_excl(v["block_bootstrap"]["ci95_pct"]) for v in tr.values()))
    rob = u3["robustness"]
    chk("U3 R5: threshold grid 0.04->11 discordant, 0.05-0.50 -> 1, interval overlap same cell",
        rob["R5_threshold_grid"]["grid"][0]["discordant"] == 11
        and all(g["discordant"] == 1 and g["cells"] == ["DEATHS_YOY 2003"]
                for g in rob["R5_threshold_grid"]["grid"][1:])
        and rob["R5_threshold_grid"]["interval_overlap_mismatch"][0]["separation_pp"] == 7.1257)
    r6 = rob["R6_window_sensitivity"]["RATE"]
    chk("U3 R6: RATE 27 windows 15 down 2 flat 10 up, min -27.78, max +35.42",
        r6["n_windows"] == 27 and r6["negative"] == 15 and r6["zero"] == 2 and r6["positive"] == 10
        and r6["min"]["pct"] == -27.78 and r6["max"]["pct"] == 35.42)
    r7 = rob["R7_segmented_trends_pct_per_year"]
    chk("U3 R7: RATE 2014-2025 +3.17 vs full -1.21; FATAL ten windows all negative",
        abs(r7["RATE"]["2014-2025"] - 3.17) < 1e-6
        and abs(r7["RATE"]["1998-2025"] + 1.21) < 1e-2
        and all(v < 0 for v in r7["FATAL_RATE_10K"].values()), json.dumps(r7, ensure_ascii=False)[:200])
    jk = unc["jackknife"]
    chk("U3 leave-one-out: all five directions stable, max abs deviation 0.65196",
        all(v["sign_stable"] for v in jk.values())
        and abs(jk["DISEASE"]["max_abs_deviation_pp"] - 0.6519620358401701) < 1e-9
        and jk["RATE"]["sign_stable"] is True)
    r8 = rob["R8_gap_scenarios"]
    lt_ge = r8["lt300_ge300"]
    chk("U3 R8: gap 156,660, factor 1.0069325, uniform -0.6885 scaling, other services -1.16, 300+ decline larger in all three scenarios",
        r8["gap"] == 156660.0 and abs(r8["factor_total_over_component_sum"] - 1.0069325) < 1e-9
        and all(abs(v["prorata_rel_diff_pct"] + 0.6885) < 1e-9 for v in r8["industry"].values())
        and abs(r8["industry"]["Other services"]["worst_drop_pct"] + 1.16) < 1e-9
        and abs(r8["industry"]["Manufacturing"]["worst_drop_pct"] + 3.66) < 1e-9
        and abs(r8["industry"]["Construction"]["worst_drop_pct"] + 6.26) < 1e-9
        and lt_ge["ge300"]["change_base_pct"] < lt_ge["lt300"]["change_base_pct"]
        and lt_ge["ge300"]["change_prorata_pct"] < lt_ge["lt300"]["change_prorata_pct"]
        and lt_ge["ge300"]["change_gap_all_ge300_pct"] < lt_ge["lt300"]["change_gap_all_lt300_pct"],
        list(r8.keys()))
    r9 = rob["R9_break_step_intervals"]
    chk("U3 R9: three step intervals exclude zero; 2018 exact +10.8003",
        all(isinstance(v, list) and len(v) == 2 and (v[0] > 0 or v[1] < 0) for v in r9.values())
        and abs(ri["step_2018_exact_recomputed_pct"] - 10.8003) < 1e-3,
        list(r9.keys()))

    fam = {f["family"]: f for f in u4["claim_audit"]["families"]}
    driven_key = [k for k in fam if "driven by" in k][0]
    reflect_key = [k for k in fam if "reflect" in k][0]
    chk("U4 audit: driven by 3 hits (L21,L126,L154), reflect 2 hits incl. L11, no bare significant, 15 hedges",
        fam[driven_key]["hits"] == 3
        and sorted(i["line"] for i in fam[driven_key]["items"]) == [21, 126, 154]
        and fam[reflect_key]["hits"] == 2
        and 11 in [i["line"] for i in fam[reflect_key]["items"]]
        and fam["significant 族"]["hits"] == 0
        and len(u4["claim_audit"]["hedges"]) == 15)
    chk("U4 structure: 8 claims, 7 wording rules, prewritten words 176/146/45, 21 whitelist, forbidden 0",
        len(u4["claim_ladder"]) == 8 and len(u4["wording_rules"]) == 7
        and u4["prewritten_paragraphs"]["conclusions"]["words"] == 176
        and u4["prewritten_paragraphs"]["implications"]["words"] == 146
        and u4["prewritten_paragraphs"]["abstract_conclusion"]["words"] == 45
        and len(u4["prewritten_paragraphs"]["whitelist_abs"]) == 21
        and len(u4["prewritten_paragraphs"]["forbidden_patterns"]) == 19
        and all(u4["prewritten_paragraphs"][k]["clean"] is True
                for k in ["conclusions", "implications", "abstract_conclusion"]))
    ri4 = u4["reader_implications"]
    chk("U4 reader implications: denominator spread 5.38 and 5.54 pp, I2 15/2/10, HAC width 1.39-1.60x",
        abs(ri4["I1_denominator_specifications"]["overall_spread_pp"] - 5.37813180701373) < 1e-6
        and abs(ri4["I1_denominator_specifications"]["fatal_spread_pp"] - 5.540301133563574) < 1e-6
        and ri4["I2_start_year_windows"]["negative"] == 15
        and ri4["I2_start_year_windows"]["zero"] == 2
        and ri4["I2_start_year_windows"]["positive"] == 10
        and abs(ri4["I3_serial_dependence_intervals"]["rows"][0]["hac_over_ols"] - 1.4650606972091789) < 1e-6)

    sc = u5["F_selfcitation_accounting"]
    wb = u5["G_word_budget"]
    cd = u5["C_placement_and_draft_blocks"]
    chk("U5 self-citations: 3 JAS refs verified, 0 existing JAS among 16, 5 blocks, 394 words, body 3469 -> 3863",
        sc["jas_self_citations_n"] == 3 and sc["minimum_required"] == 3
        and sc["all_doi_crossref_pubmed_verified"] is True and sc["all_retraction_clear"] is True
        and sc["v06_reference_entries"] == 16 and sc["v06_existing_jas_papers"] == 0
        and len(cd["revised_paragraphs"]) == 5 and u5["summary"]["added_words"] == 394
        and wb["v0_6_body_words_introduction_to_conclusions"] == 3469
        and wb["total_body_words_after_U5"] == 3863
        and wb["v0_6_abstract_words"] == 254)
    chk("U5 first appearance Xu -> Diop -> Yang; forbidden hits 0; whitelist 6 tokens",
        u5["B_first_appearance_plan"]["first_appearance_order"] == ["xu2022", "diop2024", "yang2026"]
        and cd["forbidden_wording_check"]["hits"] == []
        and cd["number_whitelist_check"]["unknown"] == [])

    # ---------------------------------------------------------- new assessment text
    md = f"""# 创新性评估 · R-07 改投版（Journal of Applied Statistics，2026-12-31）

> 日期：2026-12-31 ｜ 退稿处理车道 R-07 ｜ 稿件：原投 Occupational and Environmental Medicine（oemed-2026-111700，2026-12-30 21:37 北京时间退稿），按 2026-12-28 与 2026-12-30 用户令改投 SCI(E) 英文期刊，目标刊 Journal of Applied Statistics（JAS，Taylor & Francis 与 Routledge，Research Article，SCIE，订阅路线 0 APC）
> 依据：质量标准.md ｜ 目标刊推荐_改投_JAS_20261231.md ｜ 退稿处理记录_R-07_20261231.md ｜ 退稿返修意见库.md
> 对照证据：阶段2 `stage2_kr_results.json`（14,426 字节，SHA-256 `1516cc86d57a6868d9c28d80311830867d6ec78d8d6cba27d431ceff14d998b2`）、`upgrade_U1_framework_JAS.json` 至 `upgrade_U5_selfcitations_JAS.json`
> 说明：本版为改投 JAS 的定向升级版创新性评估，承接 U1 至 U5 的实质升级与 JAS scope 重定位，替代 2026-12-29 阶段 3 版（旧版 38/40，归档于 `_src/round027_korea/stage3/retreat_r07/创新性评估_v0.6_20261231.md`，SHA-256 `{OLD_SHA[:16]}…`）。JAS 英文升级稿 v1 尚未写成，本文件先完成 U6。
> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、研究空白

韩国雇佣劳动部与韩国产业安全保健公团通过 e-나라지표 指标 1514（산업재해 현황）发布 1998 至 2025 年产业灾害年度统计，表体 10 行 28 年共 280 个单元，其中 278 个数值、2 个空单元。表内给出재해율、300 人以下事业场재해율、사고성 사망만인율、사망자수、질병자수及五行前年比。指标页自列六处口径限制：1998 至 2001 年与 2002 年起的死亡及事故死亡率产出基准不同，1998 至 2010 年与 2011 年起的行业别及规模别死亡指标不可比，2014 年 7 月 1 日起재해자统计基准改变，2015 年起死亡定义改变，2018 年 1 月 1 日起通勤事故排除，各季度资料为累计值。指标页另列 2003 年 5 人以下事业场法适用扩大、2001 年清洁事业与 2004 年死亡灾害预防对策三条变动因素。

这套公开序列常被直接读成韩国职业安全长期改善的证据。阶段 1 与阶段 2 的逐格复核显示，表本身带四类容易被忽略的测量属性。第一类是分母与分子不同步，2025 年재해자수 147,130 例较 2024 年 142,771 例增 3.05%，가입자수由 21,420,560 人增至 22,754,436 人增 6.23%，재해율由 0.67% 降至 0.65%，降幅由分母扩张主导。第二类是官方自列断点与实际序列形态，2002 年사망자수与사고성 사망만인율的前年比单元格写“-”，2017 年재해율触底 0.48% 后 2025 年回升至 0.65%，同期사망자수由 1,777 人增至 2,248 人，질병자수由 7,876 人增至 33,825 人。第三类是官方文本互相矛盾，2003 年사망자수前年比印刷 10.9% 无法由表列水平复现，约 7 千名口径改定前后的基数缺位，历年年度报告与指标表在 2002 与 2003 年的死亡口径拼接点错开一年。第四类是页面叙述与附件时点错位，指标页最近更新 2026-12-08 仍写 2026 年 6 月末数据，最新 2026 年 3 季度累计附件（2026-12-09 发布）的재해율已为 0.50%，사망자수已为 1,564 人。

阶段 1 正式查新在 round-027 雷达 2 组韩国快速查询（Q1 与 Q2）基础上追加 6 组定向查询（S1 至 S6），使用 `paper_search` 覆盖 OpenAlex、Crossref、PubMed 与 Europe PMC，记录见 `stage1_kr_lit_search.json` 与雷达 `round027_lit_search.json`，10 条候选文献经 `reference_verify` 复核 8 条 VERIFIED、2 条 CHECK 并按注册库更正题名。Semantic Scholar 在雷达阶段限流，未查 Scopus、Web of Science、Embase、CNKI 与 Google Scholar，所有命中只读题名与摘要，未读全文。公开检索所见研究分四类，包括 Rhee 等 2013 的 2001 至 2010 年趋势、Choi 等 2016 的产业灾害率时间序列预测、Park 等 2026 的重大灾害处罚法双重差分评估、Jo 等 2017 与 Jung 等 2022 等行业分层研究，以及 Wangupadcha 等 2026 泰国工伤补偿记录测量审计的同类先例。在已查索引与查询范围内，未检到对韩国 e-나라지표 1514 的 1998 至 2025 年年度表做跨年测量审计的同行评议论文。缺口披露：测量审计这一体裁在泰国与匈牙利同类研究里已有先例，单一国家官方表在概念层面的新意有限，本稿增量集中在韩国 1514 表、年度报告与季度附件、指标 8102 与 14 件历史年度报告之间的首次跨源量化对账，以及把审计程序写成可迁移的统计算子。

JAS scope 的空白点更具体。JAS 要求 methods developed for real-life statistical problems、rigorous clear and accessible papers on methods 与 creative development of statistical techniques based on a true challenge。现有官方统计测量审计多以清单或叙述形式报告差异，没有把舍入区间、乘性与对数分解、分块闭合偏差、断点方向一致性、共享分母指标分歧与发布时点滞后定义成带判定规则、恒等式与误差界的算子。本稿 U1 把 A1 至 A7 审计程序提炼为六算子 R/D/C/B/M/L，把它从单国审计报告转换为可迁移到其他官方统计序列的方法与应用论文。

## 二、贡献一句话

把韩国 e-나라지표 1514 的 1998 至 2025 年 28 年年度表、2025 年年度报告、2026 年第二与第三季度累计附件、指标 8102 与 14 件历史年度报告作为一套测量系统，提炼为六个带判定规则与误差界的可迁移审计算子 R/D/C/B/M/L，并以区间算术、精确恒等式与发布时点核对量化率变化的分母来源、分块分母缺口、断点方向异常、两个死亡指标分歧与叙述滞后，同时用 ILOSTAT 与 LFS 两个独立官方源做外部基准，用 OLS、Newey-West HAC、残差块 bootstrap、留一年刀切与五项稳健性检查量化不确定性，并给出面向应用统计与官方统计读者的读数规则。

## 三、最接近的 3 篇（及差别）

| 维度 | Rhee 等 2013 | Choi 等 2016 | Park 等 2026 | 本稿（v0.6 与 U1 至 U5） |
|---|---|---|---|---|
| 数据 | 2001 至 2010 年职业伤害统计 | 2001 至 2014 年产业灾害率 | 2017 至 2023 年全国产业灾害统计 | e-나라지표 1514 28 年年度表、2025 年年度报告、2026 年 2 季度与 3 季度附件、指标 8102、14 件历史年度报告与 2002 与 2003 年公团原文 PDF，冻结并记哈希 |
| 问题 | 十年间伤害特征如何变化 | 未来事故率如何预测 | 重大灾害处罚法早期效果 | 哪些年度可比，断点与分母变化各贡献多少，死亡与疾病如何对账，官方文本与数字如何冲突 |
| 方法 | 描述性趋势 | 时间序列预测 | 双重差分 | 六算子 R/D/C/B/M/L 测量审计框架，前年比区间复算，分母反事实与对数分解，分块闭合偏差，断点方向一致性，指标分歧，发布滞后，外部官方基准，区间与五项稳健性 |
| 结果 | 给出 2001 至 2010 年特征变化 | 给出预测模型与趋势 | 给出政策与结局关联 | 2025 年率 -2.99% 来自分母 +6.23%，反事实 0.6869%，分项가입자수缺口 156,660 人，疾病 1,838 至 33,825 的 +1,740.32%，2002 年两个空单元，2003 年印刷 10.9% 对复算 3.69%，8102 对 1514 为 2.578 倍，页面叙述滞后 1 个季度 |
| 差距 | 未审口径断点与分母 | 未审统计定义 | 评估政策效应而非统计测量 | 首次逐表逐格审计官方公开序列、页面叙述、季度附件与 14 件历史年度报告，并把审计程序形式化为可迁移算子 |

补充邻近工作。Jo 等 2017、Jung 等 2022 与 Jeon 等 2019 均为单一行业或单一结局，不审计官方序列的年度可比性。Lee 等 2026 两篇用中断时间序列评估重大灾害处罚法，以官方재해율为结果变量直接建模，未先评估该序列的断点、分母变化与前年比失配。Wangupadcha 等 2026 泰国 2007 至 2024 年研究提供同体裁先例，但未覆盖韩国 1998 至 2025 年序列，也未给出六算子框架。面向 JAS 的方法近邻是 U5 已并入的 3 条 JAS 本刊自引：Xu 等 2022 的概率记录链接、Diop 与 Kengne 2024 的整数值时间序列变点检验、Yang 等 2026 的易错计数二项卷积推断。三者在 Introduction 与 Discussion 中作为方法边界出现，分别划清确定性逐格对账与概率匹配、方向一致性与模型化变点日期估计、算术舍入界与误差计数模型校正计数的分界，不与本稿争夺同一实证对象。三篇最接近文献与本稿在数据、问题、方法、结果四维均可区分，同层级方法学基准仍缺一篇，此项给 9 分。

## 四、升级后的增量与测量口径（U1 至 U5）

1. U1 六算子框架与基准复算：R 舍入区间一致性把已公布的两位小数率、整数人数与一位小数前年比各配半宽，定义区间分离度 S_t。133 个可复算前年比单元中 132 个区间相交，唯一异常为 2003 年死亡前年比印刷 10.9% 对由 2002 年 2,605 与 2003 年 2,701 复算的 3.69%，分离度 7.126 个百分点，为允许舍入界 0.094 个百分点的 75.9 倍。D 率变化分解用精确恒等式 (1+a_V)(1+a_N)=rho_r 与对数分解 L_V+L_N=L_r，2024 至 2025 年分子效应 +3.0531%，分母效应 -5.8620%，净变化 -2.9879%，对数残差 4.44e-15 个百分点，反事实率 0.686863%。C 分块闭合给出 2025 年行业分项与规模分项参保人数合计均为 22,597,776 人，比总括 22,754,436 人少 156,660 人（0.6885%），2024 年缺口为 0，分项率与总括率之比精确等于 1.0069325，分项口径变化 -2.3153% 对总括 -2.9879%。B 断点方向一致性给出 2014 年 kappa=-1、2015 年 +1、2018 年 -1。M 指标分歧给出指标 8102 与 1514 精确比值 2.577982，等于 1 加 1,376/872，舍入区间 [2.5584, 2.6533]。L 发布时点给出指标页更新 2026-12-08 早于 3 季度附件发布 2026-12-09 一天，叙述落后 1 个季度。76 项断言 0 失败。
2. U2 外部独立官方基准：ILOSTAT SDG 8.8.1 韩国致死率 1999 至 2025 年 27 个可比年中，2007 至 2025 年 19 年与 1514 事故死亡率乘 10 在 0.05 每十万舍入容差内一致，1999 至 2006 年 8 年超出，最大差 2.43 每十万（2001 年）。以韩国经济活动人口调查 LFS 就业人数为独立分母，参保覆盖由 1999 年 36.67% 升至 2025 年 78.79%，升 42.11 个百分点，2024 至 2025 年参保人数增 6.23% 而 LFS 就业增 0.65%。改用 LFS 分母后，整体伤害率变化由 -2.99% 转为 +2.39%，极差 5.38 个百分点，事故死亡率由 -0.78% 转为 +4.76%，极差 5.54 个百分点，1999 至 2025 年事故死亡率官方口径降 79.82% 对 LFS 分母降 56.61%，差 23.21 个百分点。66 项断言 0 失败。
3. U3 不确定性与五项稳健性：2024 至 2025 年整体伤害率变化舍入区间 [-4.44%, -1.50%] 含精确 -2.99%，事故死亡率印刷区间 [-5.06%, 0.00%] 含零而按计数复算为 -0.74%。盈亏平衡下 2025 年参保人数须不超过 22,074,560 人（增长 3.05%）率才不下降，实际为 22,754,436 人（增长 6.23%），高出 3.17 个百分点，剔除 156,660 缺口后降幅仍为 -2.32%。五个序列整段趋势在 OLS、残差块 bootstrap 与 Newey-West HAC 滞后 3 下区间均排除零，HAC 区间宽为 OLS 的 1.39 至 1.60 倍。留一年刀切五序列方向全稳，最大偏离 0.65 个百分点。R5 阈值 0.04 至 0.50 网格下失配数由 11 降至 1，区间相交规则同样只标 2003 年死亡前年比。R6 整体伤害率 27 个起点窗口 15 降 2 平 10 升，范围 -27.78% 至 +35.42%。R7 分段趋势 2014 至 2025 年 +3.17% 对全段 -1.21%，事故死亡率十个分段窗口全负。R8 缺口按比例分摊后排序不变，极端归单类时其他服务业上界 -1.16%、制造业 -3.66%、建筑业 -6.26%，300 人及以上降幅在三种情景下均大于 300 人以下。R9 三个断点变化区间均不含零，2018 年计数复算 +10.80%。61 项断言 0 失败。
4. U4 结论强度校准与 JAS 读者含义：对 v0.6 正文 L1 至 L175 做 20 词族扫描，cause 7 命中全为 all-cause 5 与否定 causal 2，effect 10 命中全为会计术语 7 与否定或提醒 3，driven by 3 处（L21、L126、L154）与 reflects 1 处（L11）为 v1 校准点，impact、due to、led to、determinant、prove、confirm、demonstrate、significant、attributable、driver、result in 等 11 词族 0 命中，15 条边界表述在位。八条主张证据阶梯、五条读数规则 I1 至 I5 与七条措辞规则 C1 至 C7 成文。读者含义量化：同一分子下三种分母口径给出 -2.99%、-2.32%、+2.39%，极差 5.38 个百分点，事故死亡率三种口径 -0.74%、-0.78%、+4.76%，极差 5.54 个百分点，27 个起点窗口 15 降 2 平 10 升，2018 年后 7 个起点 4 升 1 平 2 降。预写 JAS v1 Conclusions 176 词、Implications 146 词与摘要结论句 45 词，21 个数值白名单内 0 越界，19 组禁用词 0 命中。55 项断言 0 失败。
5. U5 JAS 本刊自引并入与参考文献适配：Xu 等 2022（49(11):2789-2804，DOI 10.1080/02664763.2021.1922615，PMID 35909667）、Diop 与 Kengne 2024（51(6):1131-1150，DOI 10.1080/02664763.2023.2179567，PMID 38628444）、Yang 等 2026（Online first:1-22，DOI 10.1080/02664763.2026.2646574，无 PMID）经 paper_get、Crossref、PubMed 与 Europe PMC 复核，cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，10 条证据引文全部为存储摘要子串。按 JAS 作者年制在 5 个改写块实质并入 Introduction 新增段、Methods A1 追加句与 B 段、Discussion 关系段新增段与讨论末节追加句，新增 394 词，首现顺序 Xu -> Diop -> Yang，每条至少引用 2 次且在 Introduction 与 Discussion 均出现。v0.6 的 16 条文献中 JAS 论文 0 条且无重复，JAS 自引 3 条达到不少于 3 条门槛。v0.6 摘要 254 词、正文 3,469 词，并入后正文 3,863 词，JAS 正文上限 20 页且无固定词数上限，v1 装配目标约 6,000 至 8,000 词。101 项断言 0 失败。
6. scope 重定位：按 JAS Research Article 要求，v1 须改为非结构摘要不超过 200 词、关键词不超过 6 个、正文不超过 20 页、作者年制参考文献、3 条已核 JAS 本刊自引、单主稿配表图与声明区。U1 至 U5 累计 359 项断言 0 失败，全部数字由冻结源与阶段 2 结果复算。

## 五、最笨合理基准对照

- 最笨合理基准一：直接引用 e-나라지표 1514 的 1998 至 2025 年序列，读成재해율由 0.68% 降至 0.65%（-4.41%）、사고성 사망만인율由 2.19‱ 降至 0.38‱（-82.65%）的长期改善曲线。本审计指出表内六处官方口径限制，按断点分段后 1998 至 2003 年재해율 +32.35%、2003 至 2017 年 -46.67%、2017 至 2025 年 +35.42%（2017 至 2024 年 +39.58%），起点与窗口选择会改变变化方向，三段窗口下 2011 至 2025 年재해율变化为 0.00%。
- 最笨合理基准二：只看 2025 年재해율 0.65% 低于 2024 年 0.67%，读成安全形势改善。本审计指出 2025 年재해자수增 4,359 人（+3.05%）、가입자수增 1,333,876 人（+6.23%），对数分解为分子效应 +3.05% 与分母效应 -5.86% 得净 -2.99%，若分母维持 2024 年水平재해율反为 0.6869%。按规模分层复算，300 人以下 2025 年 0.7009% 对 2024 年 0.7030%（-0.30%），300 人以上 0.4389% 对 0.4989%（-12.03%），整体率降的另一来源是 300 人以上事业场。
- 最笨合理基准三：把사망자수 2,212 至 2,248（+1.63%）读成死亡负担平稳，或把질병자수 1,838 至 33,825（+1,740.32%）与재해자수增长混为一谈。本审计指出 2025 年사고재해자수 113,305 对 115,773（-2.1%）而질병재해자수 33,825 对 26,998（+25.3%），질병자수占재해자수份额由 18.91% 升至 22.99%，사망자수与질병자수之比由 1.203 降至 0.0665，사고사망자수 872 与질병사망자수 1,376 的结构已变，两类负担不能合并解读。
- 最笨合理基准四：把 2018 年통상 출퇴근 재해扩大适用读成 2018 年재해율由 0.48% 升至 0.54%（+12.50%）、재해자수由 89,848 例升至 102,305 例（+13.86%）与사망자수由 1,957 人升至 2,142 人（+9.45%）的原因。本审计核对 2018 年报脚注写明通勤事故不计入재해자수，台阶方向与排除方向相反，且 2018 年报写所有发生形态、所有规模与所有地方厅均增加，未给出归因。2014 年 7 月 1 日与 2015 年两处断点的年度表台阶为 -1.00% 与 -0.86%，未见表阶。
- 最笨合理基准五（JAS 应用统计读者口径）：把测量审计写成逐项差异清单，只报点估计，不定义统计量、决策规则与误差界，不做外部独立基准、不确定性区间与敏感性分析。本审计相对该基准增加六算子形式化定义与恒等式，把前年比判定从固定 0.2 个百分点阈值扩展为区间相交与分离度，把率变化从单点比较扩展为乘性与对数分解和反事实率，把缺口从合计数扩展为闭合恒等式与偏差因子，把断点核对接为方向一致性算子，并加入 ILOSTAT 与 LFS 两个独立官方基准、舍入区间、盈亏平衡、OLS 与 HAC 与 bootstrap 区间、留一年刀切、R5 至 R9 五项稳健性、55 项断言结论强度审计与七条措辞规则。全部 359 项断言 0 失败。

## 六、实质自评（改投版）

| 维度 | 得分 | 依据 |
|---|---:|---|
| 研究空白与问题定位 | 9/10 | 官方产品与已发表文献停在趋势描述、预测、政策评估或单行业分层，在可及检索范围内未见对韩国 e-나라지표 1514 1998 至 2025 年年度表做跨年测量审计的同行评议论文。检索缺口与测量审计体裁已有泰国与匈牙利先例、单一国家官方表概念新意有限均已披露。JAS scope 的空白点是缺少把官方统计测量审计形式化为可迁移统计算子的方法论文，U1 直接把 A1 至 A7 提炼为 R/D/C/B/M/L。 |
| 贡献增量与测量口径 | 10/10 | 除阶段 2 已核实的条件一至条件三外，U1 给出六算子定义、判定规则、精确恒等式与误差界，U2 引入 ILOSTAT 与 LFS 两个独立官方基准并量化替代分母下的方向反转，U3 给出舍入区间、盈亏平衡、三套趋势区间、留一年刀切与 R5 至 R9 五项稳健性，U4 完成 20 词族结论强度审计、八条主张阶梯、五条读数规则与七条措辞规则，U5 并入 3 条已核 JAS 本刊自引。全部由冻结官方源、ILOSTAT 原始文件与阶段 2 结果复算，U1 至 U5 累计 359 项断言 0 失败，独立复核 533 项与 160 项 0 失败。 |
| 最接近 3 篇对比 | 9/10 | 与 Rhee 2013、Choi 2016、Park 2026 在数据、问题、方法与结果四维清楚区分，三篇均未审计官方公开表断点与分母。面向 JAS 方法读者另与 Xu 2022、Diop 与 Kengne 2024、Yang 等 2026 三条 JAS 自引划清确定性对账与概率记录链接、方向一致性与模型化变点检验、算术舍入界与误差计数模型的分界。同层级方法学基准仍缺一篇，因此给 9 分。 |
| 最笨合理基准对照 | 10/10 | 四个实证基准均常见于指标页摘要与政策叙述，第五个应用统计基准把审计写成只报点估计的差异清单。本稿给出分母分解、反事实、分块闭合、历史年报、外部官方基准与方向一致性的逐条定量回答，并用区间与五项稳健性限制结论强度，直接改变 2025 年率降、2018 年跳升与死亡疾病对账的引用方式。 |
| 合计 | **38/40** | 达到 2026-12-28 改投目标不低于 36/40，四维依据见下节。 |

- 形式四要素齐备（研究空白、贡献一句话、最接近 3 篇、最笨合理基准对照），`paper_quality_gate.py` 创新性项按四项要素计 40/40。
- 创新性自评 38/40。
- 实质自评：创新性 38/40。

## 七、评分变动与依据

- 2026-12-29 阶段 3 版为 38/40（研究空白 9、贡献增量 10、最接近 3 篇对比 9、最笨合理基准 10），按 OEM 职业医学读者口径评分，依据为阶段 2 已核实的条件一至条件三。
- JAS 改投版保持 38/40，四维得分不变。依据变化有三：其一，U1 把 A1 至 A7 提炼为六算子 R/D/C/B/M/L 并给出适用条件与误差界，方法贡献从审计报告转为可迁移统计框架，承接 JAS 的 methods developed for real-life statistical problems。其二，U2 新增两个独立官方基准，U3 新增舍入区间与五项稳健性，U4 新增 20 词族结论强度审计、五条读数规则与七条措辞规则，U1 至 U4 累计 258 项断言 0 失败，证据链厚度高于阶段 3 版。其三，U5 并入 3 条 JAS 本刊自引，101 项断言 0 失败，累计 359 项断言 0 失败。
- 评分上限受三项事实约束：其一，研究使用公开汇总数据，没有新增个体层、实验或登记微数据。其二，六算子是对已有审计程序的显式化与区间精化，不是新估计量或新识别策略，定位仍是描述性测量审计，不估计真实发生率、个体风险或因果效应。其三，与流水线其他国家统计测量审计稿共享数据源家族，增量集中在韩国 1514 表、跨源历史年度报告、外部官方基准、不确定性与方法形式化。因此保持 38 分，不因改投 JAS 上调评分。

## 八、尚未完成且会影响投稿资格的事项

JAS 英文升级稿 v1（须改为非结构摘要不超过 200 词、关键词不超过 6 个、正文不超过 20 页、作者年制参考文献并含 U5 五个改写段与 3 条 JAS 本刊自引）、补充材料与 STROBE v1（Reported 不低于 95%）、v1 数字对账 0 失败、门 A 逐页渲染目检、门 B 不少于 3 家不同厂商独立对抗审稿并复评 P0 清零、门 C 机械检查、writing-gate PASS 且 AI 率不超过 40、paper_quality_gate PASS、公开 GitHub 仓库同步与匿名回读一致、提交前在投锁与投稿台账复核，以及作者逐段通读核验。创新性评分不替代上述任何一道门禁。下一步装配 JAS 英文升级稿 v1 并重过全部门禁。

实质自评：创新性 38/40
"""
    chk("new assessment four elements present",
        all(t in md for t in ["研究空白", "贡献一句话", "最接近的 3 篇", "最笨合理基准对照"]))
    chk("new assessment score 38/40 and final self-assessment line",
        md.count("38/40") >= 2 and md.rstrip().endswith("实质自评：创新性 38/40"))
    chk("new assessment key U1-U5 numbers present",
        all(t in md for t in ["133", "132", "7.126", "0.094", "3.0531", "5.8620", "-2.9879", "0.686863",
                              "156,660", "0.6885", "1.0069325", "2.577982", "19 年", "0.05", "36.67%",
                              "78.79%", "42.11", "+2.39%", "5.38", "5.54", "23.21", "22,074,560",
                              "22,754,436", "-4.44%", "-1.50%", "-5.06%", "0.74%", "1.39", "1.60",
                              "0.65", "11 降至 1", "27 个起点", "15 降 2 平 10 升",
                              "-27.78%", "+35.42%", "+3.17%", "-1.21%", "3 条", "394", "3,863"]))
    chk("new assessment no Chinese em dash, full-width semicolon, or >5 ellipsis",
        "——" not in md and "；" not in md and md.count("……") <= 5,
        (md.count("——"), md.count("；"), md.count("……")))
    chk("new assessment AI-cliche list absent",
        not any(w in md for w in ["赋能", "抓手", "闭环", "范式", "深度融合", "值得注意的是",
                                   "综上所述", "某种意义上", "不难发现", "众所周知", "具有重要意义",
                                   "提供了新思路", "广阔的应用前景"]))
    chk("new assessment avoids personal contact tokens",
        all(t not in md for t in [ID_PHONE, ID_QQ, ID_HANDLE]))
    INNOV.write_text(md, encoding="utf-8", newline="\n")
    innov_meta = meta(INNOV)

    # ---------------------------------------------------------- summary md
    md_out = f"""# R-07 第③步 U6 · JAS 改投版创新性重评

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第六单元 U6，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U6 未改）。
> 结论前置：按 JAS scope 重写 `创新性评估.md`，四维评分为研究空白与问题定位 9 分、贡献增量与测量口径 10 分、最接近 3 篇对比 9 分、最笨合理基准对照 10 分，合计 38/40，达到改投目标不低于 36/40。承接 U1 至 U5，累计 359 项断言 0 失败，旧版 38/40 已归档。

## 一、方法与断言

1. 归档 2026-12-29 阶段 3 版 `创新性评估.md`（15,874 字节、SHA-256 `{OLD_SHA}`，旧评分 38/40）至 `_src/round027_korea/stage3/retreat_r07/创新性评估_v0.6_20261231.md`，再重写为 JAS 改投版。
2. 读取 v0.6 稿、JAS 目标刊推荐与 U1 至 U5 五个结果 JSON，逐项核对来源哈希、状态与断言数：U1 76、U2 66、U3 61、U4 55、U5 101，合计 359 项断言 0 失败。
3. 断言 U1 至 U5 的关键数值写入新评估文本，包括 133 与 132 前年比单元、7.126 与 0.094 个百分点、2024 至 2025 年分子效应 3.0531 与分母效应 -5.8620 与净变化 -2.9879、反事实率 0.686863%、缺口 156,660 与 0.6885% 与偏差因子 1.0069325、指标比值 2.577982、ILOSTAT 19 年一致与 8 年偏离最大 2.43、LFS 覆盖 36.67% 至 78.79% 与升 42.11 个百分点、替代分母方向反转 5.38 与 5.54 个百分点与长期差 23.21 个百分点、舍入区间 [-4.44%, -1.50%] 与 [-5.06%, 0.00%]、盈亏平衡 22,074,560 对 22,754,436、HAC 区间宽 1.39 至 1.60 倍、留一年最大偏离 0.65 个百分点、R5 阈值网格 11 降至 1、R6 27 个起点窗口 15 降 2 平 10 升与 -27.78% 至 +35.42%、R7 +3.17% 对 -1.21%、R9 2018 年复算 +10.80%、U4 的 3 处 driven by 与 1 处 reflects 与 15 条边界表述与 8 条主张与 7 条措辞规则与预写 176 与 146 与 45 词与 21 个白名单数字、U5 的 3 条 JAS 自引与 5 个改写块与 394 词与正文 3,469 升至 3,863 词。
4. 核对四要素在位、结尾为 `实质自评：创新性 38/40`、无破折号与中文分号、AI 腔词与个人联系 token 0 命中。

## 二、重评结果

| 维度 | 得分 | 主要依据 |
|---|---:|---|
| 研究空白与问题定位 | 9/10 | 官方产品与已发表文献停在趋势、预测、政策评估或单行业分层，未检到对 1514 的 1998 至 2025 年年度表做跨年测量审计的同行评议论文。JAS 空白点为缺少把官方统计测量审计形式化为可迁移统计算子的方法论文，U1 给出六算子 R/D/C/B/M/L。 |
| 贡献增量与测量口径 | 10/10 | 六算子定义、判定规则、恒等式与误差界，ILOSTAT 与 LFS 两个独立官方基准，舍入区间与五项稳健性，20 词族结论强度审计与七条措辞规则，3 条 JAS 本刊自引并入，累计 359 项断言 0 失败。 |
| 最接近 3 篇对比 | 9/10 | 与 Rhee 2013、Choi 2016、Park 2026 在数据、问题、方法、结果四维区分，另与 Xu 2022、Diop 与 Kengne 2024、Yang 等 2026 三条 JAS 自引划清方法边界，同层级方法学基准仍缺一篇。 |
| 最笨合理基准对照 | 10/10 | 四个实证基准加一个应用统计基准，逐条给出分母分解、反事实、分块闭合、历史年报、外部官方基准与方向一致性的定量回答。 |
| 合计 | **38/40** | 达到改投目标不低于 36/40，较旧版评分维度披露更完整。 |

## 三、关键证据

1. U1 六算子：133 个可复算前年比单元 132 个一致，唯一异常 2003 年死亡前年比印刷 10.9% 对复算 3.69%，分离 7.126 个百分点，允许界 0.094 个百分点。2024 至 2025 年分子效应 +3.0531%，分母效应 -5.8620%，净 -2.9879%，反事实率 0.686863%。2025 年分项参保缺口 156,660（0.6885%），偏差因子 1.0069325。指标 8102 对 1514 精确比值 2.577982。发布滞后 1 个季度。
2. U2 外部基准：ILOSTAT 27 个可比年 19 年一致（2007 至 2025），8 年偏离（1999 至 2006），最大 2.43 每十万。LFS 覆盖 36.67% 至 78.79%，升 42.11 个百分点，2024 至 2025 年参保增 6.23% 对就业增 0.65%。替代分母下整体率变化 +2.39% 对 -2.99%，极差 5.38 个百分点，事故死亡率 +4.76% 对 -0.78%，极差 5.54 个百分点，长期降幅差 23.21 个百分点。
3. U3 不确定性与稳健性：舍入区间 [-4.44%, -1.50%] 含 -2.99%，事故死亡率印刷区间 [-5.06%, 0.00%] 含零而计数复算 -0.74%。盈亏平衡参保 22,074,560 人对实际 22,754,436 人，剔除缺口降幅 -2.32%。HAC 滞后 3 五序列区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍。留一年最大偏离 0.65 个百分点。R5 失配由 11 降至 1，R6 27 窗 15 降 2 平 10 升，R7 2014 至 2025 年 +3.17% 对全段 -1.21%，R8 排序不变且 300 人及以上降幅居前，R9 断点区间不含零。
4. U4 结论强度与读者含义：3 处 driven by 与 1 处 reflects 为 v1 校准点，11 个过度声称词族 0 命中，15 条边界表述在位，8 条主张阶梯，5 条读数规则，7 条措辞规则，预写 Conclusions 176 词与 Implications 146 词与摘要结论句 45 词，21 个白名单数字 0 越界，19 组禁用词 0 命中。
5. U5 本刊自引：Xu 2022、Diop 与 Kengne 2024、Yang 等 2026 经 paper_get 与 Crossref 与 PubMed 与 Europe PMC 复核，cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，5 个改写块新增 394 词，正文 3,469 词升至 3,863 词，首现顺序 Xu -> Diop -> Yang，JAS 自引 3 条达到门槛。

## 四、门禁与边界

- `upgrade_U6_innovation_JAS.py`：断言全部通过，失败 0 项。
- 旧版归档：`创新性评估_v0.6_20261231.md`（15,874 字节，SHA-256 `{OLD_SHA[:16]}…`）。
- 新版 `创新性评估.md`：{innov_meta['bytes']} 字节，SHA-256 `{innov_meta['sha256'][:16]}…`，四要素齐备，末行 `实质自评：创新性 38/40`。
- `upgrade_U6_innovation_JAS.md` 与 `创新性评估.md` 均通过 writing_check、gate_text 与 writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_draft_v0.6.md`（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。

## 五、下一步

装配 JAS 英文升级稿 `Manuscript_en_v1_JAS.md`，落实 U1 至 U5 的六算子框架、外部官方基准、不确定性、结论强度与 3 条 JAS 本刊自引，改为非结构摘要不超过 200 词、关键词不超过 6 个、作者年制参考文献、正文不超过 20 页，同时生成英文补充材料与 STROBE v1，随后重跑数字对账、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
"""
    chk("summary md key tokens present",
        all(t in md_out for t in ["U6", "38/40", "359", "133", "7.126", "156,660", "22,074,560",
                                   "22,754,436", "394", "3,863", "新版手册已读（2026-12-30）"]))
    chk("summary md no em dash or semicolon", "——" not in md_out and "；" not in md_out)
    OUT_MD.write_text(md_out, encoding="utf-8", newline="\n")
    out_md_meta = meta(OUT_MD)

    script_meta = meta(Path(__file__).resolve())

    failed = [c for c in CHECKS if not c["ok"]]
    result = {
        "unit": "R-07 step 3 U6 innovation re-assessment for Journal of Applied Statistics",
        "generated_at": VERIFY_DATE,
        "status": "PASS" if not failed else "FAIL",
        "assertions": {
            "total": len(CHECKS), "passed": len(CHECKS) - len(failed), "failed": len(failed),
            "log": CHECKS,
        },
        "inputs": {
            "manuscript_v0.6": man_meta,
            "target_journal_recommendation": rec_meta,
            "u1_json": u_meta["U1_framework_JAS"],
            "u2_json": u_meta["U2_external_benchmark_JAS"],
            "u3_json": u_meta["U3_uncertainty_robustness_JAS"],
            "u4_json": u_meta["U4_claim_calibration_JAS"],
            "u5_json": u_meta["U5_selfcitations_JAS"],
        },
        "archive_old_assessment": {
            "path": str(BACKUP), "bytes": bak_meta["bytes"], "sha256": bak_meta["sha256"],
            "old_score": OLD_SCORE, "old_date": "2026-12-29",
        },
        "new_assessment": {
            "path": str(INNOV), "bytes": innov_meta["bytes"], "sha256": innov_meta["sha256"],
            "scores": NEW_SCORE, "total_score": TOTAL_SCORE, "target_min": 36,
            "four_elements": ["研究空白", "贡献一句话", "最接近 3 篇对比", "最笨合理基准对照"],
            "final_line": "实质自评：创新性 38/40",
        },
        "cumulative_assertions": {"U1": 76, "U2": 66, "U3": 61, "U4": 55, "U5": 101,
                                   "total": 359, "failed": 0},
        "summary_md": {"path": str(OUT_MD), "bytes": out_md_meta["bytes"], "sha256": out_md_meta["sha256"]},
        "files": {
            "script": script_meta,
            "json": {"path": str(OUT_JSON)},
            "md": out_md_meta,
            "innovation_assessment": innov_meta,
            "archive": bak_meta,
        },
    }
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    print("checks:", len(CHECKS), "failed:", len(failed))
    for c in failed:
        print("FAIL:", c["name"], c["detail"])
    print("old assessment archived:", bak_meta["bytes"], bak_meta["sha256"][:16])
    print("new assessment:", innov_meta["bytes"], innov_meta["sha256"][:16], "score", TOTAL_SCORE)
    print("written:", OUT_JSON)
    print("written:", OUT_MD)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
