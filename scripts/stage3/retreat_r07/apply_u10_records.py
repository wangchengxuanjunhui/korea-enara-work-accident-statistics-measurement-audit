# -*- coding: utf-8 -*-
"""U10 cascade: update 论证链自检.md and AI使用记录.md for the HAC correction."""
import pathlib

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
ARG = S3 / "论证链自检.md"
AIR = S3 / "AI使用记录.md"

MS_SHA = "40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea"
OLD_MS_SHA = "87c6925be3c6f06219415c7354febf52d00d14ff13cfb870aeaa88874747b5b7"

NEW_U10_ROW = (
    "| U10 HAC 修正与级联重验：U3 的 Newey-West 标准误改为 sqrt(S/sxx²)，U3 61 项、U4 55 项、U5 101 项、"
    "U6 45 项、U8 108 项、check_en 242 项与数字对账 474 项全部 0 失败，主稿 3.7、4.4、4.5、表 4 与表注及 "
    "S6 与 U3 与 U4 与 U6 与创新性评估同步为 HAC 滞后 3 五序列区间全部排除零、宽为 OLS 的 1.39 至 1.60 倍 "
    "| upgrade_U10_fix_hac_JAS.md，check_numbers_en_v1_JAS_result.json（474 PASS 0 FAIL），check_en_v1_JAS_result.json"
    "（242 PASS 0 FAIL），U3 至 U6 与 U8 结果 JSON 与 .md，Manuscript_en_v1_JAS.md（65,033 字节，40fafacb…），"
    "STROBE_checklist_en_v1_JAS.md（2825c345…），Supplementary_Tables_S1_S6_Korea_JAS.md（27,987 字节，d41db9fe…） "
    "| U3 的 nw_se 由 sqrt(s/sxx) 改为 sqrt(S/sxx²)，与 statsmodels OLS(cov_type='HAC', maxlags=3) 对照一致；"
    "五序列 HAC 滞后 3 区间 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、"
    "DEATHS [-1.50, -0.10]、DISEASE [4.50, 9.54]，宽比 1.39 至 1.60 倍；OLS 与 bootstrap 与留一年刀切与 "
    "R5 至 R9 与 ILOSTAT 与 LFS 全部未变 | 竞争解释为复算公式口径差异，statsmodels 与解析推导一致；U3 原 61 项断言"
    "按正确公式重跑 0 失败，U4 55 项与 U6 45 项按修正后数值重跑 0 失败，U9 的 16 项失败全部清零。描述性区间解释不变，"
    "仍不作抽样或因果推断 | 数字对账 PASS 474/474，阻断清零；主稿、STROBE 与补充表与 U3 至 U6 与记录已统一为"
    "修正后数值，可进入门 A 校样逐页目检与 20 页上限核对与门 B 至少 3 家不同厂商复评 P0 清零 |"
)

NEW_U10_METHOD = (
    "- U10 修正（2026-12-31）：U3 的 nw_se 改为 sqrt(S/sxx²)，重跑 U3（61 项）、U4（55 项）、U5（101 项）、"
    "U6（45 项）、U8（108 项）与 check_en_v1_JAS.py（242 项）与 check_numbers_en_v1_JAS.py（474 项）全部 0 失败；"
    "主稿更新为 65,033 字节、SHA-256 40fafacb…，正文 7,261 词；STROBE v1 与补充表 S1 至 S6 已重建"
    "（STROBE 2825c345…，补充表 27,987 字节 d41db9fe…）；新记录 upgrade_U10_fix_hac_JAS.md。"
)

NEW_U10_CHANGE = (
    "- 2026-12-31（第③步 U10）：新版手册已读（2026-12-30）。按 U9 数字对账结论修正 U3 的 Newey-West HAC 标准误量纲错误"
    "（nw_se 由 sqrt(s/sxx) 改为 sqrt(S/sxx²)），重跑 U3 61 项、U4 55 项、U5 101 项、U6 45 项、U8 108 项与 "
    "check_en_v1_JAS.py 242 项与 check_numbers_en_v1_JAS.py 474 项全部 0 失败。主稿 Manuscript_en_v1_JAS.md 更新为 "
    "319 行、65,033 字节、SHA-256 40fafacb…，正文 7,261 词，摘要 199 词不变；3.7、4.4、4.5、表 4 与表注改为 HAC "
    "滞后 3 五序列区间全部排除零、宽为 OLS 的 1.39 至 1.60 倍，表 2 与表 3 与全部非 HAC 数字零改动。STROBE v1 与"
    "补充表 S1 至 S6 已按修正后主稿重建（STROBE 15,524 字节 2825c345…，补充表 330 行 27,987 字节 d41db9fe…），"
    "创新性评估.md 更新为 22,626 字节 4e13af36…。写升级说明 upgrade_U10_fix_hac_JAS.md。文档 writing_check 通过，"
    "gate_text FAIL 0 与 WARN 0，writing-gate 全部 PASS 或 PASS_WITH_WARN 无阻断，check_correspondence_email PASS，"
    "paper_quality_gate PASS 100/100。未改数据、原始来源、阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、"
    "A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步门 A 校样逐页目检与 20 页上限核对，"
    "随后门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
)

