# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for R-07 U5."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

MARK = "U5 JAS 本刊自引"

# ---------------- 论证链自检.md ----------------
row = (
    "| JAS 本刊自引与文献适配（U5）：3 条 JAS 文章 Xu 2022（记录链接）、Diop and Kengne 2024（整数值时间序列变点）、Yang et al. 2026（易错计数推断）经 Crossref 与 PubMed 与 paper_get 复核、cite_batch 3/3 ok、retraction_watch 0 changed、retraction_check 3/3 clear，按作者年制在 5 个改写块实质并入，首现顺序 Xu -> Diop -> Yang，自引 3 条达到门槛，v0.6 的 16 条文献中 JAS 论文 0 条且无重复，新增 394 词，数字 6 个 token 全在白名单，禁用词 15 组 0 命中 "
    "| upgrade_U5_selfcitations_JAS.md 第二至八节，upgrade_U5_selfcitations_JAS.json A_metadata_verification 与 C_placement_and_draft_blocks 与 E_reference_entries，upgrade_U5_selfcitations_JAS.py（101 项断言 0 失败） "
    "| 元数据来自 Crossref works API 与 PubMed 与 paper_get，Yang 2026 摘要来自 arXiv 2506.20596 HTML，引文 10 条逐条为存储摘要子串（Xu 3、Diop 3、Yang 4）。首现按 5 个改写块阅读顺序扫描，3 条均在 Introduction 与 Discussion 出现且每条至少 2 次 "
    "| 竞争解释为编辑对方法学贡献与读者群匹配存疑，OEM 退稿原话指 scientific content 与 reader interest。应对为把 3 条 JAS 方法文献按作者年制实质并入方法定位与讨论边界，支撑六算子框架对应用统计读者的可迁移性，不虚构审稿意见 "
    "| 方法定位与文献适配，不新增数据、结果或因果主张，3 条自引不改变主结论。v1 装配时 16 条既有文献须统一转作者年制并重排 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp_line = (
    "\n- JAS 本刊自引并入为改投升级新增：U5 于 2026-12-31 执行，按 2026-12-27 用户令至少 3 条本刊文章、近 5 年、主题直接相关、DOI 核验与正文实质引用的口径，预指定 3 条 JAS 自引、5 个改写块与首现顺序，新增句数字白名单与 15 组禁用词正则先行设定，未按结果调整文献或位置。U5 只做方法定位与文献适配，不改阶段 2 主结果，不新增数据或因果主张。"
)
anchor = "\n\n## 不利与阴性结果"
if "U5 于 2026-12-31 执行" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp_line + anchor, 1)

neg_line = (
    "\n- U5 自引并入的不利或未决项：3 条 JAS 自引对主结果无新增数字，仅承担方法分界职责。U5 新增 394 词使正文由 3,469 词增至 3,863 词（摘要 254 词另计），距 JAS 20 页上限与 v1 目标区间仍需在 U6 装配时统一控制篇幅。Yang 等 2026 仅有 Crossref 元数据而无摘要字段，摘要证据取自同源 arXiv 预印本 2506.20596，已在升级说明第一节写明来源。v0.6 为 Vancouver 编号制，v1 全稿转作者年制的重排工作量未消减，均如实记录。"
)
anchor = "\n\n## 方法复现清单"
if "U5 自引并入的不利或未决项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg_line + anchor, 1)

meth_line = (
    "\n- JAS 本刊自引与文献适配（U5）：脚本 upgrade_U5_selfcitations_JAS.py（49,232 字节、SHA-256 0c9e4117…），输出 upgrade_U5_selfcitations_JAS.json（32,736 字节、SHA-256 8036385c…）与 upgrade_U5_selfcitations_JAS.md（16,586 字节、SHA-256 dc531e2e…），101 项断言 0 失败。输入 v0.6 97e8f5f1…、目标刊推荐 f5e0e00a… 与 U4 JSON 1a408bc3… 全部未改。3 条 JAS 自引：Xu 2022（49(11):2789-2804，DOI 10.1080/02664763.2021.1922615，PMID 35909667）、Diop and Kengne 2024（51(6):1131-1150，DOI 10.1080/02664763.2023.2179567，PMID 38628444）、Yang et al. 2026（Online first:1-22，DOI 10.1080/02664763.2026.2646574，无 PMID），cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，引文 10 条全部为摘要子串（Xu 3、Diop 3、Yang 4）。5 个改写块新增 394 词，首现顺序 Xu -> Diop -> Yang，数字 6 个 token 全在白名单，15 组禁用词 0 命中，仅引用 3 条 JAS 自引。文档 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 47.4 low，防御性命中 0，AI 腔 0）。"
)
anchor = "\n\n## 反防御性写作五问"
if "JAS 本刊自引与文献适配（U5）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth_line + anchor, 1)

old1 = "U4 每个措辞判断与读者含义都带词族命中数、语境分类、主张证据阶梯与量化幅度，包括 20 词族扫描、3 处 driven by 校准点、三种分母口径极差 5.38 与 5.54 个百分点、27 窗口 15 降 2 平 10 升、HAC 区间宽 11.26 至 12.94 倍、异常分离 75.9 倍与 19 组禁用词 0 命中。"
new1 = old1 + "U5 每条 JAS 自引都带 DOI、卷期页、PMID 或摘要来源、证据引文子串命中数与在 5 个改写块中的首现与复用位置，3 条自引均经 cite_batch 与撤稿核对且每条至少 2 次，数字 6 个 token 全过白名单、15 组禁用词 0 命中。"
if "U5 每条 JAS 自引都带" not in arg:
    assert old1 in arg
    arg = arg.replace(old1, new1, 1)

