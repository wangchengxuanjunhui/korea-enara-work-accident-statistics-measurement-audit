# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for R-07 U3."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

MARK = "U3 不确定性与稳健性敏感性"

# ---------------- 论证链自检.md
row = (
    "| 不确定性与稳健性矩阵：2024 至 2025 年伤害率舍入区间 [-4.44%, -1.50%] 含精确 -2.99%，事故死亡率印刷区间 [-5.06%, 0.00%] 含零而按计数复算为 -0.74%。2025 年参保人数须不超过 22,074,560 人（增长 3.05%）率才不下降，实际 22,754,436 人（6.23%），剔除 156,660 缺口降幅仍为 -2.32%。五序列整段趋势 OLS 与残差块 bootstrap 区间均排除零，HAC 滞后 3 区间除事故死亡率（上限 -0.11%）外均包含零。RATE 27 个起点窗口 15 降 2 平 10 升，2014 与 2018 断点方向对舍入稳健，2003 年死亡前年比在全部阈值 ≥0.05 与区间相交规则下保持唯一失配，缺口按比例分摊排序不变且 300 人及以上降幅在三种情景下均大于 300 人以下 "
    "| upgrade_U3_uncertainty_robustness_JAS.md 第二至三节与第六节，upgrade_U3_uncertainty_robustness_JAS.json uncertainty 与 robustness（R5 至 R9），upgrade_U3_uncertainty_robustness_JAS.py（61 项断言 0 失败），kr_annual_1998_2025_panel.csv 与 kr_industry_2025_2024_panel.csv 与 kr_size_2025_2024_panel.csv "
    "| 舍入半宽两位小数率 ±0.005、整数人数 ±0.5、一位小数前年比 ±0.05。趋势有三套区间，OLS t（df=26，t=2.0555）、Newey-West Bartlett HAC（滞后 1 至 4，主报 3）与残差移动块 bootstrap（块长 4，B=10,000，种子 20261231）。区间为描述性时间波动与舍入界，非抽样推断。缺口极端归单类是上界。阶段 2 R1 剔疫情年 RATE -1.24% 对全段 -1.21% 落在 OLS 口径内 "
    "| 竞争解释为整段斜率受多次断点、2017 年后回升与 2020 至 2022 年波动影响，HAC 区间宽表明单直线不能概括序列。率变化的窗口方向差异来自起点选择与断点，不写因果。缺口小类极端降幅只是上界，不表示实际分配 "
    "| 描述性不确定性区间与五项敏感性，限定整段趋势与窗口方向结论的强度，不改变已确认的算术、恒等式与方向异常 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp_line = (
    "\n- 不确定性与稳健性为改投升级新增：U3 于 2026-12-31 执行，预指定舍入半宽、盈亏平衡定义、OLS 与 HAC（滞后 1 至 4，主报 3）与残差块 bootstrap（块长 4，B=10,000，种子 20261231）、留一年刀切与五项稳健性（R5 阈值网格与区间相交、R6 全部起点窗口、R7 分段趋势、R8 缺口分摊情景、R9 断点方向区间），未按结果更换判定规则或阈值。U3 只量化不确定性并检验稳健性，不改阶段 2 主结果，不新增因果主张。"
)
anchor = "\n\n## 不利与阴性结果"
if "U3 于 2026-12-31 执行" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp_line + anchor, 1)

neg_line = (
    "\n- U3 不确定性与稳健性的阴性或不利项：整体伤害率舍入区间为 [-4.44%, -1.50%] 方向为降，但事故死亡率印刷区间 [-5.06%, 0.00%] 不能排除零变化。Newey-West HAC（滞后 3）下 RATE、LT300、DEATHS 与 DISEASE 四个序列的整段趋势 95% 区间包含零，只有 FATAL_RATE_10K 排除零。整体伤害率与死亡人数的端点变化方向随起点窗口改变（RATE 15 降 2 平 10 升，升窗口始于 2012 至 2021 年，2018 年断点之后的 7 个起点中仍有 4 升 1 平 2 降）。DISEASE 在 2003 至 2017 年分段斜率为 -1.31% 而全段 +6.99%。缺口按比例分摊后并合 300 人以下与 300 人及以上率变化分别为 -0.98% 与 -12.62%，极端归小类时渔业与矿业降幅超过 90%。以上均照实写入升级说明与 v1 草稿，不隐藏。"
)
anchor = "\n\n## 方法复现清单"
if "U3 不确定性与稳健性的阴性或不利项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg_line + anchor, 1)