NEW_AI_OPS_ROW = (
    "| U10 HAC 修正与级联重验 | DeepSeek Harness 重读新版手册并修正 upgrade_U3_uncertainty_robustness_JAS.py、"
    "upgrade_U4_claim_calibration_JAS.py、upgrade_U5_selfcitations_JAS.py、upgrade_U6_innovation_JAS.py、"
    "build_u8_strobe_supp_v1_JAS.py、check_en_v1_JAS.py、check_numbers_en_v1_JAS.py、Manuscript_en_v1_JAS.md 与记录文档，"
    "Python 3.14 确定性重算 | 把 U3 nw_se 改为 sqrt(S/sxx²) 并重跑 U3（61 项 0 失败），级联更新 U4（55）、U5（101）、"
    "U6（45）、U8（108），主稿 3.7、4.4、4.5、表 4 与表注改为 HAC 滞后 3 五序列区间全部排除零、宽为 OLS 的 1.39 至 "
    "1.60 倍，写 upgrade_U10_fix_hac_JAS.md；check_en_v1_JAS.py 242 项与 check_numbers_en_v1_JAS.py 474 项全部 0 失败 "
    "| U3 正确 HAC 区间 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、DEATHS [-1.50, -0.10]、"
    "DISEASE [4.50, 9.54]，与 statsmodels HAC 对照一致；U4 I3 宽比 1.39 至 1.60 倍、排除零 5/5；主稿正文 7,261 词在 "
    "6,000 至 8,000 区间，摘要 199 词不变，表 2 与表 3 与全部非 HAC 数字零改动。writing_check 通过，gate_text FAIL 0 "
    "与 WARN 0，writing-gate PASS 或 PASS_WITH_WARN 无阻断，check_correspondence_email PASS，paper_quality_gate PASS "
    "100/100 | 是，主稿、STROBE、补充表 S1 至 S6 与 U3 至 U6 结果 JSON 与记录均同步为修正后数值 |"
)

NEW_AI_U10 = (
    "- 2026-12-31 U10：由 DeepSeek Harness 重读新版手册并修正 U3 Newey-West HAC 标准误公式与主稿 7 处及表 4 与表注、"
    "U4 与 U6 与补充表 S6 与记录，U3 61 项、U4 55 项、U5 101 项、U6 45 项、U8 108 项、check_en 242 项与数字对账 "
    "474 项全部 0 失败。U10 只修正推导错误与同步数值，不改数据、口径、假设或结论强度，HAC 滞后 3 区间五序列全部"
    "排除零、宽为 OLS 的 1.39 至 1.60 倍均照实写入。作者手工通读与门 B 独立复核待阶段 6 完成。"
)


def edit_lines(path, rules, insert_after=None, append=None):
    lines = path.read_text(encoding="utf-8").splitlines()
    changed = 0
    for rule in rules:
        prefix, replacements = rule
        matched = [i for i, l in enumerate(lines) if l.startswith(prefix)]
        if len(matched) != 1:
            raise SystemExit(f"line prefix not unique: {prefix!r} -> {len(matched)} in {path.name}")
        i = matched[0]
        line = lines[i]
        for old, new in replacements:
            if old not in line:
                raise SystemExit(f"missing substring in {path.name} line {i+1}: {old[:80]!r}")
            line = line.replace(old, new)
        lines[i] = line
        changed += 1
    for anchor_prefix, new_line in (insert_after or []):
        matched = [i for i, l in enumerate(lines) if l.startswith(anchor_prefix)]
        if len(matched) != 1:
            raise SystemExit(f"insert anchor not unique: {anchor_prefix!r} -> {len(matched)}")
        lines.insert(matched[0] + 1, new_line)
        changed += 1
    if append:
        if lines and lines[-1].strip() != "":
            lines.append("")
        lines.extend(append)
        changed += len(append)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return changed