old5 = "U4 承担结论强度校准与读者含义职责，以 20 词族审计、八条主张证据阶梯、五条读数规则与七条措辞规则把证据支持的优势、口径依赖与禁用表述写明，预写三段数字全部过白名单。每项均有明确论证职责与边界。"
new5 = "U4 承担结论强度校准与读者含义职责，以 20 词族审计、八条主张证据阶梯、五条读数规则与七条措辞规则把证据支持的优势、口径依赖与禁用表述写明，预写三段数字全部过白名单。U5 承担方法定位与文献适配职责，把 3 条 JAS 本刊自引并入 Introduction 定位段、Methods A1 与 B 段、Discussion 关系段与讨论末节，明确逐格核对与概率记录链接、方向一致性与模型化变点检验、算术舍入界与误差计数模型三组方法分界。每项均有明确论证职责与边界。"
if "U5 承担方法定位与文献适配职责" not in arg:
    assert old5 in arg
    arg = arg.replace(old5, new5, 1)

change_line = (
    "\n- 2026-12-31（第③步 U5）：完成 JAS 本刊自引并入与参考文献适配。写 upgrade_U5_selfcitations_JAS.py（49,232 字节、SHA-256 0c9e4117…）与 .json（32,736 字节、SHA-256 8036385c…，101 项断言 0 失败）与 .md（16,586 字节、SHA-256 dc531e2e…）。结果：3 条 JAS 自引 Xu 2022、Diop and Kengne 2024、Yang et al. 2026 经 Crossref 与 PubMed 与 paper_get 复核，cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，引文 10 条全部为摘要子串。5 个改写块融入 Introduction 新增段、Methods A1 追加句与 B 段、Discussion 关系段新增段与讨论末节追加句，首现顺序 Xu -> Diop -> Yang，每条至少 2 次且在 Introduction 与 Discussion 均出现。自引 3 条达到门槛，v0.6 的 16 条文献中 JAS 论文 0 条且无重复，新增 394 词，正文 3,469 词升至 3,863 词（摘要 254 词另计）。数字 6 个 token 全在白名单，15 组禁用词 0 命中，仅引用 3 条 JAS 自引。文档三门禁全过（writing-gate AI 率 47.4 low，防御性命中 0，AI 腔 0）。未改 v0.6 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U6 创新性重评与 JAS 英文升级稿 v1 装配。"
)
if "（第③步 U5）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change_line + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md ----------------
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化、U5 JAS 本刊自引并入与参考文献适配与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u5_row = (
    "| U5 JAS 本刊自引与文献适配 | DeepSeek Harness 起草 upgrade_U5_selfcitations_JAS.py 与文档，Python 3.14 确定性执行 | 写 upgrade_U5_selfcitations_JAS.py、.json（32,736 字节、SHA-256 8036385c…，101 项断言 0 失败）与 .md（16,586 字节、SHA-256 dc531e2e…），含 3 条 JAS 本刊自引元数据复核、10 条摘要引文子串核验、5 个改写块英文新增句（394 词）、实质并入清单、JAS 作者年制条目与 NLM 对照、自引计数与字数预算 | 101 项断言逐项核对冻结 v0.6、目标刊推荐与 U4 JSON。3 条自引 cite_batch 3/3 ok、retraction_watch 0 changed、retraction_check 3/3 clear，Xu 2022 与 Diop 2024 经 PubMed 与 Europe PMC，Yang 2026 摘要取自 arXiv 2506.20596 HTML。首现顺序 Xu -> Diop -> Yang，每条至少 2 次且在 Introduction 与 Discussion 均出现，数字 6 token 全在白名单，15 组禁用词 0 命中。文档 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 47.4 low，防御性 0，AI 腔 0）。作者通读待阶段 6 | 是，U5 升级说明与 JAS v1 Introduction 与 Methods 与 Discussion 英文新增句与作者年制参考文献草稿，尚未进入正式稿件 |\n"
)
anchor = "| 文档门禁 |"
if "| U5 JAS 本刊自引与文献适配 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u5_row + anchor, 1)

old_gate_end = "U4 更新后对 upgrade_U4_claim_calibration_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U4_claim、R07_u4_argument_chain、R07_u4_ai_record），结论见 U4 校验结果"
new_gate_end = old_gate_end + "。U5 更新后对 upgrade_U5_selfcitations_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U5_selfcitations、R07_u5_argument_chain、R07_u5_ai_record），结论见 U5 校验结果"
if "U5 更新后对 upgrade_U5_selfcitations_JAS.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

old_resp = "U4 只校准措辞与量化读者含义，不改 v0.6 结论、数据与主口径，3 处 driven by 与 1 处 reflects 已列为 v1 必改，口径翻转与 HAC 含零均如实记录。作者手工通读待阶段 6 完成。"
new_resp = old_resp + "\n- 2026-12-31 U5：由 DeepSeek Harness 起草 upgrade_U5_selfcitations_JAS.py 与文档，101 项断言 0 失败，3 条 JAS 自引的 DOI 与卷期页与摘要引文与 5 个改写块英文新增句与作者年制条目全部由脚本对冻结稿与升级说明复核，文档三项门禁均过。U5 只做方法定位与文献适配，不改 v0.6 结论、数据与主口径，3 条自引不改变主结论，Yang 2026 摘要来源与 v1 作者年制重排工作量均如实记录。作者手工通读待阶段 6 完成。"
if "2026-12-31 U5：" not in ai:
    assert old_resp in ai
    ai = ai.replace(old_resp, new_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