meth_line = (
    "\n- 不确定性与稳健性（U3）：脚本 upgrade_U3_uncertainty_robustness_JAS.py，输出 upgrade_U3_uncertainty_robustness_JAS.json（24,421 字节、SHA-256 f474dd92…）与 upgrade_U3_uncertainty_robustness_JAS.md（21,609 字节、SHA-256 573bb99a…），61 项断言 0 失败。输入 v0.6 97e8f5f1…、stage2 1516cc86…、年度面板 5411b822…、行业面板 d92781f5…、规模面板 ce25a235…、U1 JSON c472845a… 与 U2 JSON aad029d8… 全部未改。区间口径：两位小数率 ±0.005 个百分点、整数人数 ±0.5 人、一位小数前年比 ±0.05 个百分点。趋势不确定性含 OLS t 区间（df=26，t=2.0555）、Newey-West Bartlett HAC（滞后 1 至 4，主报 3，正态分位 1.96）与残差移动块 bootstrap（块长 4，B=10,000，种子 20261231）。留一年刀切对五个序列逐一剔除任一年后方向均稳定，最大偏离 0.65 个百分点。R5 阈值 0.04 至 0.50 网格下失配数 11→1（2003 年死亡前年比），区间相交规则同样只标记该单元，分离 7.126 个百分点。R6 27 个起点窗口 RATE 15 降 2 平 10 升，FATAL 27 降，DISEASE 27 升，DEATHS 7 降 20 升。R7 分段趋势 RATE 2014 至 2025 年 +3.17% 而全段 -1.21%，FATAL 十窗全负。R8 缺口因子 1.0069325，按比例分摊全部率同乘 0.993115 排序不变，其他服务业极端降幅上界 -1.16%、制造业 -3.66%、建筑业 -6.26%。R9 2014 与 2015 年变化区间负、2018 年区间正，2018 年计数复算 +10.80% 与受害者 +13.86% 与分母 -2.69% 闭合。文档 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 51.3 low，防御性命中 1 非阻断，AI 腔 0）。"
)
anchor = "\n\n## 反防御性写作五问"
if "不确定性与稳健性（U3）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth_line + anchor, 1)

old1 = "包括 19/27 一致、8 年偏离最大 2.43、覆盖 42.11 个百分点、两口径方向反转 5.38 与 5.54 个百分点。"
new1 = old1 + "U3 每个区间与敏感性结论都带判定规则、参数、断言与源文件，包括 61 项断言、舍入区间 [-4.44%, -1.50%]、盈亏平衡 22,074,560 人、HAC 滞后 3 区间、27 个起点窗口 15 降 2 平 10 升与 0.04 至 0.50 阈值网格 11→1。"
if "U3 每个区间与敏感性结论都带判定规则" not in arg:
    assert old1 in arg
    arg = arg.replace(old1, new1, 1)

old5 = "LFS 就业核对分母覆盖与趋势对覆盖的依赖。每项均有明确论证职责与边界。"
new5 = "LFS 就业核对分母覆盖与趋势对覆盖的依赖。U3 承担不确定性量化与五项稳健性检验职责，把每条主结论的舍入界限、盈亏平衡幅度、趋势区间、刀切范围与缺口分摊上界写明，并如实报告 HAC 区间含零与窗口方向翻转。每项均有明确论证职责与边界。"
if "U3 承担不确定性量化与五项稳健性检验职责" not in arg:
    assert old5 in arg
    arg = arg.replace(old5, new5, 1)

old_read = "- 假设与分析计划预先锁定：见假设节。外部基准 U2 已完成并单独标注，不确定性 U3 执行时单独标注。"
new_read = "- 假设与分析计划预先锁定：见假设节。外部基准 U2 已完成并单独标注，不确定性 U3 已完成并单独标注。"
if old_read in arg:
    arg = arg.replace(old_read, new_read, 1)

old_neg_q = "2019-2022 年升 12.07%（L90）、剔除 2020-2021 年年化 -1.24% 对全段 -1.21%（L90，方向一致但幅度近同）。"
new_neg_q = old_neg_q + "U3 中 HAC 区间四个序列含零、RATE 窗口方向翻转与缺口极端情景小类大幅下降均如实报告。"
if "U3 中 HAC 区间四个序列含零" not in arg:
    assert old_neg_q in arg
    arg = arg.replace(old_neg_q, new_neg_q, 1)

