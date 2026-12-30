# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for R-07 U2."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

MARK = "U2 外部独立官方基准对照"

# ---------------- 论证链自检.md
row = (
    "| 外部基准一：ILOSTAT SDG 8.8.1 韩国致死事故率 1999 至 2025 年 27 个可比年中，2007 至 2025 年 19 年与 1514 事故死亡率乘 10 在 0.05 每十万舍入容差内一致，1999 至 2006 年 8 年全部超出，最大绝对差 2.43 每十万（2001 年）。外部基准二：LFS 就业分母下参保覆盖 1999 年 36.67% 升至 2025 年 78.79%，2024 至 2025 年升 4.14 个百分点，参保增 6.23% 而 LFS 就业增 0.65%。改用 LFS 分母，2024 至 2025 年伤害率变化由官方 -2.99% 转为 +2.39%，事故死亡率由 -0.78% 转为 +4.76%，1999 至 2025 年事故死亡率官方降 79.82% 而 LFS 分母降 56.61% "
    "| upgrade_U2_external_benchmark_JAS.md 第一至四节，upgrade_U2_external_benchmark_JAS.json benchmark1_ilostat_vs_1514 与 benchmark2_lfs_denominator 与 alternative_rates，ilostat_r07_manifest.json，upgrade_U2_external_benchmark_JAS.py "
    "| 容差 0.05 每十万为 1514 印刷率半宽 0.005 每万人乘 10。参保覆盖基于 24 个配对年，2018 至 2020 年 ILOSTAT 参考人群缺值不插补。2025 年参保 22,754.436 千人对 LFS 就业 28,880.992 千人。乘性恒等式 1.062271 等于 1.006474 乘 1.055438，对数分解覆盖贡献 5.40 个百分点。官方复算率除 LFS 分母率精确等于就业除参保，24 年残差小于 1e-12，2025 年比值 1.269247 "
    "| 竞争解释为 ILOSTAT 1999 至 2006 年偏离可能来自国际数据库保留旧版序列或旧口径，公开文件不能判定。LFS 分母率的分子仍只计参保人员认定伤害，分母为全部就业人员，包含自雇与未参保群体，因此只是覆盖基准，不是真实发生率。ILOSTAT 非致死指标 1998 至 2025 年无韩国数据 "
    "| 跨源一致性与分母覆盖基准，描述性，不写因果。替代分母只用于显示官方率及其趋势对参保覆盖的依赖 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp_line = (
    "\n- 外部基准为改投升级新增：U2 于 2026-12-31 执行，预指定两个独立官方源（ILOSTAT SDG 8.8.1 致死序列与 LFS 就业人数），预指定舍入容差 0.05 每十万与覆盖定义，未按结果更换指标。U2 只做跨源一致性与分母覆盖基准，不改阶段 2 主结果，不新增因果主张，替代分母率明确写为覆盖基准。"
)
anchor = "\n\n## 不利与阴性结果"
if "U2 于 2026-12-31 执行" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp_line + anchor, 1)

neg_line = (
    "\n- U2 外部基准的阴性或不利项：ILOSTAT 1999 至 2006 年 8 年与 1514 现行表偏离，最大 2.43 每十万。ILOSTAT 非致死指标 1998 至 2025 年无韩国数据，无法为非致死率提供外部基准。LFS 分母率在 2024 至 2025 年方向与官方相反（+2.39% 对 -2.99%，事故死亡率 +4.76% 对 -0.78%），已照实报告为分母覆盖效应，不改写为任一率正确或错误，也不把 LFS 分母率写成真实发生率。"
)
anchor = "\n\n## 方法复现清单"
if "U2 外部基准的阴性或不利项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg_line + anchor, 1)

meth_line = (
    "\n- 外部基准（U2）：ILOSTAT 公开 API 2026-12-31 获取 6 个韩国过滤文件，服务端参数 ref_area=KOR，无需密钥，原始字节与清单 ilostat_r07_manifest.json 冻结于 `_src/round027_korea/stage3/retreat_r07/ilostat/`，取数脚本 fetch_external_ilostat_r07.py。U2 脚本 upgrade_U2_external_benchmark_JAS.py 66 项断言 0 失败，结果 upgrade_U2_external_benchmark_JAS.json（27,000 字节，SHA-256 aad029d8…），说明 upgrade_U2_external_benchmark_JAS.md（16,003 字节，SHA-256 91edcfce…）。文档门禁 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 52.4 low，防御性命中 0，AI 腔 0）。"
)
anchor = "\n\n## 反防御性写作五问"
if "外部基准（U2）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth_line + anchor, 1)

old1 = "无空泛评价。"
new1 = "无空泛评价。U2 外部基准每个数字带源文件、年份与断言，包括 19/27 一致、8 年偏离最大 2.43、覆盖 42.11 个百分点、两口径方向反转 5.38 与 5.54 个百分点。"
if "U2 外部基准每个数字带源文件" not in arg:
    assert old1 in arg
    arg = arg.replace(old1, new1, 1)

old5 = "L 证明叙述页 vintage 滞后。每项均有明确论证职责与边界。"
new5 = "L 证明叙述页 vintage 滞后。U2 由两项独立官方源承担外部校验职责，ILOSTAT 核对国际报送与国内年表的分子与分母口径，LFS 就业核对分母覆盖与趋势对覆盖的依赖。每项均有明确论证职责与边界。"
if "U2 由两项独立官方源承担外部校验职责" not in arg:
    assert old5 in arg
    arg = arg.replace(old5, new5, 1)

