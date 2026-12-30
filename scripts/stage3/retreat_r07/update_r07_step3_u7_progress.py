# -*- coding: utf-8 -*-
"""Append R-07 step 3 U7 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
STAMP = "2026-12-31 03:14"
MARKER = STAMP

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U7 JAS 英文升级稿 v1 装配与验证：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U7（Journal of Applied Statistics 标准）："
    "装配阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_JAS.md（319 行、65,108 字节、SHA-256 87c6925b…），非结构单段摘要 199 词、关键词 6、正文 7,286 词、20 条作者年制文献（16 条原有加 3 条 JAS 自引加 1 条 ILOSTAT 数据源）与 4 表 3 图，补充表 S1 至 S6 均有指针。"
    "题名 Six measurement operators for auditing official statistics: application to South Korea's work accident series, 1998-2025，摘要与引言结论前置，2.4 节写六算子 R/D/C/B/M/L 与适用条件，2.5 至 2.7 节写外部官方基准与不确定性及 R1 至 R9，3.1 至 3.8 节写算子和基准结果与 2003 年唯一异常、2025 年分母分解、闭合缺口 156,660、断点方向与 ILOSTAT 与 LFS 覆盖界，4.5 节写五条读数规则，4.6 节写局限含 HAC 四序列含零与窗口方向翻转，删除 OEM Key messages，driven by 与 reflects 与 significant 各 0 处，U4 摘要结论句与 Implications 段与 Conclusions 段及 U5 五块逐字在位。"
    "检查脚本 check_en_v1_JAS.py 与 check_en_v1_JAS_result.json 239 项断言 0 失败。"
    "门禁：writing_check 通过（65,104 字，破折号 0 分号 0 省略号 0），gate_text FAIL 0 与 WARN 0，writing-gate PASS（AI 率 26.4 low，防御性命中 1 为 Limitations 标题非阻断，AI 腔 0），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "写 upgrade_U7_assembly_v1_JAS.md（8,104 字节、SHA-256 4f45f99f…），同步 论证链自检.md（47,851 字节、SHA-256 db62e889…）与 AI使用记录.md（24,596 字节、SHA-256 074d8a87…），三件均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS 或 PASS_WITH_WARN（仅 limitation_marker advisory，AI 腔 0）。"
    "未改 Manuscript_draft_v0.6.md（97e8f5f1… 未变）与 U1 至 U6 输入、STROBE、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步重建 STROBE v1 与补充材料 S1 至 S6（含 S5 外部基准与 S6 不确定性与稳健性），随后 v1 数字对账与门 A 校样逐页目检并核对 20 页上限。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U7 JAS 英文升级稿 v1 装配与验证（Journal of Applied Statistics 标准）："
    "写 Manuscript_en_v1_JAS.md（319 行、65,108 字节、87c6925b…），非结构摘要 199 词、关键词 6、正文 7,286 词、20 条作者年制文献含 3 条 JAS 自引与 1 条 ILOSTAT 数据源、4 表 3 图，U1 六算子与 U2 外部基准与 U3 不确定性与 R5 至 R9 与 U4 结论强度与五条读数规则与 U5 五块全部落地，删除 OEM Key messages，driven by 与 reflects 与 significant 清零。"
    "检查脚本 check_en_v1_JAS.py 239 项断言 0 失败。门禁 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 26.4 low，防御性 1 非阻断，AI 腔 0）、check_correspondence_email PASS、paper_quality_gate PASS 100/100；写 upgrade_U7_assembly_v1_JAS.md（8,104 字节、4f45f99f…），同步 论证链自检.md（47,851 字节、db62e889…）与 AI使用记录.md（24,596 字节、074d8a87…）并三过。"
    "未改 v0.6 稿（97e8f5f1… 未变）与 U1 至 U6 输入、STROBE、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步重建 STROBE v1 与补充材料 S1 至 S6 并做 v1 数字对账与门 A 校样逐页目检。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 03:12"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 03:12 line not found")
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
