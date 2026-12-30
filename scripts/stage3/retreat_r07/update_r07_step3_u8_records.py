# -*- coding: utf-8 -*-
"""Update 论证链自检.md and AI使用记录.md for R-07 step 3 U8 (STROBE v1 and supplementary tables S1-S6)."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

# ---------------- 论证链自检.md ----------------
old_hdr = "> v1 状态：2026-12-31 已装配 `阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_JAS.md`（319 行、65,108 字节、SHA-256 87c6925be3c6f06219415c7354febf52d00d14ff13cfb870aeaa88874747b5b7），下表保留 v0.6 行号证据并新增 v1 装配行。"
new_hdr = old_hdr + "\n> v1 配套：2026-12-31 U8 已重建 `STROBE_checklist_en_v1_JAS.md`（34 子项 33 Reported 与 1 N/A，适用覆盖 33/33=100%，33/34=97.1%）与 `Supplementary_Tables_S1_S6_Korea_JAS.md`（S1 至 S6 全部面板），均锚定 v1 主稿 319 行行号。"
if "v1 配套：2026-12-31 U8 已重建" not in arg:
    assert old_hdr in arg
    arg = arg.replace(old_hdr, new_hdr, 1)

MARK = "STROBE v1 与补充表 S1 至 S6 重建（U8）"
row = (
    "| STROBE v1 与补充表 S1 至 S6 重建（U8）：STROBE_checklist_en_v1_JAS.md 44 行、15,524 字节、SHA-256 447a64a2…，34 子项 33 Reported 与 1 N/A（6b），适用覆盖 33/33=100%、全部 33/34=97.1%，全部锚点为 Manuscript_en_v1_JAS.md 319 行行号。Supplementary_Tables_S1_S6_Korea_JAS.md 330 行、28,000 字节、SHA-256 6e6bc37d…，S1 全 28 年序列、S2 冻结来源含 6 件 ILOSTAT 文件、S3 三处断点与 kappa、S4 十行窗口与 27 个起点窗口、S5 外部基准四面板、S6 舍入区间与盈亏平衡与趋势不确定性与 R5 至 R9 七面板 "
    "| STROBE_checklist_en_v1_JAS.md，Supplementary_Tables_S1_S6_Korea_JAS.md，build_u8_strobe_supp_v1_JAS.py 与 build_u8_strobe_supp_v1_result.json（108 项断言 0 失败），logs/writing_check、gate_text、writing-gate 六份日志，upgrade_U8_strobe_supp_v1_JAS.md 第一至三节 "
    "| 锚点由脚本逐条定位并断言，S1 值取自冻结 Table_S1_full_series_1998_2025.csv 并与面板一致，S4 十行与 27 窗口逐项对面板复算一致，S5 的 27 年比对与 24 年率复算与 24 年覆盖与 18 项汇总取自 U2 JSON，S6 五序列趋势与 HAC 滞后 1 至 4 与 bootstrap 与刀切与 R5 至 R9 全部取自 U3 JSON，缺口 156,660 与因子 1.0069325 与最坏分摊逐类核对 "
    "| 文档配套重建，不新增分析、数据或结论，S5 与 S6 只把已冻结的 U2 与 U3 结果转为投表格版式，LFS 分母率仍标为覆盖基准，极端分摊仍标为上界，条目标注沿用 v0.6 既有主张与边界 "
    "| 阶段 3 配套材料完成，STROBE 覆盖 97.1%，不替代门 A 与门 B。v1 数字对账、门 A 校样逐页目检与 20 页上限核对、门 B 至少 3 家不同厂商复评 P0 清零、门 C、公开仓库同步匿名回读、Title Page 与 Cover Letter 与投稿包与阶段 6 检查记录均未完成 |"
)
anchor = "\n\n## 假设是否预先锁定"
if MARK not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + row + anchor, 1)

hyp = (
    "\n- STROBE v1 与补充表 S1 至 S6 重建（U8）为文档配套：U8 于 2026-12-31 执行，STROBE 只按 v1 现有章节与行号重锚，补充表 S1 至 S6 只把冻结的阶段 2 面板与 U1 至 U3 JSON 结果转为表格，不新增任何分析、样本、阈值或结论，不按结果调整假设。"
)
anchor = "\n\n## 不利与阴性结果"
if "STROBE v1 与补充表 S1 至 S6 重建（U8）为文档配套" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, hyp + anchor, 1)

neg = (
    "\n- U8 配套材料的未决项：STROBE v1 与 S1 至 S6 仅为报告与补充材料，不改变任何数值与主张。S5 的外部基准只覆盖致死事件与就业总量分母，LFS 分母率仍是覆盖基准，S6 的极端分摊仍是上界，HAC 区间含零与窗口方向翻转在 S6 面板 B 与 D 照实列出。writing-gate 对两件新文件判定 PASS_WITH_WARN 仅因 AI 率 60.7 与 65.3 偏高，防御性命中 8 与 0 与 AI 腔 0，无阻断项。v1 数字对账、门 A 校样逐页目检与 20 页上限核对、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、公开仓库同步匿名回读、Title Page 与 Cover Letter 与投稿包与阶段 6 检查记录均未完成。"
)
anchor = "\n\n## 方法复现清单"
if "U8 配套材料的未决项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg + anchor, 1)

meth = (
    "\n- STROBE v1 与补充表 S1 至 S6（U8）：脚本 build_u8_strobe_supp_v1_JAS.py（108 项断言 0 失败），输出 STROBE_checklist_en_v1_JAS.md（44 行、15,524 字节、SHA-256 447a64a2…）与 Supplementary_Tables_S1_S6_Korea_JAS.md（330 行、28,000 字节、SHA-256 6e6bc37d…）。STROBE 34 子项锚点全部按 Manuscript_en_v1_JAS.md 319 行定位并断言，33 Reported 与 1 N/A（6b）。S1 取自冻结 CSV 并与面板逐值一致，S4 十行窗口与 27 个起点窗口逐项复算一致，S5 取自 U2 JSON 的 27 年比对与 24 年率复算与 24 年覆盖与 18 项汇总，S6 取自 U3 JSON 的舍入区间与盈亏平衡与五序列 OLS 与 HAC 滞后 1 至 4 与 bootstrap 与刀切与 R5 网格与 R6 窗口与 R7 分段趋势与 R8 缺口分摊与 R9 区间。两件 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3，防御性命中 8 与 0，AI 腔 0），日志存 _src/round027_korea/stage3/retreat_r07/logs/。"
)
anchor = "\n\n## 反防御性写作五问"
if "STROBE v1 与补充表 S1 至 S6（U8）：脚本 build_u8_strobe_supp_v1_JAS.py" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth + anchor, 1)

nh_add = (
    "\n- 2026-12-31 U8 配套重建：STROBE v1 与 S1 至 S6 全部锚定 Manuscript_en_v1_JAS.md 319 行行号与冻结面板，摘要与结论前置的 v1 结构未变，每条主结论在 S1 至 S6 有对应表格，LFS 覆盖与替代分母、HAC 含零、窗口方向翻转与缺口极端分摊等不利结果在补充表照实列出，未删除或改写。"
)
anchor_nh = "\n- 阶段 6 归档："
if "2026-12-31 U8 配套重建" not in arg:
    assert anchor_nh in arg
    arg = arg.replace(anchor_nh, nh_add + anchor_nh, 1)

change = (
    "\n- 2026-12-31（第③步 U8）：完成 STROBE v1 与补充表 S1 至 S6 重建。写 STROBE_checklist_en_v1_JAS.md（44 行、15,524 字节、SHA-256 447a64a2…，34 子项 33 Reported 与 1 N/A（6b），适用 33/33=100%、全部 33/34=97.1%，锚点全部按 v1 319 行定位）与 Supplementary_Tables_S1_S6_Korea_JAS.md（330 行、28,000 字节、SHA-256 6e6bc37d…，S1 全 28 年、S2 来源含 6 件 ILOSTAT、S3 断点与 kappa、S4 窗口含 27 起点、S5 外部基准四面板、S6 不确定性与 R5 至 R9 七面板）。build_u8_strobe_supp_v1_JAS.py 108 项断言 0 失败。两件 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3，防御性命中 8 与 0，AI 腔 0）。未改 Manuscript_en_v1_JAS.md（87c6925b… 未变）与 v0.6 与 U1 至 U7 输入、STROBE v6、旧补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 v1 数字对账（逐项回源）与门 A 校样逐页目检并核对 20 页上限。"
)
if "（第③步 U8）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change + "\n"

ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md ----------------
old_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化、U5 JAS 本刊自引并入与参考文献适配、U6 JAS 改投版创新性重评、U7 JAS 英文升级稿 v1 装配与 JAS 改投准备。"
new_scope = "以及 2026-12-31 第③步 U1 方法框架形式化、U2 外部官方基准对照、U3 不确定性与稳健性敏感性分析、U4 结论强度校准与读者含义量化、U5 JAS 本刊自引并入与参考文献适配、U6 JAS 改投版创新性重评、U7 JAS 英文升级稿 v1 装配、U8 JAS v1 的 STROBE 与补充表 S1 至 S6 重建与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u8_row = (
    "| U8 STROBE v1 与补充表 S1 至 S6 重建 | DeepSeek Harness 重读新版手册并起草 build_u8_strobe_supp_v1_JAS.py 与两份英文配套材料，Python 3.14 确定性校验 | 写 STROBE_checklist_en_v1_JAS.md（44 行、15,524 字节、SHA-256 447a64a2…，34 子项 33 Reported 与 1 N/A（6b），适用 33/33=100%，全部 33/34=97.1%）与 Supplementary_Tables_S1_S6_Korea_JAS.md（330 行、28,000 字节、SHA-256 6e6bc37d…，S1 至 S6 共七面板与 10 张分表），写 summary md upgrade_U8_strobe_supp_v1_JAS.md | build_u8_strobe_supp_v1_JAS.py 108 项断言 0 失败，STROBE 锚点行号与冻结 CSV 与面板与 U2 JSON 与 U3 JSON 逐项核对，S1 与面板一致，S4 复算一致，S5 与 S6 全部取自 JSON。两件 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3，防御性命中 8 与 0，AI 腔 0）。作者通读待阶段 6 | 是，正式投稿配套材料，与 v1 主稿一致，未进投稿包 |\n"
)
anchor = "| 文档门禁 |"
if "| U8 STROBE v1 与补充表 S1 至 S6 重建 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u8_row + anchor, 1)

old_gate_end = "U7 更新后对 Manuscript_en_v1_JAS.md、upgrade_U7_assembly_v1_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，并对阶段 3 目录跑 check_correspondence_email 与 paper_quality_gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（Manuscript_en_v1_JAS、U7_assembly、R07_u7_argument_chain、R07_u7_ai_record、check_correspondence_email_R07_v1、paper_quality_gate_R07_v1），结论见 U7 校验结果"
new_gate_end = old_gate_end + "。U8 更新后对 STROBE_checklist_en_v1_JAS.md、Supplementary_Tables_S1_S6_Korea_JAS.md、upgrade_U8_strobe_supp_v1_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（STROBE_v1、S1_S6、U8_summary、R07_u8_argument_chain、R07_u8_ai_record），结论见 U8 校验结果"
if "U8 更新后对 STROBE_checklist_en_v1_JAS.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

old_resp = "- 2026-12-31 U7：由 DeepSeek Harness 重读新版手册并起草 Manuscript_en_v1_JAS.md、check_en_v1_JAS.py 与 upgrade_U7_assembly_v1_JAS.md，239 项断言 0 失败，摘要 199 词、正文 7,286 词、20 条作者年制文献与 4 表 3 图全部由脚本对冻结 v0.6 与 U1 至 U6 输入复核，U4 三段与 U5 五块逐字在位，文档与主稿三项门禁均过，check_correspondence_email 与 paper_quality_gate 均 PASS。U7 只做结构与文字装配，不改 v0.6 结论、数据与主口径，不新增数据或因果主张，补齐输入与旧版状态均如实记录。作者手工通读与门 B 独立复核待阶段 6 完成。"
if "2026-12-31 U8：" not in ai:
    assert old_resp in ai
    u8_resp = old_resp + "\n- 2026-12-31 U8：由 DeepSeek Harness 重读新版手册并起草 STROBE_checklist_en_v1_JAS.md、Supplementary_Tables_S1_S6_Korea_JAS.md、build_u8_strobe_supp_v1_JAS.py 与 upgrade_U8_strobe_supp_v1_JAS.md，108 项断言 0 失败，STROBE 34 子项锚点与 S1 至 S6 全部数值由脚本对冻结面板与 U2 与 U3 JSON 复核，两件 writing_check 通过与 gate_text FAIL 0 与 WARN 0，writing-gate 为 PASS_WITH_WARN 仅 AI 率偏高。U8 只做报告与补充材料配套，不改主稿结论、数据与主口径，不新增分析或因果主张，LFS 覆盖基准与最坏分摊上界与 HAC 含零均照实列出。作者手工通读与门 B 独立复核待阶段 6 完成。"
    ai = ai.replace(old_resp, u8_resp, 1)

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
