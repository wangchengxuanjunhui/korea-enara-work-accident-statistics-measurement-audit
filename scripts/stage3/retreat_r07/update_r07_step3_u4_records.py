# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for R-07 U4."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

MARK = "U4 结论强度校准"

# ---------------- 论证链自检.md
row = (
    "| 结论强度与 JAS 读者含义：v0.6 正文 20 词族扫描无因果化或预防效果声称、无裸用 significant、无 impact 与 due to 与 led to 等词，唯 3 处 driven by（L21、L126、L154）与 1 处 reflects（L11）列入 v1 会计表述校准。八条主张证据阶梯、五条读数规则与七条措辞规则成文。三种分母口径下 2024-2025 年整体率变化为 -2.99%、-2.32%、+2.39%，极差 5.38 个百分点，27 起点窗口 15 降 2 平 10 升（55.6%、7.4%、37.0%），HAC 滞后 3 仅 1/5 序列区间排除零且宽为 OLS 的 11.26 至 12.94 倍，唯一异常单元分离 7.126 个百分点为允许舍入界 0.094 的 75.9 倍，ILOSTAT 19/27（70.37%）年一致且 LFS 覆盖 1999 至 2025 年升 42.11 个百分点，预写 JAS v1 Conclusions 与 Implications 与摘要结论句禁用词 0 命中 "
    "| upgrade_U4_claim_calibration_JAS.md 第二至七节，upgrade_U4_claim_calibration_JAS.json claim_audit 与 claim_ladder 与 reader_implications 与 prewritten_paragraphs，upgrade_U4_claim_calibration_JAS.py（55 项断言 0 失败） "
    "| 20 词族正则扫描 v0.6 L1 至 L175，语境分类含否定或边界、官方或统计术语、会计分解、描述解释、OEM Key messages 框。15 条边界表述在位核验。I1 分母口径、I2 起点窗口、I3 序列相关区间、I4 舍入与精确计数、I5 跨源基准。措辞规则 C1 至 C7。预写三段数字白名单 21 个数值串 "
    "| 竞争解释为审稿读者对测量审计的方法学贡献与读者群匹配存疑，OEM 编辑原话指 scientific content 与 reader interest。应对为把 A1 至 A7 提升为方法框架 U1、补外部基准 U2 与不确定性 U3、以主张阶梯与读者读数规则 U4 明确可迁移贡献，不虚构审稿意见 "
    "| 描述性结论强度审计与读者含义量化，不新增因果主张，不估计真实发生率，不替代 v1 全文审校与门 B 独立复核 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp_line = (
    "\n- 结论强度校准与读者含义为改投升级新增：U4 于 2026-12-31 执行，预指定 20 个词族正则、15 条边界表述、8 条主张阶梯、五条读数规则 I1 至 I5、七条措辞规则 C1 至 C7、三段预写英文与 21 个数值白名单及 19 组禁用词正则，未按结果调整分类或白名单。U4 只校准措辞与量化读者含义，不改阶段 2 主结果，不新增因果主张。"
)
anchor = "\n\n## 不利与阴性结果"
if "U4 于 2026-12-31 执行" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp_line + anchor, 1)

neg_line = (
    "\n- U4 结论强度审计的不利项：v0.6 存在 3 处 driven by（L21、L126、L154）与 1 处 reflects（L11）的因果化倾向表述，须在 JAS v1 统一改为 accounted for by。读者含义量化显示同一分子下三种分母口径即可让 2024 至 2025 年整体率变化由 -2.99% 翻转为 +2.39%，27 个起点窗口中 10 个为正（37.0%），HAC 滞后 3 下 4/5 序列整段趋势区间含零，事故死亡率印刷舍入区间含零而计数复算 -0.74%，以上均照实写入升级说明与 v1 结论，不隐藏。"
)
anchor = "\n\n## 方法复现清单"
if "U4 结论强度审计的不利项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg_line + anchor, 1)

