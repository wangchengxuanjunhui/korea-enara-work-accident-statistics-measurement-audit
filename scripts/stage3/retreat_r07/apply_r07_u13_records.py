# -*- coding: utf-8 -*-
"""Apply R-07 U13 (v1.2 numbers reconciliation) records: append notes to 论证链自检.md
and AI使用记录.md, append progress line to 退稿处理车道进度.md, insert sub-bullet under
R-07 in 退稿处理任务池.md. Idempotent."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
REPORT = os.path.join(S3, "数字对账_en_v1.2_JAS_2026-12-31.md")
SUMMARY = os.path.join(S3, "upgrade_U13_numbers_v1_2_JAS.md")
RESULT = os.path.join(R07, "check_numbers_en_v1_2_JAS_result.json")
MS = os.path.join(S3, "Manuscript_en_v1_2_JAS.md")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


rep_sha, rep_bytes = sha(REPORT)
sum_sha, sum_bytes = sha(SUMMARY)
res_sha, res_bytes = sha(RESULT)
ms_sha, ms_bytes = sha(MS)

AG_NOTE = (
    "\n- 2026-12-31（第③步 U13）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.2 数字对账，"
    "对象 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}…，对账前后未改）。"
    "check_numbers_en_v1_2_JAS.py 478 项断言 0 失败 PASS，首次运行 14 项失败均为文本断言仍指向 v1.1 旧句或旧字节数，逐项改按 v1.2 新句后全部通过。"
    "独立复算确认 3.1 节 133 个印刷可复算单元 132 一致、2003 年死亡前年比分离 7.126 个百分点为允许舍入界 0.0939 的 75.9 倍、计数单元界上限 0.1178、两个 2002 空白复算 -5.20% 与 -22.45%，"
    "3.4 节缺口比 g = 0.6885% 与偏差因子 1.0069325，3.6 节参考人数按 2024 年 21,420,560 与 2025 年 22,754,436，4.4 与 5 节 U4 预写段仅在 P1 B 迁移性从句替换后逐字一致，其余数值与区间复算一致。"
    "写 数字对账_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U13_numbers_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 53.3 与 50.1 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md 与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.2 与补充表 v1.2 与门 A v1.2 逐页校样，随后门 B v1.2 至少 2 家不同厂商含 1 家新厂商复评 P0 清零。"
).format(ms_bytes, ms_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U13：由 DeepSeek Harness 按 v1.2 稿件重跑独立数字对账，起草 check_numbers_en_v1_2_JAS.py 并逐项改写 14 项文本断言，"
    "数值复算断言与冻结输入沿用 U10 版本，并新增 4 项 v1.2 新句与 P1 B 替换核验断言。478 项断言 0 失败，0 处数字不一致，主稿 SHA-256 {}… 未变。"
    "作者手工核验与门 B v1.2 独立复评待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:20 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U13（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.2 数字对账。"
    "写 _src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_2_JAS.py 与 check_numbers_en_v1_2_JAS_result.json（{} 字节、SHA-256 {}…），478 项断言 0 失败 PASS。"
    "首次运行 14 项失败全部为文本断言仍指向 v1.1 旧句或旧字节数（S-02 字节数 54,407 至 54,620、S-04 摘要 185 至 182、3.1 六项 token、3.4 一项 token、3.6 三项 token、4.4 T-I6、Conclusions T-C0），逐项改按 v1.2 新句后全部通过，并新增 4 项 v1.2 新句与 P1 B 迁移性从句替换核验。"
    "独立复算确认 133 个印刷可复算单元 132 一致、2003 年死亡前年比分离 7.126 个百分点为允许舍入界 0.0939 的 75.9 倍、计数单元界上限 0.1178、两个 2002 空白复算 -5.20% 与 -22.45%、缺口比 g = 0.6885% 与因子 1.0069325、参考人数 2024 年 21,420,560 与 2025 年 22,754,436、HAC 五序列区间排除零与宽比 1.39 至 1.60、表 2 与表 3 逐格与摘要与结论全部一致。"
    "写 数字对账_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U13_numbers_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 53.3 与 50.1 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.2 与补充表 S1 至 S6 v1.2 与门 A v1.2 逐页校样，随后门 B v1.2 至少 2 家不同厂商含 1 家新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(res_bytes, res_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:20 新版手册已读（2026-12-30），已完成第③步 U13 JAS 英文升级稿 v1.2 数字对账："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U13（Journal of Applied Statistics 标准）："
    "写 _src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_2_JAS.py 与 check_numbers_en_v1_2_JAS_result.json（{} 字节、SHA-256 {}…），478 项断言 0 失败 PASS。"
    "首次运行 14 项失败全部为文本断言仍指向 v1.1 旧句或旧字节数，逐项改按 v1.2 新句后全部通过，并新增 4 项 v1.2 新句与 P1 B 迁移性从句替换核验。"
    "独立复算确认 133 个印刷可复算单元 132 一致、2003 年死亡前年比分离 7.126 个百分点为允许舍入界 0.0939 的 75.9 倍、计数单元界上限 0.1178、两个 2002 空白复算 -5.20% 与 -22.45%、"
    "缺口比 g = 0.6885% 与因子 1.0069325、参考人数 2024 年 21,420,560 与 2025 年 22,754,436、HAC 五序列区间排除零与宽比 1.39 至 1.60、表 2 与表 3 逐格与摘要与结论全部一致。"
    "写 数字对账_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U13_numbers_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 53.3 与 50.1 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.2 与补充表 S1 至 S6 v1.2 与门 A v1.2 逐页校样，随后门 B v1.2 至少 2 家不同厂商含 1 家新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(res_bytes, res_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U13"), (AI, AI_NOTE, "2026-12-31 U13")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 U13" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U13" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:16 新版手册已读") and "v1.2 修订" in ln:
            idx = i
            break
    if idx is None:
        print("v1.2 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, RESULT, REPORT, SUMMARY, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
