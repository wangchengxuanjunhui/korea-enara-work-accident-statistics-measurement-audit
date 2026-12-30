# -*- coding: utf-8 -*-
"""Update 论证链自检.md and AI使用记录.md for R-07 step 3 U9 (numbers reconciliation, HAC discrepancy found)."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-韩国工作事故统计测量审计"
ARG = STAGE3 / "论证链自检.md"
AI = STAGE3 / "AI使用记录.md"

arg = ARG.read_text(encoding="utf-8")
ai = AI.read_text(encoding="utf-8")

# ---------------- 论证链自检.md ----------------
u9_row = (
    "| U9 数字对账（独立重算）：`Manuscript_en_v1_JAS.md` 474 项检查 458 项通过、16 项失败，判定 FAIL，唯一根因为 U3 的 Newey-West HAC 标准误量纲错误（`sqrt(s/sxx)` 应为 `sqrt(S/sxx²)`，放大 8.08 倍），五序列正确 HAC 滞后 3 区间为 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、DEATHS [-1.50, -0.10]、DISEASE [4.50, 9.54]，全部排除零，宽比 1.39 至 1.60 倍。其余 458 项覆盖 U1 至 U4、ILOSTAT 与 LFS、R5 至 R9、表 2 与表 3 与摘要与结论全部通过 "
    "| 数字对账_en_v1_JAS_2026-12-31.md（58,209 字节、648 行），_src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_JAS.py 与 check_numbers_en_v1_JAS_result.json（474 项，458 PASS 与 16 FAIL），write_r07_u9_report.py，upgrade_U9_numbers_v1_JAS.md，logs/U9_numbers 三件日志与 U9_summary 三件日志 "
    "| 从年度与行业与规模与季度与 8102 面板与 6 件 ILOSTAT CSV 与 U1 至 U4 JSON 独立重算全部数字。OLS 与 t 区间、刀切、固定种子 bootstrap 逐位复现 U3。HAC 按标准 Newey-West 公式并与 statsmodels 对照，确认 U3 的 `nw_se` 把标准误放大 sqrt(sxx/n)=8.0777 倍，16 项失败全部来自该根因 "
    "| 竞争解释为 U3 公式或本文复算有误。statsmodels 与公式推导一致指向 U3 量纲错误。正确 HAC 区间下五序列均排除零，宽比 1.39 至 1.60 倍，与主稿 3.7 与表 4 与 4.4 与 4.5 及 U4 读者含义 I3 与 U6 与补充表 S6 的记录冲突。对账本身不改数据与结论，修正留待 U10 "
    "| 数字对账 FAIL，阻断处为 U3 HAC 公式。R-07 在 U10 修正 U3 与级联更新 U4 与 U6 与主稿 7 处与表 4 与补充表 S6 与 STROBE 锚点与记录，并重跑 U7 与 U8 校验与本对账脚本至 474 项全过之前不得进入门 A 与门 B 与投稿 |"
)
anchor = "\n\n## 假设是否预先锁定"
if "| U9 数字对账（独立重算）" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, "\n" + u9_row + anchor, 1)

neg = (
    "\n- U9 数字对账发现的阻断项（待 U10 修正）：U3 的 Newey-West HAC 标准误公式量纲错误使 HAC 区间偏宽 8.08 倍，五序列正确 HAC 滞后 3 区间全部排除零而不是四序列含零。因此本文件核心结论证据表中的不确定性与稳健性矩阵行与 U7 与 U8 行与不利与阴性结果段与 U3 与 U4 变更记录中的 HAC 四序列含零与 11.26 至 12.94 倍表述均以 U9 对账复算为准，修正完成前不得引用，也不得进入门 A 与门 B 与投稿。其余 458 项数字与表图与结论对账通过。"
)
anchor = "\n\n## 方法复现清单"
if "U9 数字对账发现的阻断项" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, neg + anchor, 1)

meth = (
    "\n- U9 数字对账：脚本 `_src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_JAS.py` 读取冻结的年度与行业与规模与季度与 8102 面板与 6 件 ILOSTAT CSV 与 U1 至 U4 JSON，474 项断言 458 通过 16 失败。输出 `数字对账_en_v1_JAS_2026-12-31.md`（58,209 字节、648 行）与 `upgrade_U9_numbers_v1_JAS.md`，两者 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 报告 PASS_WITH_WARN（AI 率 52.9 low，防御性 4 为局限类提示）与 PASS（AI 率 47.0 low）。日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。"
)
anchor = "\n\n## 反防御性写作五问"
if "U9 数字对账：脚本" not in arg:
    assert anchor in arg
    arg = arg.replace(anchor, meth + anchor, 1)

change = (
    "\n- 2026-12-31（第③步 U9）：完成 JAS 英文升级稿 v1 数字对账，判定 FAIL。写 check_numbers_en_v1_JAS.py 与 .json（474 项，458 PASS 与 16 FAIL）与 数字对账_en_v1_JAS_2026-12-31.md（58,209 字节、648 行）与 upgrade_U9_numbers_v1_JAS.md。唯一根因为 U3 的 Newey-West HAC 标准误 `sqrt(s/sxx)` 量纲错误，放大 8.0777 倍，五序列正确 HAC 滞后 3 区间为 [-2.12, -0.30]、[-2.62, -1.08]、[-6.57, -5.18]、[-1.50, -0.10]、[4.50, 9.54]，全部排除零，宽比 1.39 至 1.60 倍。其余 458 项覆盖 U1 至 U4 与 ILOSTAT 与 LFS 与 R5 至 R9 与表 2 与表 3 与摘要与结论全部通过。未改 JAS v1 主稿、U1 至 U8 冻结产物、v0.6 稿、STROBE v1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成并停在 U10 修正。下一步 U10 修正 U3 的 nw_se 并级联更新 U4 与 U6 与主稿 7 处与表 4 与补充表 S6 与 STROBE 锚点与记录，重跑 U7 与 U8 校验与本对账脚本至 474 项全过。"
)
if "（第③步 U9）" not in arg:
    arg = arg.rstrip("\n") + "\n" + change + "\n"
ARG.write_text(arg, encoding="utf-8", newline="\n")
print("ARG updated", len(arg.encode("utf-8")))

# ---------------- AI使用记录.md ----------------
old_scope = "、U8 JAS v1 的 STROBE 与补充表 S1 至 S6 重建与 JAS 改投准备。"
new_scope = "、U8 JAS v1 的 STROBE 与补充表 S1 至 S6 重建、U9 JAS v1 独立重算数字对账与 JAS 改投准备。"
if old_scope in ai:
    ai = ai.replace(old_scope, new_scope, 1)

u9_row = (
    "| U9 JAS v1 数字对账 | DeepSeek Harness 重读新版手册并起草 check_numbers_en_v1_JAS.py 与 write_r07_u9_report.py，Python 3.14 与 numpy 与 SciPy 确定性重算，statsmodels 对照 HAC | 读冻结面板与 U1 至 U4 JSON 与 6 件 ILOSTAT CSV，474 项检查 458 通过 16 失败，写 数字对账_en_v1_JAS_2026-12-31.md（58,209 字节、648 行）与 upgrade_U9_numbers_v1_JAS.md。唯一根因为 U3 Newey-West HAC 标准误量纲错误（放大 8.08 倍），五序列正确 HAC 滞后 3 区间全部排除零，宽比 1.39 至 1.60 倍 | 474 项断言独立重算 OLS 与刀切与固定种子 bootstrap 与 R5 至 R9 与 ILOSTAT 与 LFS 与表 2 与表 3，458 项通过。16 项失败全部指向 U3 HAC 公式，statsmodels 对照确认正确标准误 0.0047098 对 U3 0.0380445。两件文档 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 报告 PASS_WITH_WARN 与 PASS。未改稿件与上游冻结产物 | 是，对账记录与门禁证据，不改主稿与数据 |\n"
)
anchor = "| 文档门禁 |"
if "| U9 JAS v1 数字对账 |" not in ai:
    assert anchor in ai
    ai = ai.replace(anchor, u9_row + anchor, 1)

old_gate_end = "U8 更新后对 STROBE_checklist_en_v1_JAS.md、Supplementary_Tables_S1_S6_Korea_JAS.md、upgrade_U8_strobe_supp_v1_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（STROBE_v1、S1_S6、U8_summary、R07_u8_argument_chain、R07_u8_ai_record），结论见 U8 校验结果"
new_gate_end = old_gate_end + "。U9 更新后对 数字对账_en_v1_JAS_2026-12-31.md、upgrade_U9_numbers_v1_JAS.md、论证链自检.md 与本记录重跑 writing_check、gate_text 与 writing-gate，日志存 _src/round027_korea/stage3/retreat_r07/logs/（U9_numbers、U9_summary、R07_u9_argument_chain、R07_u9_ai_record）"
if "U9 更新后对 数字对账_en_v1_JAS_2026-12-31.md" not in ai:
    assert old_gate_end in ai
    ai = ai.replace(old_gate_end, new_gate_end, 1)

u9_resp = "\n- 2026-12-31 U9：由 DeepSeek Harness 重读新版手册并起草 check_numbers_en_v1_JAS.py 与 write_r07_u9_report.py，474 项断言 458 通过 16 失败，独立重算发现 U3 的 Newey-West HAC 标准误量纲错误（放大 8.08 倍），正确 HAC 滞后 3 区间五序列全排除零、宽比 1.39 至 1.60 倍，与主稿 3.7 与表 4 与 4.4 与 4.5 与 U4 读者含义 I3 与 U6 与补充表 S6 冲突。U9 只做对账与阻断记录，不改稿件与上游冻结产物，结论与受影响位置全部如实写入报告与记录，修正列为 U10。作者手工通读与门 B 独立复核待 U10 修正后阶段 6 完成。"
if "2026-12-31 U9：" not in ai:
    anchor_resp = "- 2026-12-31 U8："
    assert anchor_resp in ai
    idx = ai.index(anchor_resp)
    end = ai.index("\n", idx)
    ai = ai[:end] + u9_resp + ai[end:]

AI.write_text(ai, encoding="utf-8", newline="\n")
print("AI updated", len(ai.encode("utf-8")))