meth_line = (
    "\n- 结论强度校准与读者含义（U4）：脚本 upgrade_U4_claim_calibration_JAS.py（65,005 字节、SHA-256 88d43990…），输出 upgrade_U4_claim_calibration_JAS.json（53,826 字节、SHA-256 1a408bc3…）与 upgrade_U4_claim_calibration_JAS.md（25,343 字节、SHA-256 8d713c48…），55 项断言 0 失败。输入 v0.6 97e8f5f1…、stage2 1516cc86…、年度面板 5411b822…、行业面板 d92781f5…、规模面板 ce25a235…、U1 JSON c472845a…、U2 JSON aad029d8… 与 U3 JSON f474dd92… 全部未改。结论强度审计：20 词族扫描 v0.6 L1 至 L175，cause 7 命中全为 all-cause 5 与否定 causal 2，effect 10 命中全为会计术语 7 与否定或提醒 3，driven by 3 处与 reflect 1 处（L11）为 v1 校准点，because 7、explain 2、risk 1、prevent 2、affect 1 均为定义解释或否定或 OEM 框，impact 等 11 词族 0 命中，15 条边界表述在位。八条主张阶梯、五条读数规则、七条措辞规则 C1 至 C7。读者含义：三种分母口径 -2.99%、-2.32%、+2.39%（极差 5.38 个百分点，1/3 为正），事故死亡率 -0.74%、-0.78%、+4.76%（极差 5.54 个百分点），27 起点窗口 15 降 2 平 10 升（极差 63.20 个百分点，2018 后 4 升 1 平 2 降），HAC 区间宽为 OLS 的 11.26 至 12.94 倍且仅 1/5 排除零，132/133=99.25% 一致且异常分离为允许界 75.9 倍，ILOSTAT 19/27=70.37% 一致且 LFS 覆盖 +42.11 个百分点。预写 Conclusions 176 词、Implications 146 词、摘要结论句 45 词，21 个数值白名单内 0 越界、19 组禁用词正则 0 命中。文档 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 54.0 low，防御性命中 0，AI 腔 0）。"
)
anchor = "\n\n## 反防御性写作五问"
if "结论强度校准与读者含义（U4）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth_line + anchor, 1)

old1 = "包括 61 项断言、舍入区间 [-4.44%, -1.50%]、盈亏平衡 22,074,560 人、HAC 滞后 3 区间、27 个起点窗口 15 降 2 平 10 升与 0.04 至 0.50 阈值网格 11→1。"
new1 = old1 + "U4 每个措辞判断与读者含义都带词族命中数、语境分类、主张证据阶梯与量化幅度，包括 20 词族扫描、3 处 driven by 校准点、三种分母口径极差 5.38 与 5.54 个百分点、27 窗口 15 降 2 平 10 升、HAC 区间宽 11.26 至 12.94 倍、异常分离 75.9 倍与 19 组禁用词 0 命中。"
if "U4 每个措辞判断与读者含义" not in arg:
    assert old1 in arg
    arg = arg.replace(old1, new1, 1)

old5 = "U3 承担不确定性量化与五项稳健性检验职责，把每条主结论的舍入界限、盈亏平衡幅度、趋势区间、刀切范围与缺口分摊上界写明，并如实报告 HAC 区间含零与窗口方向翻转。每项均有明确论证职责与边界。"
new5 = "U3 承担不确定性量化与五项稳健性检验职责，把每条主结论的舍入界限、盈亏平衡幅度、趋势区间、刀切范围与缺口分摊上界写明，并如实报告 HAC 区间含零与窗口方向翻转。U4 承担结论强度校准与读者含义职责，以 20 词族审计、八条主张证据阶梯、五条读数规则与七条措辞规则把证据支持的优势、口径依赖与禁用表述写明，预写三段数字全部过白名单。每项均有明确论证职责与边界。"
if "U4 承担结论强度校准与读者含义职责" not in arg:
    assert old5 in arg
    arg = arg.replace(old5, new5, 1)

