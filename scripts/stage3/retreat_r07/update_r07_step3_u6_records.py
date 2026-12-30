# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for R-07 U6."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

MARK = "U6 JAS 改投版创新性重评"

# ---------------- 论证链自检.md ----------------
row = (
    "| JAS 改投版创新性重评（U6）：按 JAS scope 重写 创新性评估.md，四维评分为研究空白与问题定位 9 分、贡献增量与测量口径 10 分、最接近 3 篇对比 9 分、最笨合理基准对照 10 分，合计 38/40，达到改投目标不低于 36/40，承接 U1 至 U5 累计 359 项断言 0 失败，旧版 38/40 已归档 "
    "| 创新性评估.md 第一至八节，upgrade_U6_innovation_JAS.md 第二至四节，upgrade_U6_innovation_JAS.json new_assessment 与 assertions，upgrade_U6_innovation_JAS.py（45 项断言 0 失败） "
    "| 旧版归档 15,874 字节 SHA-256 3c8c9f79…，新版 22,677 字节 SHA-256 909f5bba…，四要素齐备，末行 实质自评：创新性 38/40。U1 至 U5 来源哈希、关键数值与断言数逐项核对，累计 359 项断言 0 失败 "
    "| 竞争解释为 OEM 退稿 reader interest 与 JAS scope 要求方法贡献，应对为把 A1 至 A7 形式化为六算子 R/D/C/B/M/L 并补外部基准与不确定性，按 JAS 统计读者重写，不虚构审稿意见 "
    "| 方法定位与创新性自评，不新增数据、结果或因果主张，评分 38/40 不替代任何一道门禁。JAS 英文 v1 尚未装配 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp_line = (
    "\n- JAS 改投版创新性重评为改投升级评估：U6 于 2026-12-31 执行，预指定四维评分表（研究空白 9、贡献增量 10、最接近 3 篇 9、最笨合理基准 10，合计 38/40）与四要素核验口径，先归档旧版 38/40 再重写 JAS 改投版，未按结果调整评分或删改 U1 至 U5 证据。U6 只做创新性重评，不改阶段 2 主结果，不新增数据或因果主张。"
)
anchor = "\n\n## 不利与阴性结果"
if "U6 于 2026-12-31 执行" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp_line + anchor, 1)

neg_line = (
    "\n- U6 创新性重评的不利或未决项：评分保持 38/40，未因改投 JAS 上调，原因是研究使用公开汇总数据、六算子是对已有审计程序的显式化与区间精化、定位仍为描述性测量审计且不估计真实发生率与因果效应。JAS 英文升级稿 v1、补充材料、STROBE v1、v1 数字对账、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读均未完成，创新性评分不替代任何一道门禁。"
)
anchor = "\n\n## 方法复现清单"
if "U6 创新性重评的不利或未决项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg_line + anchor, 1)

meth_line = (
    "\n- JAS 改投版创新性重评（U6）：脚本 upgrade_U6_innovation_JAS.py（50,189 字节、SHA-256 5da10cee…），输出 upgrade_U6_innovation_JAS.json（11,287 字节、SHA-256 7bc6f8f8…）与 upgrade_U6_innovation_JAS.md（7,378 字节、SHA-256 e0582901…），45 项断言 0 失败。旧版 创新性评估.md（15,874 字节、SHA-256 3c8c9f79…，38/40）归档至 _src/round027_korea/stage3/retreat_r07/创新性评估_v0.6_20261231.md，新版 创新性评估.md（22,677 字节、SHA-256 909f5bba…）四维 9 与 10 与 9 与 10 合计 38/40。输入 v0.6 97e8f5f1…、JAS 目标刊推荐 f5e0e00a… 与 U1 至 U5 JSON c472845a… 与 aad029d8… 与 f474dd92… 与 1a408bc3… 与 8036385c… 全部未改。文档三门禁：创新性评估.md writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 45.4 low，防御性命中 0，AI 腔 0），upgrade_U6_innovation_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 54.2 low，防御性命中 0，AI 腔 0）。"
)
anchor = "\n\n## 反防御性写作五问"
if "JAS 改投版创新性重评（U6）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth_line + anchor, 1)

old1 = "U5 每条 JAS 自引都带 DOI、卷期页、PMID 或摘要来源、证据引文子串命中数与在 5 个改写块中的首现与复用位置，3 条自引均经 cite_batch 与撤稿核对且每条至少 2 次，数字 6 个 token 全过白名单、15 组禁用词 0 命中。"
new1 = old1 + "U6 四维评分与四要素均有旧版归档哈希、新版哈希、U1 至 U5 累计 359 项断言与逐条关键数值支撑，评分上限写明公开汇总数据与描述性设计两项约束。"
if "U6 四维评分与四要素均有" not in arg:
    assert old1 in arg
    arg = arg.replace(old1, new1, 1)

