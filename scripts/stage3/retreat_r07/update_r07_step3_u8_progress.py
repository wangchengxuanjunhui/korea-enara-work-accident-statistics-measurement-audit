# -*- coding: utf-8 -*-
"""Append R-07 step 3 U8 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
STAMP = "2026-12-31 03:25"
MARKER = STAMP

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U8 JAS 英文升级稿 v1 的 STROBE v1 与补充表 S1 至 S6 重建：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U8（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/STROBE_checklist_en_v1_JAS.md（44 行、15,524 字节、SHA-256 447a64a2…，34 子项 33 Reported 与 1 N/A（6b），适用覆盖 33/33=100%、全部 33/34=97.1%，全部锚点按 Manuscript_en_v1_JAS.md 319 行定位）与 Supplementary_Tables_S1_S6_Korea_JAS.md（330 行、28,000 字节、SHA-256 6e6bc37d…，S1 全 28 年序列、S2 冻结来源含 6 件 ILOSTAT 文件、S3 三处断点与 kappa、S4 十行窗口与 27 个起点窗口、S5 外部基准四面板、S6 舍入区间与盈亏平衡与趋势不确定性与 R5 至 R9 七面板）。"
    "build_u8_strobe_supp_v1_JAS.py 108 项断言 0 失败。两件 writing_check 通过（破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3 偏高，防御性命中 8 与 0，AI 腔 0，无阻断项）。"
    "写 upgrade_U8_strobe_supp_v1_JAS.md（7,460 字节、SHA-256 a8c05ade…），同步 论证链自检.md（53,484 字节、SHA-256 8b0138c0…）与 AI使用记录.md（26,708 字节、SHA-256 08e83eeb…），三件 writing_check 通过、gate_text FAIL 0 与 WARN 0，summary writing-gate PASS（AI 率 52.5 low，防御性 0，AI 腔 0），论证链 PASS_WITH_WARN（AI 率 51.0 low，防御性 5），AI 记录 PASS（AI 率 54.0 low，防御性 1）。"
    "未改 Manuscript_en_v1_JAS.md（87c6925b… 未变）与 v0.6 与 U1 至 U7 输入、STROBE v6、旧补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步 v1 数字对账（逐项回源 v0.6 与阶段 2 与 U1 至 U4 JSON），随后门 A 校样逐页目检并核对 20 页上限，再门 B 至少 3 家不同厂商复评 P0 清零与门 C 与公开仓库同步匿名回读。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U8 JAS v1 的 STROBE 与补充表重建（Journal of Applied Statistics 标准）："
    "写 STROBE_checklist_en_v1_JAS.md（44 行、15,524 字节、447a64a2…，34 子项 33 Reported 与 1 N/A（6b），适用 33/33=100%、全部 33/34=97.1%，锚点全按 v1 319 行定位）与 Supplementary_Tables_S1_S6_Korea_JAS.md（330 行、28,000 字节、6e6bc37d…，S1 全 28 年、S2 含 6 件 ILOSTAT 文件、S3 断点与 kappa、S4 十行窗口与 27 起点、S5 外部基准四面板、S6 不确定性与 R5 至 R9 七面板）。"
    "build_u8_strobe_supp_v1_JAS.py 108 项断言 0 失败，两件 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3，防御性 8 与 0，AI 腔 0，无阻断项）。"
    "写 upgrade_U8_strobe_supp_v1_JAS.md（7,460 字节、a8c05ade…），同步 论证链自检.md（53,484 字节、8b0138c0…）与 AI使用记录.md（26,708 字节、08e83eeb…）并三过。"
    "未改 Manuscript_en_v1_JAS.md（87c6925b… 未变）与 v0.6 与 U1 至 U7 输入、STROBE v6、旧补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 v1 数字对账与门 A 校样逐页目检并核对 20 页上限。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 03:14"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 03:14 line not found")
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