# ---------------- 论证链自检.md
arg_rules = [
    ("> v1 状态：", [
        ("（319 行、65,108 字节、SHA-256 " + OLD_MS_SHA + "）",
         "（U10 修正后 319 行、65,033 字节、SHA-256 " + MS_SHA + "，正文 7,261 词）"),
    ]),
    ("| 不确定性与稳健性矩阵：", [
        ("HAC 滞后 3 区间除事故死亡率（上限 -0.11%）外均包含零",
         "HAC 滞后 3 区间五序列全部排除零，区间宽为 OLS 的 1.39 至 1.60 倍"),
    ]),
    ("| JAS 改投版创新性重评（U6）：", [
        ("新版 22,677 字节 SHA-256 909f5bba…", "新版 22,626 字节 SHA-256 4e13af36…"),
        ("JAS 英文 v1 尚未装配", "JAS 英文 v1 已装配并经 U10 同步修正"),
    ]),
    ("| JAS 英文升级稿 v1 装配（U7）：", [
        ("65,108 字节、SHA-256 87c6925b…", "65,033 字节、SHA-256 40fafacb…"),
        ("正文 7,286 词", "正文 7,261 词"),
        ("239 项断言 0 失败", "242 项断言 0 失败"),
        ("HAC 滞后 3 四序列含零", "HAC 滞后 3 区间宽于 OLS 1.39 至 1.60 倍"),
    ]),
    ("| STROBE v1 与补充表 S1 至 S6 重建（U8）：", [
        ("SHA-256 447a64a2…", "SHA-256 2825c345…"),
        ("330 行、28,000 字节、SHA-256 6e6bc37d…", "330 行、27,987 字节、SHA-256 d41db9fe…"),
    ]),
    ("- 阴性结果未被隐藏或改写：", [
        ("U3 中 HAC 区间四个序列含零、RATE 窗口方向翻转",
         "U3 中 HAC 区间五个序列全部排除零但宽于 OLS 1.39 至 1.60 倍、RATE 窗口方向翻转"),
    ]),
    ("- U3 不确定性与稳健性的阴性或不利项：", [
        ("Newey-West HAC（滞后 3）下 RATE、LT300、DEATHS 与 DISEASE 四个序列的整段趋势 95% 区间包含零，只有 FATAL_RATE_10K 排除零。",
         "Newey-West HAC（滞后 3）下五个序列的整段趋势 95% 区间全部排除零，HAC 区间宽为 OLS 的 1.39 至 1.60 倍。"),
    ]),
    ("- U4 结论强度审计的不利项：", [
        ("HAC 滞后 3 下 4/5 序列整段趋势区间含零",
         "HAC 滞后 3 下五序列整段趋势区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍"),
    ]),
    ("- U7 装配的未决与不利项：", [
        ("正文 7,286 词", "正文 7,261 词"),
    ]),
    ("- U8 配套材料的未决项：", [
        ("HAC 区间含零与窗口方向翻转在 S6 面板 B 与 D 照实列出",
         "HAC 区间五序列全排除零且宽于 OLS 与窗口方向翻转在 S6 面板 B 与 D 照实列出"),
    ]),
    ("- U9 数字对账发现的阻断项（待 U10 修正）：", [
        ("（待 U10 修正）", "（已由 U10 修正）"),
        ("其余 458 项数字与表图与结论对账通过。", "其余 458 项数字与表图与结论对账通过。现已由 U10 完成修正与重验，见下文 U10 记录与变更记录。"),
    ]),
    ("- 不确定性与稳健性（U3）：", [
        ("24,421 字节、SHA-256 f474dd92…", "24,438 字节、SHA-256 c4f3ea43…"),
        ("21,609 字节、SHA-256 573bb99a…", "21,638 字节、SHA-256 08b2d1e1…"),
        ("61 项断言 0 失败。", "61 项断言 0 失败（U10 修正后 nw_se 为 sqrt(S/sxx²)，HAC 滞后 3 五序列区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍）。"),
    ]),
    ("- 结论强度校准与读者含义（U4）：", [
        ("65,005 字节、SHA-256 88d43990…", "65,140 字节、SHA-256 815f93f8…"),
        ("53,826 字节、SHA-256 1a408bc3…", "53,836 字节、SHA-256 d021ef18…"),
        ("25,343 字节、SHA-256 8d713c48…", "25,335 字节、SHA-256 530c0826…"),
        ("U3 JSON f474dd92…", "U3 JSON c4f3ea43…"),
        ("HAC 区间宽为 OLS 的 11.26 至 12.94 倍且仅 1/5 排除零",
         "HAC 区间宽为 OLS 的 1.39 至 1.60 倍且 5/5 排除零"),
    ]),
    ("- JAS 本刊自引与文献适配（U5）：", [
        ("32,736 字节、SHA-256 8036385c…", "32,736 字节、SHA-256 683a5015…"),
        ("16,586 字节、SHA-256 dc531e2e…", "16,586 字节、SHA-256 ccb7181c…"),
        ("U4 JSON 1a408bc3…", "U4 JSON d021ef18…"),
    ]),
    ("- JAS v1 装配（U7）：", [
        ("65,108 字节、SHA-256 87c6925be3c6f06219415c7354febf52d00d14ff13cfb870aeaa88874747b5b7",
         "65,033 字节、SHA-256 " + MS_SHA),
        ("239 项断言 0 失败", "242 项断言 0 失败"),
        ("正文 7,286 词", "正文 7,261 词"),
        ("writing_check 通过（65,104 字，", "writing_check 通过（字数 55,035，"),
    ]),
    ("- STROBE v1 与补充表 S1 至 S6（U8）：", [
        ("SHA-256 447a64a2…", "SHA-256 2825c345…"),
        ("28,000 字节、SHA-256 6e6bc37d…", "27,987 字节、SHA-256 d41db9fe…"),
    ]),
    ("1. 优势有数据支撑吗？", [
        ("HAC 区间宽 11.26 至 12.94 倍", "HAC 区间宽 1.39 至 1.60 倍"),
        ("check_en_v1_JAS.py 239 项检查", "check_en_v1_JAS.py 242 项检查"),
        ("正文 7,286 词", "正文 7,261 词"),
    ]),
    ("5. 每个实验都有论证职责吗？", [
        ("并如实报告 HAC 区间含零与窗口方向翻转", "并如实报告 HAC 区间宽于 OLS 与窗口方向翻转"),
    ]),
    ("- 2026-12-31 U7 装配落地：", [
        ("正文 7,286 词", "正文 7,261 词"),
    ]),
    ("- 2026-12-31 U8 配套重建：", [
        ("HAC 含零、窗口方向翻转", "HAC 区间宽于 OLS、窗口方向翻转"),
    ]),
    ("- 2026-12-31（第③步 U3）：", [
        ("24,421 字节、SHA-256 f474dd92…", "24,438 字节、SHA-256 c4f3ea43…"),
        ("21,609 字节、SHA-256 573bb99a…", "21,638 字节、SHA-256 08b2d1e1…"),
        ("HAC 滞后 3 下四序列含零，FATAL 上限 -0.11%",
         "HAC 滞后 3 下五序列区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍"),
    ]),
    ("- 2026-12-31（第③步 U4）：", [
        ("65,005 字节、SHA-256 88d43990…", "65,140 字节、SHA-256 815f93f8…"),
        ("53,826 字节、SHA-256 1a408bc3…", "53,836 字节、SHA-256 d021ef18…"),
        ("25,343 字节、SHA-256 8d713c48…", "25,335 字节、SHA-256 530c0826…"),
        ("HAC 滞后 3 仅 1/5 序列区间排除零且宽为 OLS 的 11.26 至 12.94 倍",
         "HAC 滞后 3 五序列区间全部排除零且宽为 OLS 的 1.39 至 1.60 倍"),
    ]),
    ("- 2026-12-31（第③步 U5）：", [
        ("32,736 字节、SHA-256 8036385c…", "32,736 字节、SHA-256 683a5015…"),
        ("16,586 字节、SHA-256 dc531e2e…", "16,586 字节、SHA-256 ccb7181c…"),
    ]),
    ("- 2026-12-31（第③步 U6）：", [
        ("创新性评估.md（22,677 字节、SHA-256 909f5bba…）", "创新性评估.md（22,626 字节、SHA-256 4e13af36…）"),
        ("upgrade_U6_innovation_JAS.py（50,189 字节、SHA-256 5da10cee…）", "upgrade_U6_innovation_JAS.py（50,123 字节、SHA-256 4d269640…）"),
        ("与 .json（11,287 字节、SHA-256 7bc6f8f8…，45 项断言 0 失败）与 .md（7,378 字节、SHA-256 e0582901…）",
         "与 .json（11,280 字节、SHA-256 5bfd59dd…，45 项断言 0 失败）与 .md（7,371 字节、SHA-256 77f00ca7…）"),
    ]),
    ("- 2026-12-31（第③步 U7）：", [
        ("65,108 字节、SHA-256 87c6925b…", "65,033 字节、SHA-256 40fafacb…"),
        ("正文 7,286 词", "正文 7,261 词"),
        ("check_en_v1_JAS.py 239 项断言", "check_en_v1_JAS.py 242 项断言"),
    ]),
    ("- 2026-12-31（第③步 U8）：", [
        ("SHA-256 447a64a2…", "SHA-256 2825c345…"),
        ("330 行、28,000 字节、SHA-256 6e6bc37d…", "330 行、27,987 字节、SHA-256 d41db9fe…"),
    ]),
]
# insert U10 table row after the U9 row, and U10 method item after U9 method item
arg_inserts = [
    ("| U9 数字对账（独立重算）：", NEW_U10_ROW),
    ("- U9 数字对账：脚本", NEW_U10_METHOD),
]
n1 = edit_lines(ARG, arg_rules, insert_after=arg_inserts, append=["", NEW_U10_CHANGE])
print("argument chain edits:", n1)