old5 = "U5 承担方法定位与文献适配职责，把 3 条 JAS 本刊自引并入 Introduction 定位段、Methods A1 与 B 段、Discussion 关系段与讨论末节，明确逐格核对与概率记录链接、方向一致性与模型化变点检验、算术舍入界与误差计数模型三组方法分界。每项均有明确论证职责与边界。"
new5 = "U5 承担方法定位与文献适配职责，把 3 条 JAS 本刊自引并入 Introduction 定位段、Methods A1 与 B 段、Discussion 关系段与讨论末节，明确逐格核对与概率记录链接、方向一致性与模型化变点检验、算术舍入界与误差计数模型三组方法分界。U6 承担改投版创新性重评职责，按 JAS scope 核对四项要素与四维评分，承接 U1 至 U5 的 359 项断言证据，把评分上限与未完成门禁写明。每项均有明确论证职责与边界。"
if "U6 承担改投版创新性重评职责" not in arg:
    assert old5 in arg
    arg = arg.replace(old5, new5, 1)

change_line = (
    "\n- 2026-12-31（第③步 U6）：完成 JAS 改投版创新性重评。归档旧版 创新性评估.md（15,874 字节、SHA-256 3c8c9f79…，旧评分 38/40）至 _src/round027_korea/stage3/retreat_r07/创新性评估_v0.6_20261231.md，重写 创新性评估.md（22,677 字节、SHA-256 909f5bba…），写 upgrade_U6_innovation_JAS.py（50,189 字节、SHA-256 5da10cee…）与 .json（11,287 字节、SHA-256 7bc6f8f8…，45 项断言 0 失败）与 .md（7,378 字节、SHA-256 e0582901…）。结果：四维评分研究空白与问题定位 9、贡献增量与测量口径 10、最接近 3 篇对比 9、最笨合理基准对照 10，合计 38/40，达到改投目标不低于 36/40，承接 U1 至 U5 累计 359 项断言 0 失败，四要素齐备，末行 实质自评：创新性 38/40。文档三门禁全过（创新性评估.md writing-gate PASS AI 率 45.4 low，防御性 0，AI 腔 0，总结 md writing-gate PASS AI 率 54.2 low）。未改 v0.6 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步装配 JAS 英文升级稿 v1 并重过全部门禁。"
)
if "（第③步 U6）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change_line + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md ----------------
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化、U5 JAS 本刊自引并入与参考文献适配与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化、U5 JAS 本刊自引并入与参考文献适配、U6 JAS 改投版创新性重评与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u6_row = (
    "| U6 JAS 改投版创新性重评 | DeepSeek Harness 重读新版手册并起草 upgrade_U6_innovation_JAS.py 与文档，Python 3.14 确定性执行 | 归档旧版 创新性评估.md 38/40（15,874 字节、SHA-256 3c8c9f79…），重写 创新性评估.md（22,677 字节、SHA-256 909f5bba…），写 upgrade_U6_innovation_JAS.py、.json（11,287 字节、SHA-256 7bc6f8f8…，45 项断言 0 失败）与 .md（7,378 字节、SHA-256 e0582901…），含四要素、四维评分表、U1 至 U5 增量整合与基准对照 | 45 项断言逐项核对冻结 v0.6、JAS 目标刊推荐与 U1 至 U5 五个 JSON 的哈希、状态、断言数（累计 359 项 0 失败）与关键数值。四维评分 9/10/9/10 合计 38/40，达到改投目标不低于 36/40，旧版分数保留归档。创新性评估.md writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 45.4 low，防御性 0，AI 腔 0），总结 md writing-gate PASS（AI 率 54.2 low）。作者通读待阶段 6 | 是，创新性评估.md 为质量门禁输入，总结 md 为升级记录，尚未进入正式稿件 |\n"
)
anchor = "| 文档门禁 |"
if "| U6 JAS 改投版创新性重评 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u6_row + anchor, 1)

old_gate_end = "U5 更新后对 upgrade_U5_selfcitations_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U5_selfcitations、R07_u5_argument_chain、R07_u5_ai_record），结论见 U5 校验结果"
new_gate_end = old_gate_end + "。U6 更新后对 创新性评估.md、upgrade_U6_innovation_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U6_innovation、U6_summary、R07_u6_argument_chain、R07_u6_ai_record），结论见 U6 校验结果"
if "U6 更新后对 创新性评估.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

old_resp = "2026-12-31 U5：由 DeepSeek Harness 起草 upgrade_U5_selfcitations_JAS.py 与文档，101 项断言 0 失败，3 条 JAS 自引的 DOI 与卷期页与摘要引文与 5 个改写块英文新增句与作者年制条目全部由脚本对冻结稿与升级说明复核，文档三项门禁均过。U5 只做方法定位与文献适配，不改 v0.6 结论、数据与主口径，3 条自引不改变主结论，Yang 2026 摘要来源与 v1 作者年制重排工作量均如实记录。作者手工通读待阶段 6 完成。"
new_resp = old_resp + "\n- 2026-12-31 U6：由 DeepSeek Harness 重读新版手册并起草 upgrade_U6_innovation_JAS.py 与文档，45 项断言 0 失败，旧版归档、四维评分 38/40、四要素、U1 至 U5 累计 359 项断言与关键数值全部由脚本对冻结稿与 JSON 复核，文档三项门禁均过。U6 只做创新性重评，不改 v0.6 结论、数据与主口径，评分保持 38/40 未上调，评分上限、未完成门禁与 v1 装配任务均如实记录。作者手工通读待阶段 6 完成。"
if "2026-12-31 U6：" not in ai:
    assert old_resp in ai
    ai = ai.replace(old_resp, new_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