old_read = "- 假设与分析计划预先锁定：见假设节。外部基准与不确定性为改投升级新增，U2 与 U3 执行时单独标注。"
new_read = "- 假设与分析计划预先锁定：见假设节。外部基准 U2 已完成并单独标注，不确定性 U3 执行时单独标注。"
if old_read in arg:
    arg = arg.replace(old_read, new_read, 1)

change_line = (
    "\n- 2026-12-31（第③步 U2）：完成外部独立官方基准对照。新增 ILOSTAT 6 个韩国过滤文件冻结与清单 ilostat_r07_manifest.json，写 upgrade_U2_external_benchmark_JAS.py 与 .json（66 项断言 0 失败）与 .md（16,003 字节，SHA-256 91edcfce…）。结果：ILOSTAT 致死率 1999 至 2025 年 27 年中 2007 至 2025 年 19 年一致、1999 至 2006 年 8 年偏离（最大 2.43 每十万），2024 与 2025 年锚点与 1514 一致且使用总括参保分母 22,754,436，非致死指标无韩国 1998 至 2025 年数据。LFS 就业分母下覆盖由 1999 年 36.67% 升至 2025 年 78.79%，2024 至 2025 年升 4.14 个百分点，参保增 6.23% 对 LFS 就业增 0.65%，改用 LFS 分母后伤害率变化由 -2.99% 转为 +2.39%、事故死亡率由 -0.78% 转为 +4.76%，1999 至 2025 年事故死亡率官方降 79.82% 对 LFS 分母降 56.61%，率比恒等式 24 年残差小于 1e-12。文档三门禁全过（writing-gate AI 率 52.4 low）。未改 v0.6 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U3 不确定性与三项以上稳健性敏感性分析。"
)
if "（第③步 U2）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change_line + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u2_row = (
    "| U2 外部官方基准 | ILOSTAT 公开 API（Python 3.14 urllib 取数），DeepSeek Harness 起草取数、解析与分析脚本 | 2026-12-31 获取 6 个韩国过滤文件（INJ_FATL_SEX_MIG_NB_A、INJ_FATL_SEX_MIG_RT_A、INJ_NFTL_SEX_MIG_NB_A、INJ_NFTL_SEX_MIG_RT_A、INJ_WORK_SEX_MIG_NB_A、EMP_TEMP_SEX_AGE_NB_A，ref_area=KOR），冻结于 `_src/round027_korea/stage3/retreat_r07/ilostat/` 与 ilostat_r07_manifest.json。写 upgrade_U2_external_benchmark_JAS.py、.json（66 项断言 0 失败）与 .md（16,003 字节，SHA-256 91edcfce…），含 JAS v1 External official benchmarks 方法草稿与 Results 草稿 | 66 项断言逐项核对冻结 ILOSTAT 行、阶段 2 面板与结果。ILOSTAT 致死率 2007 至 2025 年 19 年与 1514 事故死亡率乘 10 在 0.05 每十万内一致，1999 至 2006 年 8 年偏离（最大 2.43），2024 与 2025 年件数 827 与 872 与参保 21,420,560 与 22,754,436 均与年报一致。LFS 覆盖 24 年由 36.67% 升至 78.79%，2024 至 2025 年升 4.14 个百分点，替代分母下伤害率变化 +2.39% 对官方 -2.99%，事故死亡率 +4.76% 对 -0.78%，率比恒等式残差小于 1e-12。文档 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 52.4 low，防御性 0，AI 腔 0）。外部源为官方公开数据，无需人工数据录入，作者通读待阶段 6 | 是，U2 升级说明与 JAS v1 外部基准方法与结果草稿，尚未进入正式稿件 |\n"
)
anchor = "| 文档门禁 |"
if "| U2 外部官方基准 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u2_row + anchor, 1)

old_gate = "本记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 51.2 low，防御性 0，AI 腔 0）"
new_gate = "本记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 51.2 low，防御性 0，AI 腔 0）。U2 更新后对 upgrade_U2_external_benchmark_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/，结论见 U2 校验结果"
if old_gate in ai:
    ai = ai.replace(old_gate, new_gate, 1)

old_resp = "- 2026-12-31 U1：由 DeepSeek Harness 起草 upgrade_U1_framework_JAS.py 与文档，76 项断言 0 失败，数字与恒等式全部由脚本对冻结源复核，文档三项门禁均过。U1 只做形式化与基准复算，不改 v0.6 结论与数据，不新增未核验数字。作者手工通读待阶段 6 完成。"
new_resp = old_resp + "\n- 2026-12-31 U2：由 DeepSeek Harness 起草取数脚本 fetch_external_ilostat_r07.py 与 upgrade_U2_external_benchmark_JAS.py 与文档，66 项断言 0 失败，ILOSTAT 与 LFS 源文件逐字节冻结并带哈希，全部统计由脚本对冻结源重算，文档三项门禁均过。U2 只新增外部基准分析，不改 v0.6 结论与数据，不把替代分母率写为真实发生率。作者手工通读待阶段 6 完成。"
if "2026-12-31 U2：" not in ai:
    assert old_resp in ai
    ai = ai.replace(old_resp, new_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