change_line = (
    "\n- 2026-12-31（第③步 U4）：完成结论强度校准与 JAS 读者含义。写 upgrade_U4_claim_calibration_JAS.py（65,005 字节、SHA-256 88d43990…）与 .json（53,826 字节、SHA-256 1a408bc3…，55 项断言 0 失败）与 .md（25,343 字节、SHA-256 8d713c48…）。结果：20 词族扫描 v0.6 L1 至 L175，v0.6 无因果化或预防效果声称，无裸用 significant，无 impact 与 due to 与 led to 等词，3 处 driven by 与 1 处 reflects 为 v1 校准点，15 条边界表述在位。八条主张证据阶梯、五条读数规则 I1 至 I5、七条措辞规则 C1 至 C7。读者含义：三种分母口径 -2.99%、-2.32%、+2.39%（极差 5.38 个百分点），事故死亡率 -0.74%、-0.78%、+4.76%（极差 5.54 个百分点），27 起点窗口 15 降 2 平 10 升（2018 后 4 升 1 平 2 降），HAC 滞后 3 仅 1/5 序列区间排除零且宽为 OLS 的 11.26 至 12.94 倍，132/133 一致且异常分离为允许界 75.9 倍，ILOSTAT 19/27 一致且 LFS 覆盖 +42.11 个百分点。预写 JAS v1 Conclusions 176 词、Implications 146 词、摘要结论句 45 词，21 个数值白名单内 0 越界、19 组禁用词正则 0 命中。文档三门禁全过（writing-gate AI 率 54.0 low，防御性 0，AI 腔 0）。未改 v0.6 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U5 JAS 本刊自引并入（3 条已核 JAS 文献）。"
)
if "（第③步 U4）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change_line + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u4_row = (
    "| U4 结论强度校准与读者含义 | DeepSeek Harness 起草 upgrade_U4_claim_calibration_JAS.py 与文档，Python 3.14 确定性执行 | 写 upgrade_U4_claim_calibration_JAS.py、.json（53,826 字节、SHA-256 1a408bc3…，55 项断言 0 失败）与 .md（25,343 字节、SHA-256 8d713c48…），含 20 词族结论强度审计、15 条边界表述核验、8 条主张证据阶梯、五条读数规则 I1 至 I5、七条措辞规则 C1 至 C7 与 JAS v1 预写 Conclusions 与 Implications 与摘要结论句 | 55 项断言逐项核对冻结 v0.6、阶段 2 结果与 U1/U2/U3 JSON。3 处 driven by 与 1 处 reflects 为 v1 校准点，11 个过度声称词族 0 命中，15 条边界表述在位。读者含义：分母口径极差 5.38 与 5.54 个百分点，27 窗口 15 降 2 平 10 升，HAC 区间宽 11.26 至 12.94 倍，132/133 一致且异常分离 75.9 倍，ILOSTAT 19/27 与 LFS 覆盖 +42.11 个百分点。预写三段 21 个数值白名单 0 越界、19 组禁用词 0 命中。文档 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 54.0 low，防御性 0，AI 腔 0）。作者通读待阶段 6 | 是，U4 升级说明与 JAS v1 结论与含义与摘要结论句草稿，尚未进入正式稿件 |\n"
)
anchor = "| 文档门禁 |"
if "| U4 结论强度校准与读者含义 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u4_row + anchor, 1)

old_gate_end = "U3 更新后对 upgrade_U3_uncertainty_robustness_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U3_uncertainty、R07_u3_argument_chain、R07_u3_ai_record），结论见 U3 校验结果"
new_gate_end = old_gate_end + "。U4 更新后对 upgrade_U4_claim_calibration_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U4_claim、R07_u4_argument_chain、R07_u4_ai_record），结论见 U4 校验结果"
if "U4 更新后对 upgrade_U4_claim_calibration_JAS.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

old_resp = "U3 只量化不确定性与检验稳健性，不改 v0.6 结论、数据与主口径，HAC 区间含零与窗口方向翻转均如实记录。作者手工通读待阶段 6 完成。"
new_resp = old_resp + "\n- 2026-12-31 U4：由 DeepSeek Harness 起草 upgrade_U4_claim_calibration_JAS.py 与文档，55 项断言 0 失败，20 词族结论强度审计、15 条边界表述、8 条主张阶梯、五条读数规则与七条措辞规则、三段预写英文全部由脚本对冻结稿与 JSON 复核，文档三项门禁均过。U4 只校准措辞与量化读者含义，不改 v0.6 结论、数据与主口径，3 处 driven by 与 1 处 reflects 已列为 v1 必改，口径翻转与 HAC 含零均如实记录。作者手工通读待阶段 6 完成。"
if "2026-12-31 U4：" not in ai:
    assert old_resp in ai
    ai = ai.replace(old_resp, new_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
