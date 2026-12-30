# -*- coding: utf-8 -*-
"""Append R-07 step 3 U3 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
MARKER = "2026-12-31 02:49"
STAMP = "2026-12-31 02:49"

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U3 不确定性与稳健性敏感性分析：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U3（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U3_uncertainty_robustness_JAS.py、.json 与 .md（61 项断言 0 失败，JSON 24,421 字节、SHA-256 f474dd92…，MD 21,609 字节、SHA-256 573bb99a…，含 JAS v1 英文方法与结果草稿），后台脚本 _src/round027_korea/stage3/retreat_r07/。"
    "不确定性：2024 至 2025 年整体伤害率舍入区间 [-4.44%, -1.50%] 含精确 -2.99%，事故死亡率印刷区间 [-5.06%, 0.0000%] 含零而按计数复算 -0.74%，指标 8102 对 1514 比值舍入区间 [2.5584, 2.6533] 含精确 2.577982，缺口占比 0.6885%。"
    "盈亏平衡：2025 年参保人数须不超过 22,074,560 人（增长 3.0531%）率才不下降，实际 22,754,436 人（增长 6.2271%），高出 679,876 人（2.9879%），边际 3.1739 个百分点；2025 年受害者须达 151,661.47 人才持平（差 4,531.47 人，3.08%）；剔除 156,660 缺口后率 0.6511%、变化 -2.3153%，仍为降。"
    "趋势不确定性（OLS t、Newey-West HAC 滞后 1 至 4 主报 3、残差移动块 bootstrap 块长 4 B=10,000 种子 20261231）：RATE 年化 -1.21%（OLS 95% 区间 [-1.83, -0.59]，HAC3 [-8.31, 6.44] 含零，bootstrap [-2.18, -0.24]），LT300 -1.85%（HAC3 [-7.88, 4.58]），FATAL -5.88%（HAC3 [-11.32, -0.11] 不含零），DEATHS -0.80%（HAC3 [-6.31, 5.04]），DISEASE +6.99%（HAC3 [-11.53, 29.39]）；剔除 2020 与 2021 年 RATE -1.24%。留一年刀切五序列方向全稳，RATE 范围 [-1.35%, -1.11%]，最大偏离 0.65 个百分点。"
    "稳健性 R5 至 R9：R5 阈值 0.04 至 0.50 失配数 11→1（2003 年死亡前年比），区间相交规则同样只标该单元，分离 7.126 个百分点。R6 27 个起点窗口 RATE 15 降 2 平 10 升（-27.78% 至 +35.42%，升窗口始于 2012 至 2021 年，2018 后 7 起点 4 升 1 平 2 降），FATAL 27 降（-82.65% 至 -2.56%），DISEASE 27 升，DEATHS 7 降 20 升，LT300 14 降 3 平 10 升。R7 分段趋势 RATE 2014 至 2025 年化 +3.17% 对全段 -1.21%，FATAL 十窗全负，DEATHS 2011 至 2025 年 +1.34% 对全段 -0.80%，DISEASE 2003 至 2017 年 -1.31% 对全段 +6.99%。R8 缺口因子 1.0069325，按比例分摊全部率同乘 0.993115 排序不变，极端归单类时其他服务业上界 -1.16%、制造业 -3.66%、建筑业 -6.26%、渔业 -96.19%，并合 300 人以下与 300 人及以上基准变化 -0.30% 与 -12.02%，缺口全归 300 人及以上时 -15.11%，三情景下 300 人及以上降幅均大于 300 人以下。R9 2014 与 2015 年变化区间负、2018 年区间正，2018 年计数复算 +10.80% 等于受害者 +13.86% 与分母 -2.69%。"
    "文档三门禁：upgrade_U3_uncertainty_robustness_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 51.3 low，防御性命中 1 非阻断，AI 腔 0），论证链自检.md（29,131 字节、SHA-256 9568cabb…）与 AI使用记录.md（15,475 字节、SHA-256 45257e63…）同步更新并三过（writing-gate AI 率 49.0 与 52.5 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U4 结论强度校准与 JAS 读者含义。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U3 不确定性与稳健性敏感性分析（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U3_uncertainty_robustness_JAS.py、.json 与 .md（61 项断言 0 失败，MD 21,609 字节、SHA-256 573bb99a…，JSON 24,421 字节、SHA-256 f474dd92…）。"
    "舍入区间：2024 至 2025 年整体伤害率变化 [-4.44%, -1.50%] 含精确 -2.99%，事故死亡率印刷区间 [-5.06%, 0.0000%] 含零而计数复算 -0.74%，指标 8102 对 1514 比值区间 [2.5584, 2.6533] 含精确 2.577982，缺口占比 0.6885%。"
    "盈亏平衡：2025 年参保人数须不超过 22,074,560 人（增长 3.05%）率才不下降，实际 22,754,436 人（增长 6.23%），高出 679,876 人（2.99%），边际 3.17 个百分点；2025 年受害者须达 151,661.47 人才持平；剔除 156,660 缺口后率 0.6511%、变化 -2.32%，仍为降。"
    "趋势不确定性：RATE 年化 -1.21%（OLS 区间 [-1.83, -0.59]，HAC 滞后 3 [-8.31, 6.44] 含零，残差块 bootstrap 块长 4 B=10,000 种子 20261231 区间 [-2.18, -0.24]），LT300 -1.85%（HAC3 [-7.88, 4.58]），FATAL -5.88%（HAC3 [-11.32, -0.11]），DEATHS -0.80%（HAC3 [-6.31, 5.04]），DISEASE +6.99%（HAC3 [-11.53, 29.39]），剔除 2020 与 2021 年 RATE -1.24%。留一年刀切五序列方向全稳，RATE [-1.35%, -1.11%]，最大偏离 0.65 个百分点。"
    "稳健性 R5 至 R9：R5 阈值 0.04 至 0.50 失配 11→1（2003 年死亡前年比），区间相交规则同为该单元，分离 7.126 个百分点。R6 27 个起点窗口 RATE 15 降 2 平 10 升（-27.78% 至 +35.42%，升窗口始于 2012 至 2021 年，2018 后 7 起点 4 升 1 平 2 降），FATAL 27 降，DISEASE 27 升，DEATHS 7 降 20 升，LT300 14 降 3 平 10 升。R7 分段趋势 RATE 2014 至 2025 年化 +3.17% 对全段 -1.21%，FATAL 十窗全负，DEATHS 2011 至 2025 年 +1.34% 对全段 -0.80%，DISEASE 2003 至 2017 年 -1.31% 对全段 +6.99%。R8 缺口按比例分摊全部率同乘 0.993115 排序不变，极端归单类时其他服务业 -1.16%、制造业 -3.66%、建筑业 -6.26%、渔业 -96.19%，300 人以下与 300 人及以上基准变化 -0.30% 与 -12.02%，缺口全归 300 人及以上时 -15.11%，三情景下 300 人及以上降幅均大于 300 人以下。R9 2014 与 2015 年变化区间负、2018 年区间正，2018 年计数复算 +10.80% 等于受害者 +13.86% 与分母 -2.69%。"
    "文档门禁：upgrade_U3_uncertainty_robustness_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 51.3 low，防御性命中 1 非阻断，AI 腔 0），论证链自检.md（29,131 字节、SHA-256 9568cabb…）与 AI使用记录.md（15,475 字节、SHA-256 45257e63…）同步更新并三过（writing-gate AI 率 49.0 与 52.5 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 U4 结论强度校准与 JAS 读者含义。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    in_r07 = False
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("- [ ] R-07"):
            in_r07 = True
            continue
        if in_r07 and ln.startswith("  - 2026-12-31 02:42"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 02:42 line not found")
    lines.insert(idx + 1, POOL_BULLET)
    POOL.write_text("\n".join(lines) + ("\n" if pool_text.endswith("\n") else ""), encoding="utf-8", newline="\n")
    print("POOL inserted after line", idx + 1)
else:
    print("POOL already has marker")
if MARKER not in prog_text:
    lines = prog_text.splitlines()
    lines.append(PROG_LINE)
    PROG.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("PROG appended")
else:
    print("PROG already has marker")
print("pool marker", MARKER in POOL.read_text(encoding="utf-8"), "prog marker", MARKER in PROG.read_text(encoding="utf-8"))