change_line = (
    "\n- 2026-12-31（第③步 U3）：完成不确定性量化与五项稳健性敏感性分析。写 upgrade_U3_uncertainty_robustness_JAS.py 与 .json（24,421 字节、SHA-256 f474dd92…，61 项断言 0 失败）与 .md（21,609 字节、SHA-256 573bb99a…，含 JAS v1 英文方法结果草稿）。结果：伤害率舍入区间 [-4.44%, -1.50%] 含精确 -2.99%，事故死亡率印刷区间 [-5.06%, 0.00%] 含零而计数复算 -0.74%。盈亏平衡 2025 年参保 22,074,560 人（增长 3.05%）对实际 22,754,436 人（6.23%），剔除 156,660 缺口降幅 -2.32%。五序列 OLS 与 bootstrap 趋势区间排除零，HAC 滞后 3 下四序列含零，FATAL 上限 -0.11%。留一年刀切方向全稳，最大偏离 0.65 个百分点。R5 阈值网格 0.04→11、0.05 至 0.50→1，区间相交同为 2003 年死亡前年比，分离 7.126 个百分点。R6 RATE 27 窗 15 降 2 平 10 升，FATAL 27 降，DISEASE 27 升，DEATHS 7 降 20 升，2018 后 7 起点 4 升 1 平 2 降。R7 RATE 2014 至 2025 年化 +3.17% 对全段 -1.21%，FATAL 十窗全负，DEATHS 2011 至 2025 年 +1.34% 对全段 -0.80%，DISEASE 2003 至 2017 年 -1.31% 对全段 +6.99%。R8 按比例分摊 -0.6885% 排序不变，其他服务业极端上界 -1.16%、制造业 -3.66%、建筑业 -6.26%，300 人及以上降幅在三种情景均大于 300 人以下。R9 2014、2015 与 2018 方向区间均不含零，2018 年计数复算 +10.80%。文档三门禁全过（writing-gate AI 率 51.3 low）。未改 v0.6 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U4 结论强度校准与 JAS 读者含义。"
)
if "（第③步 U3）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change_line + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u3_row = (
    "| U3 不确定性与稳健性 | DeepSeek Harness 起草 upgrade_U3_uncertainty_robustness_JAS.py 与文档，Python 3.14 与 numpy 执行（残差块 bootstrap 种子 20261231，B=10,000，块长 4），其余全部确定性计算 | 写 upgrade_U3_uncertainty_robustness_JAS.py、.json（24,421 字节、SHA-256 f474dd92…，61 项断言 0 失败）与 .md（21,609 字节、SHA-256 573bb99a…），含舍入区间、盈亏平衡、趋势 OLS/HAC/bootstrap、留一年刀切与 R5 至 R9 五项稳健性，附 JAS v1 英文方法与结果草稿 | 61 项断言逐项核对冻结面板、阶段 2 结果与 U1/U2 JSON。舍入区间 [-4.44%, -1.50%] 含精确 -2.99%，FATAL 印刷区间 [-5.06%, 0.00%] 含零而计数复算 -0.74%。盈亏平衡分母 22,074,560 人（3.05%）对实际 22,754,436 人（6.23%）。OLS 与 bootstrap 趋势区间五序列排除零，HAC 滞后 3 四序列含零。刀切方向全稳。R5 阈值网格 11→1，R6 RATE 15 降 2 平 10 升，R7 RATE 2014 至 2025 年 +3.17% 对全段 -1.21%，R8 排序不变且大企业降幅在三情景最大，R9 断点方向区间不含零。文档 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 51.3 low，防御性命中 1 非阻断，AI 腔 0）。作者通读待阶段 6 | 是，U3 升级说明与 JAS v1 不确定性与稳健性方法结果草稿，尚未进入正式稿件 |\n"
)
anchor = "| 文档门禁 |"
if "| U3 不确定性与稳健性 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u3_row + anchor, 1)

old_gate_end = "U2 更新后对 upgrade_U2_external_benchmark_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/，结论见 U2 校验结果"
new_gate_end = old_gate_end + "。U3 更新后对 upgrade_U3_uncertainty_robustness_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U3_uncertainty、R07_u3_argument_chain、R07_u3_ai_record），结论见 U3 校验结果"
if "U3 更新后对 upgrade_U3_uncertainty_robustness_JAS.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

old_resp = "U2 只新增外部基准分析，不改 v0.6 结论与数据，不把替代分母率写为真实发生率。作者手工通读待阶段 6 完成。"
new_resp = old_resp + "\n- 2026-12-31 U3：由 DeepSeek Harness 起草 upgrade_U3_uncertainty_robustness_JAS.py 与文档，61 项断言 0 失败，舍入区间、盈亏平衡、OLS 与 Newey-West HAC 与固定种子残差块 bootstrap 区间、留一年刀切与 R5 至 R9 五项稳健性全部由脚本对冻结面板重算，文档三项门禁均过。U3 只量化不确定性与检验稳健性，不改 v0.6 结论、数据与主口径，HAC 区间含零与窗口方向翻转均如实记录。作者手工通读待阶段 6 完成。"
if "2026-12-31 U3：" not in ai:
    assert old_resp in ai
    ai = ai.replace(old_resp, new_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