# ---------------- AI使用记录.md
air_rules = [
    ("- 稿件：", [
        ("（319 行、65,108 字节、SHA-256 " + OLD_MS_SHA + "）",
         "（U10 修正后 319 行、65,033 字节、SHA-256 " + MS_SHA + "）"),
    ]),
    ("- 记录范围：", [
        ("U9 JAS v1 独立重算数字对账与 JAS 改投准备。",
         "U9 JAS v1 独立重算数字对账与 JAS 改投准备、U10 HAC 修正与级联重验。"),
    ]),
    ("| U3 不确定性与稳健性 |", [
        ("24,421 字节、SHA-256 f474dd92…", "24,438 字节、SHA-256 c4f3ea43…"),
        ("21,609 字节、SHA-256 573bb99a…", "21,638 字节、SHA-256 08b2d1e1…"),
        ("HAC 滞后 3 四序列含零", "HAC 滞后 3 五序列区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍"),
    ]),
    ("| U4 结论强度校准与读者含义 |", [
        ("53,826 字节、SHA-256 1a408bc3…", "53,836 字节、SHA-256 d021ef18…"),
        ("25,343 字节、SHA-256 8d713c48…", "25,335 字节、SHA-256 530c0826…"),
        ("HAC 区间宽 11.26 至 12.94 倍", "HAC 区间宽 1.39 至 1.60 倍且 5/5 排除零"),
    ]),
    ("| U5 JAS 本刊自引与文献适配 |", [
        ("32,736 字节、SHA-256 8036385c…", "32,736 字节、SHA-256 683a5015…"),
        ("16,586 字节、SHA-256 dc531e2e…", "16,586 字节、SHA-256 ccb7181c…"),
    ]),
    ("| U6 JAS 改投版创新性重评 |", [
        ("22,677 字节、SHA-256 909f5bba…", "22,626 字节、SHA-256 4e13af36…"),
        ("11,287 字节、SHA-256 7bc6f8f8…", "11,280 字节、SHA-256 5bfd59dd…"),
        ("7,378 字节、SHA-256 e0582901…", "7,371 字节、SHA-256 77f00ca7…"),
    ]),
    ("| U7 JAS 英文升级稿 v1 装配 |", [
        ("65,108 字节、SHA-256 87c6925b…", "65,033 字节、SHA-256 40fafacb…"),
        ("check_en_v1_JAS.py 239 项断言", "check_en_v1_JAS.py 242 项断言"),
        ("正文 7,286 词", "正文 7,261 词"),
    ]),
    ("| U8 STROBE v1 与补充表 S1 至 S6 重建 |", [
        ("SHA-256 447a64a2…", "SHA-256 2825c345…"),
        ("330 行、28,000 字节、SHA-256 6e6bc37d…", "330 行、27,987 字节、SHA-256 d41db9fe…"),
    ]),
    ("- 作者对内容负责。", [
        ("Manuscript_en_v1_JAS.md 87c6925b…", "Manuscript_en_v1_JAS.md 40fafacb…（U10 修正后）"),
    ]),
    ("- 2026-12-31 U3：", [
        ("HAC 区间含零与窗口方向翻转均如实记录",
         "HAC 区间五序列全排除零且宽于 OLS 与窗口方向翻转均如实记录"),
    ]),
    ("- 2026-12-31 U4：", [
        ("口径翻转与 HAC 含零均如实记录", "口径翻转与 HAC 区间宽于 OLS 均如实记录"),
    ]),
    ("- 2026-12-31 U8：", [
        ("LFS 覆盖基准与最坏分摊上界与 HAC 含零均照实列出",
         "LFS 覆盖基准与最坏分摊上界与 HAC 区间宽于 OLS 均照实列出"),
    ]),
]
air_inserts = [
    ("| U9 JAS v1 数字对账 |", NEW_AI_OPS_ROW),
]
n2 = edit_lines(AIR, air_rules, insert_after=air_inserts, append=[NEW_AI_U10])
print("AI record edits:", n2)
