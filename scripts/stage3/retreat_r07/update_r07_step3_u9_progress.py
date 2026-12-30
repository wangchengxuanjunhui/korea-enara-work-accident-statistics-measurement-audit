# -*- coding: utf-8 -*-
"""Append R-07 step 3 U9 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
STAMP = "2026-12-31 03:29"
MARKER = STAMP

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U9 JAS 英文升级稿 v1 数字对账（判定 FAIL，阻断 1 类）：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U9（Journal of Applied Statistics 标准）："
    "写 _src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_JAS.py 与 check_numbers_en_v1_JAS_result.json（474 项断言 458 通过 16 失败，PASS 0 / FAIL 1 类）、write_r07_u9_report.py 与 阶段3-B-韩国工作事故统计测量审计/数字对账_en_v1_JAS_2026-12-31.md（58,209 字节、648 行）与 upgrade_U9_numbers_v1_JAS.md。"
    "对 Manuscript_en_v1_JAS.md（65,108 字节、319 行、SHA-256 87c6925b… 未改）从年度与行业与规模与季度与 8102 面板与 6 件 ILOSTAT CSV 与 U1 至 U4 JSON 独立重算全部关键数字。"
    "唯一根因为 U3 的 Newey-West HAC 标准误量纲错误：nw_se 返回 sqrt(s/sxx) 而 s 已除以 n，正确为 sqrt(S/sxx²)，标准误放大 sqrt(sxx/n)=sqrt(1827/28)=8.0777 倍，statsmodels 对照确认（RATE 标准误 0.0047098 对 U3 0.0380445）。"
    "五序列正确 HAC 滞后 3 区间为 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、DEATHS [-1.50, -0.10]、DISEASE [4.50, 9.54]，全部排除零，宽比 1.39 至 1.60 倍（U3 记录为四序列含零、宽比 11.26 至 12.94 倍）。"
    "其余 458 项全部通过：R 算子 133 个单元 132 一致与 DEATHS 2003 唯一异常 7.126 对允许界 0.094、D 分解 +3.0531 与 -5.8620 与 -2.9879、C 缺口 156,660 与因子 1.0069325 与 -2.32%、B 三步 kappa 与 R9 区间、E ILOSTAT 19/27 与 LFS 覆盖 36.67 至 78.79 与 +2.39% 对 -2.99%、OLS 与刀切与 bootstrap 逐位复现、8102 比值 2.577982 与表 2 九行与表 3 22 行逐格一致、摘要与 4.4 与结论复述一致。"
    "受影响位置：U3 与 U4 各 .py/.json/.md，主稿 7 处（3.7 两句与表 4 五行与表注与 4.4 第三条与 4.5 局限句），补充表 S6 面板 B，U6 与 创新性评估.md 两处，论证链自检与 AI使用记录，U7 与 U8 说明句。"
    "数字对账_en_v1_JAS_2026-12-31.md 与 upgrade_U9_numbers_v1_JAS.md 均 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS_WITH_WARN（AI 率 52.9 low，防御性 4 为局限类提示）与 PASS（AI 率 47.0 low），论证链自检.md 与 AI使用记录.md 已同步 U9 记录并重跑三件门禁（论证链 PASS_WITH_WARN AI 率 50.6，AI记录 PASS AI 率 53.7），日志存 _src/round027_korea/stage3/retreat_r07/logs/U9_* 与 R07_u9_*。"
    "未改 Manuscript_en_v1_JAS.md（87c6925b… 未变）与 U1 至 U8 冻结产物、v0.6 稿、STROBE v1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "阻断：本稿 16 项数字对账失败未清零，按零容忍不得进入门 A 校样与门 B 复评与投稿。下一步 U10 修正 U3 nw_se 为 sqrt(S/sxx**2) 并重跑 U3，级联更新 U4 与 U6 与创新性评估与主稿 7 处与表 4 与补充表 S6 与 STROBE 锚点与论证链自检与 AI使用记录与 U7 与 U8 校验哈希，重跑 check_numbers_en_v1_JAS.py 至 474 项全过，再入门 A 逐页目检与 20 页上限核对与门 B 至少 3 家不同厂商复评 P0 清零。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，不无限重试未复测），推进下一未完成项 R-07 第③步 U9 数字对账（Journal of Applied Statistics 标准）："
    "写 check_numbers_en_v1_JAS.py 与 .json（474 项断言 458 通过 16 失败，判定 FAIL）与 数字对账_en_v1_JAS_2026-12-31.md（58,209 字节、648 行）与 upgrade_U9_numbers_v1_JAS.md。"
    "唯一根因为 U3 的 Newey-West HAC 标准误量纲错误（sqrt(s/sxx) 应为 sqrt(S/sxx²)，放大 8.0777 倍），五序列正确 HAC 滞后 3 区间 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、DEATHS [-1.50, -0.10]、DISEASE [4.50, 9.54] 全部排除零，宽比 1.39 至 1.60 倍，U3 与 U4 与主稿 3.7 与表 4 与 4.4 与 4.5 与补充表 S6 与 U6 与记录中四序列含零与 11.26 至 12.94 倍表述须在 U10 修正。"
    "其余 458 项覆盖 U1 至 U4、ILOSTAT 与 LFS、R5 至 R9、表 2 与表 3 与摘要与结论全部通过。两件新文档 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate 报告 PASS_WITH_WARN 与 PASS，论证链自检.md 与 AI使用记录.md 已同步 U9 记录并重跑三件门禁。"
    "未改 Manuscript_en_v1_JAS.md（87c6925b… 未变）与 U1 至 U8 冻结产物、v0.6 稿、STROBE v1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，阻断未清零不得入门 A 与门 B，下一步 U10 修正 U3 并级联重跑至 474 项全过。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 03:25"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 03:25 line not found")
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
