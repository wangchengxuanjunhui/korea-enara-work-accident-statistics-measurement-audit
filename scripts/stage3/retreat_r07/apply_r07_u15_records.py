# -*- coding: utf-8 -*-
"""Apply R-07 U15 (v1.3 numbers reconciliation) records: append notes to 论证链自检.md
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
REPORT = os.path.join(S3, "数字对账_en_v1.3_JAS_2026-12-31.md")
SUMMARY = os.path.join(S3, "upgrade_U15_numbers_v1_3_JAS.md")
RESULT = os.path.join(R07, "check_numbers_en_v1_3_JAS_result.json")
MS = os.path.join(S3, "Manuscript_en_v1_3_JAS.md")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


rep_sha, rep_bytes = sha(REPORT)
sum_sha, sum_bytes = sha(SUMMARY)
res_sha, res_bytes = sha(RESULT)
ms_sha, ms_bytes = sha(MS)

AG_NOTE = (
    "\n- 2026-12-31（第③步 U15）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.3 数字对账，"
    "对象 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}…，对账前后未改）。"
    "check_numbers_en_v1_3_JAS.py 507 项断言 0 失败 PASS，首次运行 5 项失败全部为文本断言仍指向 v1.2 旧句或旧字节数（S-02 字节数 54,620 至 54,934、R-T-05、R-T-11、R-T-21 与 R-T-33），逐项改按 v1.3 新句后全部通过，"
    "并将 maximum 2.647 与 around 0.39 per 10,000 两个 token 合并为一条，新增 30 项 V13 断言覆盖 P1-1 与接受的 P2（12 项新句在场、8 项 v1.2 旧句清零、5 项新数字独立复算、5 项冻结与结构核验）。"
    "独立复算确认 P1-1 两种精度口径下 c_hat_t 取两位小数 3.69 时允许舍入界 0.0939 与 75.9 倍，未取整 3.6852 时 0.0891 与 80.0 倍，分离 7.126 均远超两界，2003 年异常结论不变。"
    "R5 容差 0.04 时 11 个单元失配即 2003 年死亡前年比 1 个加另外 10 个，0.05 至 0.50 只余 1 个。2001 年事故死亡率 1.47 至 2002 年 1.14 复算 -22.45%。最大率单元允许界 2.647 属 2024 年事故死亡率前年比 0.39 至 0.39。"
    "2003 年 300 人以下水平 0.92% 至 1.02% 复算 +10.87% 对应印刷 10.9%。v1.3 相对 v1.2 只在 11 行存在修订（第 27、43、81、85、109、125、153、157、163、264、293 行），摘要逐字相同，causal 计数 5 未变，其余数值与区间复算一致。"
    "写 数字对账_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U15_numbers_v1_3_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 51.8 与 50.3 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_3_JAS.md 与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.3 与补充表 v1.3 与门 A v1.3 逐页校样并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(ms_bytes, ms_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U15：由 DeepSeek Harness 按 v1.3 稿件重跑独立数字对账，起草 check_numbers_en_v1_3_JAS.py 并逐项改写 5 项文本断言，"
    "数值复算断言与冻结输入沿用 U10 版本，新增 30 项 V13 断言（新句在场、旧句清零、新数字独立复算、冻结与结构核验）。"
    "507 项断言 0 失败，0 处数字不一致，主稿 SHA-256 {}… 未变。作者手工核验与门 B 最终确认待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:46 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U15（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.3 数字对账。"
    "写 _src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_3_JAS.py 与 check_numbers_en_v1_3_JAS_result.json（{} 字节、SHA-256 {}…），507 项断言 0 失败 PASS。"
    "首次运行 5 项失败全部为文本断言仍指向 v1.2 旧句或旧字节数（S-02 字节数 54,620 至 54,934、R-T-05 与 R-T-11 与 R-T-21 与 R-T-33），逐项改按 v1.3 新句后全部通过；将 maximum 2.647 与 around 0.39 per 10,000 两个 token 合并为一条，新增 30 项 V13 断言覆盖 P1-1 与接受的 P2。"
    "独立复算确认 c_hat_t 取两位小数 3.69 时允许界 0.0939 与 75.9 倍、未取整 3.6852 时 0.0891 与 80.0 倍，分离 7.126 均远超两界；R5 容差 0.04 时 11 个单元失配（2003 年死亡前年比 1 个加另外 10 个），0.05 至 0.50 只余 1 个；2001 年 1.47 至 2002 年 1.14 复算 -22.45%；最大率单元界 2.647 属 2024 年事故死亡率前年比 0.39 至 0.39；2003 年 300 人以下水平 0.92% 至 1.02% 复算 +10.87%。"
    "v1.3 相对 v1.2 只在 11 行存在修订（第 27、43、81、85、109、125、153、157、163、264、293 行），摘要逐字相同，causal 计数 5 未变，其余数值与区间与表 2 与表 3 与摘要与结论全部一致。"
    "写 数字对账_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U15_numbers_v1_3_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 51.8 与 50.3 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.3 与补充表 S1 至 S6 v1.3 与门 A v1.3 逐页校样并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(res_bytes, res_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:46 新版手册已读（2026-12-30），已完成第③步 U15 JAS 英文升级稿 v1.3 数字对账："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U15（Journal of Applied Statistics 标准）："
    "写 _src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_3_JAS.py 与 check_numbers_en_v1_3_JAS_result.json（{} 字节、SHA-256 {}…），507 项断言 0 失败 PASS。"
    "首次运行 5 项失败全部为文本断言仍指向 v1.2 旧句或旧字节数，逐项改按 v1.3 新句后全部通过；将两个 token 合并为一条，新增 30 项 V13 断言覆盖 P1-1 与接受的 P2（12 项新句在场、8 项旧句清零、5 项新数字独立复算、5 项冻结与结构核验）。"
    "独立复算确认 c_hat_t 两位小数 3.69 得允许界 0.0939 与 75.9 倍、精确 3.6852 得 0.0891 与 80.0 倍，分离 7.126 均远超两界；R5 容差 0.04 时 11 个单元失配（2003 年 1 个加 10 个），0.05 至 0.50 只余 1 个；2001 年 1.47 至 2002 年 1.14 复算 -22.45%；最大率单元界 2.647 属 2024 年 0.39 至 0.39；2003 年 300 人以下水平 0.92% 至 1.02% 复算 +10.87%；133 个可复算单元 132 一致，计数界上限 0.1178，表 2 与表 3 逐格与摘要与结论全部一致。"
    "v1.3 相对 v1.2 只在 11 行存在修订（第 27、43、81、85、109、125、153、157、163、264、293 行），摘要逐字相同，causal 计数 5 未变。"
    "写 数字对账_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U15_numbers_v1_3_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 51.8 与 50.3 low），check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重建 STROBE v1.3 与补充表 S1 至 S6 v1.3 与门 A v1.3 逐页校样并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(res_bytes, res_sha[:8], rep_bytes, rep_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U15"), (AI, AI_NOTE, "2026-12-31 U15")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 U15" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U15" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:38 新版手册已读") and "v1.3 修订" in ln:
            idx = i
            break
    if idx is None:
        print("v1.3 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, RESULT, REPORT, SUMMARY, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
