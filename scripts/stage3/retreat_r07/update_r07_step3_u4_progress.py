# -*- coding: utf-8 -*-
"""Append R-07 step 3 U4 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
MARKER = "2026-12-31 02:55"
STAMP = "2026-12-31 02:55"

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U4 结论强度校准与 JAS 读者含义：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U4（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U4_claim_calibration_JAS.py（65,005 字节、SHA-256 88d43990…）、.json（53,826 字节、SHA-256 1a408bc3…，55 项断言 0 失败，U1 至 U4 累计 258 项）与 .md（25,343 字节、SHA-256 8d713c48…），后台脚本 _src/round027_korea/stage3/retreat_r07/。"
    "原稿 v0.6 正文 L1 至 L175 结论强度审计：20 词族扫描，cause 7 命中全为 all-cause 5 与否定 causal 2，effect 10 命中全为会计分解术语 7 与否定或提醒 3，driven by 3 处（L21、L126、L154）与 reflects 1 处（L11）列为 v1 校准点，because 7、explain 2、risk 1、prevent 2、affect 1 均为定义解释或否定或 OEM Key messages 框，impact 与 due to 与 led to 与 determinant 与 prove 与 confirm 与 demonstrate 与 significant 与 attributable 与 driver 与 result in 等 11 词族 0 命中，15 条边界与非检出表述在位（cannot be reproduced 2 次，其余 1 次），结论为无因果化或预防效果声称。"
    "八条主张证据阶梯、五条读数规则 I1 至 I5、七条措辞规则 C1 至 C7 成文。JAS 读者含义量化：同一分子下三种分母口径（总括、分项合计、LFS 就业）得 2024 至 2025 年整体率变化 -2.99%、-2.32%、+2.39%，极差 5.38 个百分点，3 个口径 1 个为正；事故死亡率 -0.74%、-0.78%、+4.76%，极差 5.54 个百分点；27 个起点窗口 15 降 2 平 10 升（55.6%、7.4%、37.0%），范围 -27.78% 至 +35.42%，极差 63.20 个百分点，2018 后 7 起点 4 升 1 平 2 降；趋势区间 OLS 5/5 排除零，HAC 滞后 3 仅 1/5（FATAL 上限 -0.11%），bootstrap 5/5，HAC 宽为 OLS 的 11.26 至 12.94 倍（RATE 11.85），留一年最大偏离 0.65 个百分点；132/133=99.25% 一致，唯一异常分离 7.126 个百分点为允许舍入界 0.094 的 75.9 倍，2024-2025 印刷率区间宽 2.9407 个百分点为点估计绝对值 98.42%，上限距零 1.5038 个百分点，死亡率印刷区间 [-5.0633%, 0.0000%] 含零而计数复算 -0.74%，指标比区间 [2.5584, 2.6533] 含精确比 2.577982 与印刷比 2.605；ILOSTAT 19/27=70.37% 一致、8 年偏离最大 2.43 每十万（2001 年），LFS 覆盖 36.67% 升至 78.79%（+42.11 个百分点），2024 至 2025 年参保增 6.23% 对就业增 0.65%，超额参保 1,195.2 千人（5.54%），长期降幅差 23.21 个百分点。"
    "预写 JAS v1 Conclusions 176 词、Implications for statistical practice and official statistics 146 词、摘要结论句 45 词，21 个数值白名单内 0 越界、19 组禁用词正则 0 命中。与 OEM 退稿编辑原话三条逐条对应（审稿意见原文两处为空，不虚构），累计 U1 76 加 U2 66 加 U3 61 加 U4 55 共 258 项断言 0 失败。"
    "文档三门禁：upgrade_U4_claim_calibration_JAS.md writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 54.0 low，防御性命中 0，AI 腔 0），论证链自检.md（33,975 字节、SHA-256 72b48678…）与 AI使用记录.md（17,605 字节、SHA-256 25e3d96f…）同步更新，两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 49.4 与 53.1 low，防御性命中 3 与 0 均非阻断，AI 腔 0）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U5 JAS 本刊自引并入（3 条已核 JAS 文献）。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U4 结论强度校准与 JAS 读者含义（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U4_claim_calibration_JAS.py、.json 与 .md（55 项断言 0 失败，MD 25,343 字节、SHA-256 8d713c48…，JSON 53,826 字节、SHA-256 1a408bc3…，脚本 65,005 字节、88d43990…）。"
    "原稿 v0.6 正文 L1 至 L175 结论强度审计：20 词族扫描，cause 7 全为 all-cause 5 与否定 causal 2，effect 10 全为会计术语 7 与否定或提醒 3，driven by 3 处（L21、L126、L154）与 reflects 1 处（L11）为 v1 校准点，because 7、explain 2、risk 1、prevent 2、affect 1 均为定义解释或否定或 OEM 框，impact 与 due to 与 led to 与 determinant 与 prove 与 confirm 与 demonstrate 与 significant 与 attributable 与 driver 与 result in 等 11 词族 0 命中，15 条边界表述在位，无因果化或预防效果声称。"
    "八条主张阶梯、五条读数规则 I1 至 I5、七条措辞规则 C1 至 C7 成文。JAS 读者含义：三种分母口径整体率变化 -2.99%、-2.32%、+2.39%（极差 5.38 个百分点，1/3 为正），事故死亡率 -0.74%、-0.78%、+4.76%（极差 5.54 个百分点），27 起点窗口 15 降 2 平 10 升（极差 63.20 个百分点，2018 后 4 升 1 平 2 降），OLS 5/5 与 bootstrap 5/5 排除零而 HAC 滞后 3 仅 1/5（宽为 OLS 的 11.26 至 12.94 倍，RATE 11.85），132/133=99.25% 一致且异常分离 7.126 个百分点为允许界 0.094 的 75.9 倍，印刷率区间宽 2.9407 个百分点为点估计 98.42%，死亡率印刷区间含零而计数复算 -0.74%，指标比区间 [2.5584, 2.6533] 含精确比与印刷比，ILOSTAT 19/27=70.37% 一致且最大偏离 2.43 每十万，LFS 覆盖 36.67% 升至 78.79%（+42.11 个百分点）且参保增 6.23% 对就业增 0.65%（超额 1,195.2 千人，5.54%）。"
    "预写 Conclusions 176 词、Implications 146 词、摘要结论句 45 词，21 个数值白名单 0 越界、19 组禁用词 0 命中。与 OEM 编辑原话三条逐条对应（审稿意见两处为空），累计 U1 至 U4 共 258 项断言 0 失败。"
    "文档门禁：upgrade_U4_claim_calibration_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 54.0 low，防御性命中 0，AI 腔 0），论证链自检.md（33,975 字节、72b48678…）与 AI使用记录.md（17,605 字节、25e3d96f…）同步更新并三过（writing-gate AI 率 49.4 与 53.1 low，防御性 3 与 0 均非阻断）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 U5 JAS 本刊自引并入（3 条已核 JAS 文献）。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 02:49"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 02:49 line not found")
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
