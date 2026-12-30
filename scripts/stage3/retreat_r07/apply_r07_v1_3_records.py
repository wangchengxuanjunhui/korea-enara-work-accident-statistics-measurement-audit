# -*- coding: utf-8 -*-
"""Apply R-07 v1.3 revision round records: append notes to 论证链自检.md and
AI使用记录.md, append a progress line to 退稿处理车道进度.md and insert the
v1.3 sub-bullet under R-07 in 退稿处理任务池.md. Idempotent."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
REC = os.path.join(S3, "修订记录_en_v1.3_JAS_2026-12-31.md")
MS = os.path.join(S3, "Manuscript_en_v1_3_JAS.md")
BUILD = os.path.join(R07, "build_en_v1_3_JAS_meta.json")
CHECK = os.path.join(R07, "check_en_v1_3_JAS_result.json")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


rec_sha, rec_bytes = sha(REC)
ms_sha, ms_bytes = sha(MS)
build_sha, build_bytes = sha(BUILD)
check_sha, check_bytes = sha(CHECK)
ms_chars = len(open(MS, encoding="utf-8").read())

AG_NOTE = (
    "\n- 2026-12-31（第③步 v1.3 修订）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.3 小修，"
    "落实门 B v1.2 采信的 P1-1 与接受的 P2 措辞，只改文字与口径定义，不改数字、区间、口径、假设与结论强度。"
    "对象 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、{} 字符、SHA-256 {}…），由冻结 v1.2 稿（SHA-256 1daebc32… 未变）经 build_en_v1_3_JAS.py 29 项断言 0 失败生成，"
    "check_en_v1_3_JAS.py 337 项断言 0 失败。"
    "P1-1 在 L43 补 c_hat_t the change recomputed from levels and rounded to two decimals，写明 0.0939 与 75.9 倍按两位小数复算值 3.69 计算，数值未改。"
    "P2 另落实 L81 R5 容差网格（0.05 至 0.50 只标 2003 死亡前年比，0.04 另有 10 个单元超差）、L81 与表 2 注改称 death change 与 accident fatality rate change、"
    "L81 最大允许界单元写明为 2024 年事故死亡率前年比（0.39 至 0.39）、L85 改为 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%、"
    "L109 与 L153 统一 2025 annual report footnote、L293 删去季度报告脚注混写并统一归属、L157 指定 the 2003 death cell、L163 explains 改 accounts for 并补 unrounded values、"
    "表 2 注补 2001 年事故死亡率 1.47 per 10,000 水平值来源、L27 区分 R1 至 R4 与 R5 至 R9 的审计计划锁定与沿用早期版本、L125 可选措辞 from unrounded components。"
    "摘要 182 词不变，正文 5,522 词至 5,562 词，题名至 Conclusions 5,735 词至 5,775 词，行数 319 不变，U5 五块锁定段与 U4 预写摘要结论句逐字保留。"
    "写 修订记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…），主稿与记录均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS（AI 率 25.6 low，防御性命中 1 非阻断，AI 腔 0）与记录 PASS（AI 率 53.4 low）。"
    "未改 v1.2 稿与 v1.1 稿与 v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.2 与补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步按 v1.3 重跑数字对账，重建 STROBE v1.3 与补充表 v1.3 与门 A v1.3 逐页校样并确认 20 页门槛，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。"
).format(ms_bytes, ms_chars, ms_sha[:8], rec_bytes, rec_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 v1.3 修订：由 DeepSeek Harness 重读新版手册并起草 build_en_v1_3_JAS.py 与 check_en_v1_3_JAS.py，"
    "按门 B v1.2 三家不同厂商的逐条裁决落实 P1-1 与接受的 P2 措辞，全部为文字与口径定义澄清，不改数字、区间、口径、假设与结论强度。"
    "P1-1 的 c_hat_t 两位小数口径经 U1 源码核实，2001 年 1.47 水平值与 2024 年最大允许界单元经冻结面板复算核实，R5 容差网格经 U3 冻结结果核实。"
    "构建 29 项与检查 337 项断言 0 失败，摘 182 词、正文 5,562 词、题名至 Conclusions 5,775 词、319 行不变，主稿 SHA-256 {}…。"
    "作者手工通读与门 B 最终确认待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:38 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 v1.3 修订（Journal of Applied Statistics 标准）："
    "写 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、{} 字符、SHA-256 {}…），由冻结 v1.2 稿（319 行、54,620 字节、SHA-256 1daebc32… 未变）经 build_en_v1_3_JAS.py 29 项断言 0 失败生成，"
    "check_en_v1_3_JAS.py 337 项断言 0 失败。落实门 B v1.2 采信的 P1-1 与接受的 P2 措辞："
    "P1-1 在 L43 补 c_hat_t the change recomputed from levels and rounded to two decimals，0.0939 与 75.9 倍按两位小数 3.69 计算，数值未改。"
    "P2 落实 L81 R5 容差网格（0.05 至 0.50 只标 2003 死亡前年比，0.04 另有 10 个单元超差）、L81 与表 2 注改称 death change 与 accident fatality rate change、"
    "L81 最大允许界单元写明为 2024 年事故死亡率前年比（0.39 至 0.39）、L85 改为 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%、"
    "L109 与 L153 统一 2025 annual report footnote、L293 删去季度报告脚注混写并统一归属、L157 指定 the 2003 death cell、L163 explains 改 accounts for 并补 unrounded values、"
    "表 2 注补 2001 年事故死亡率 1.47 per 10,000 来源、L27 区分 R1 至 R4 与 R5 至 R9 审计计划口径、L125 可选措辞 from unrounded components。"
    "摘要 182 词不变，正文 5,522 词至 5,562 词，题名至 Conclusions 5,735 词至 5,775 词，行数 319 不变，U5 五块锁定段与 U4 预写摘要结论句逐字保留。"
    "写 修订记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…），主稿与记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS（AI 率 25.6 low）与记录 PASS（AI 率 53.4 low）。"
    "未改 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.2 与补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步按 v1.3 重跑数字对账，重建 STROBE v1.3 与补充表 v1.3 与门 A v1.3 逐页校样并确认 20 页门槛，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读与投稿包。"
).format(ms_bytes, ms_chars, ms_sha[:8], rec_bytes, rec_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:38 新版手册已读（2026-12-30），已完成第③步 v1.3 修订：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 v1.3（Journal of Applied Statistics 标准）："
    "写 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、{} 字符、SHA-256 {}…），由冻结 v1.2 稿（319 行、54,620 字节、SHA-256 1daebc32… 未变）经 build_en_v1_3_JAS.py 29 项断言 0 失败生成，"
    "check_en_v1_3_JAS.py 337 项断言 0 失败。落实门 B v1.2 采信的 P1-1 与接受的 P2 措辞（c_hat_t 两位小数定义句、R5 容差网格、death change 与 rate change 标签、"
    "最大允许界 2024 年事故死亡率前年比单元、under-300 水平值改写、2025 annual report footnote 归属统一、2003 death cell 指代、accounts for 与 unrounded values、"
    "表 2 注 2001 年 1.47 水平值、R1-R4 与 R5-R9 审计计划口径、from unrounded components），摘要 182 词不变，正文 5,522 词至 5,562 词，题名至 Conclusions 5,735 词至 5,775 词，行数 319 不变，"
    "U5 五块锁定段与 U4 摘要结论句逐字保留。写 修订记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…），主稿与记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS 与记录 PASS。"
    "未改 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE 与补充表、门 A 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重跑数字对账 v1.3，重建 STROBE v1.3 与补充表 v1.3 与门 A v1.3 逐页校样并确认 20 页门槛，再门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。"
).format(ms_bytes, ms_chars, ms_sha[:8], rec_bytes, rec_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 v1.3 修订"), (AI, AI_NOTE, "2026-12-31 v1.3 修订")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 v1.3 修订" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 v1.3 修订" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("- 2026-12-31 04:34 ") and "门 B v1.2 复评" in ln:
            idx = i
            break
    if idx is None:
        print("gateB v1.2 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, REC, BUILD, CHECK, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
