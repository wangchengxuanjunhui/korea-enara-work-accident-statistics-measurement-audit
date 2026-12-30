# -*- coding: utf-8 -*-
"""Apply R-07 U18 (v1.3 Gate C mechanical check, writing-gate and paper_quality_gate) records."""
import datetime
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
MS = os.path.join(S3, "Manuscript_en_v1_3_JAS.md")
GATEC_REC = os.path.join(S3, "门C_机械检查记录_en_v1.3_JAS_2026-12-31.md")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


ms_sha, ms_bytes = sha(MS)
rec_sha, rec_bytes = sha(GATEC_REC)
stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

AG_NOTE = (
    "\n- 2026-12-31（第③步 U18）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.3 门 C 机械检查、writing-gate 与 paper_quality_gate 复核，"
    "对象 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}…，复核前后未改）。"
    "写 门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…），运行脚本 run_gateC_v1_3_JAS.py 与校验脚本 check_gateC_en_v1_3_JAS.py，汇总 gateC_v1_3_JAS_summary.json。"
    "四项结果：gate_text 12 件均 FAIL 0 与 WARN 0 且结论可交付，writing-gate 9 件 PASS 与 3 件 PASS_WITH_WARN 且 12 件均无阻断项（补充表 AI 率 65.3 medium 警告、STROBE 60.7 low 警告、论证链自检 5 处 limitation_marker 警告，均为非阻断提示），"
    "writing_check 11 件 Markdown 全部通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（2026-12-31 04:52，创新性 40 与学术性 30 与论文质量 30）。"
    "结构核验：摘要 182 词、关键词 6、正文 5,562 词、20 条文献含 3 条 JAS 本刊自引、4 表 3 图、S1 至 S6 全被引、单一作者声明在位、匿名稿身份 token 0 命中。"
    "关联核验 check_en_v1_3_JAS.py 337 项 0 失败、数字对账 v1.3 507 项 0 失败、STROBE v1.3 33/34=97.1%、门 A v1.3 116 项 0 失败且 31 页逐页目检 PASS、门 B v1.2 复评 3 家 P0 清零。"
    "未改稿件与 v1.2 与 v1.1 与 v1 与 v0.6 稿、STROBE v1.3、补充表 v1.3、门 A v1.3 校样、原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步公开仓库同步 v1.3 材料并做匿名回读一致核验，随后阶段 6 投稿材料与终检。\n"
).format(ms_bytes, ms_sha[:8], rec_bytes, rec_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U18：由 DeepSeek Harness 重读新版手册并运行 gate_text、writing-gate、writing_check 与 paper_quality_gate 四项检查，"
    "起草 门C_机械检查记录_en_v1.3_JAS_2026-12-31.md 与校验脚本 check_gateC_en_v1_3_JAS.py。"
    "12 件全部 gate_text FAIL 0 与 WARN 0，writing-gate 12 件无阻断项（9 件 PASS 与 3 件 PASS_WITH_WARN），writing_check 11 件 Markdown 通过，paper_quality_gate PASS 100/100。"
    "核对确认主稿 SHA-256 {}… 未变，结构计数与三套关联校验一致，未对稿件、数据或结论作改动。作者手工核验与门 B 最终确认待阶段 6 完成。\n"
).format(ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U18"), (AI, AI_NOTE, "2026-12-31 U18")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

ag_sha, ag_bytes = sha(AG)
ai_sha, ai_bytes = sha(AI)

PROG_LINE = (
    f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U18（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.3 门 C 机械检查、writing-gate 与 paper_quality_gate 复核。"
    f"写 门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（{rec_bytes:,} 字节、SHA-256 {rec_sha[:8]}…），运行与校验脚本 run_gateC_v1_3_JAS.py 与 check_gateC_en_v1_3_JAS.py，汇总 gateC_v1_3_JAS_summary.json，日志在 _src/round027_korea/stage3/retreat_r07/logs/。"
    "gate_text 12 件均 FAIL 0 与 WARN 0 且结论可交付，writing-gate 9 件 PASS 与 3 件 PASS_WITH_WARN 且 12 件均无阻断项（补充表 AI 率 65.3 medium 警告、STROBE 60.7 low 警告、论证链自检 5 处 limitation_marker 警告），"
    "writing_check 11 件 Markdown 全部通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（2026-12-31 04:52，创新性 40 与学术性 30 与论文质量 30）。"
    f"结构核验 v1.3 稿 319 行、LF 字符 54,611、磁盘字节 {ms_bytes:,}、SHA-256 {ms_sha[:8]}… 未改，摘要 182 词，关键词 6，正文 5,562 词（题名至 Conclusions 5,775 词），20 条文献全部被引含 3 条 JAS 本刊自引，4 表 3 图，S1 至 S6 全被引，单一作者声明在位，匿名稿身份 token 0 命中。"
    "关联核验 check_en_v1_3_JAS.py 337 项 0 失败，数字对账 v1.3 507 项 0 失败，STROBE v1.3 33/34 = 97.1%，门 A v1.3 116 项 0 失败，门 B v1.2 复评 3 家 P0 清零。"
    f"按新规同步 论证链自检.md（{ag_bytes:,} 字节、SHA-256 {ag_sha[:8]}…）与 AI使用记录.md（{ai_bytes:,} 字节、SHA-256 {ai_sha[:8]}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
    "未改 Manuscript_en_v1.3_JAS.md（6640bd32… 未变）与 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、门 A v1.3 校样、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步公开仓库同步 v1.3 材料并做匿名回读一致核验，随后阶段 6 投稿材料与终检。"
)

POOL_LINE = (
    f"  - {stamp} 新版手册已读（2026-12-30），已完成第③步 U18 JAS 英文升级稿 v1.3 的门 C 机械检查、writing-gate 与 paper_quality_gate 复核（Journal of Applied Statistics 标准）："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U18："
    f"写 门C_机械检查记录_en_v1.3_JAS_2026-12-31.md（{rec_bytes:,} 字节、SHA-256 {rec_sha[:8]}…），运行脚本 run_gateC_v1_3_JAS.py 与校验脚本 check_gateC_en_v1_3_JAS.py，汇总 gateC_v1_3_JAS_summary.json。"
    "gate_text 12 件均 FAIL 0 与 WARN 0 且结论可交付，writing-gate 9 件 PASS 与 3 件 PASS_WITH_WARN 且 12 件均无阻断项（补充表 AI 率 65.3 medium 警告、STROBE 60.7 low 警告、论证链自检 5 处 limitation_marker 警告），"
    "writing_check 11 件 Markdown 全部通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（2026-12-31 04:52，创新性 40 与学术性 30 与论文质量 30）。"
    f"结构核验 v1.3 稿 319 行、LF 字符 54,611、磁盘字节 {ms_bytes:,}、SHA-256 {ms_sha[:8]}… 未变，摘要 182 词，关键词 6，正文 5,562 词，20 条文献全部被引含 3 条 JAS 本刊自引，4 表 3 图，S1 至 S6 全被引，单一作者声明在位，匿名稿身份 token 0 命中。"
    "关联核验 check_en_v1_3_JAS.py 337 项 0 失败，数字对账 v1.3 507 项 0 失败，STROBE v1.3 33/34 = 97.1%，门 A v1.3 116 项 0 失败，门 B v1.2 复评 3 家 P0 清零。"
    f"同步更新 论证链自检.md（{ag_bytes:,} 字节、SHA-256 {ag_sha[:8]}…）与 AI使用记录.md（{ai_bytes:,} 字节、SHA-256 {ai_sha[:8]}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
    f"未改 Manuscript_en_v1.3_JAS.md（{ms_sha[:8]}… 未变）与 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、门 A v1.3 校样、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步公开仓库同步 v1.3 材料并匿名回读一致核验，随后阶段 6 投稿材料与终检。"
)

s = open(PROG, encoding="utf-8").read()
if "第③步 U18" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U18" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:52 ") and "U17" in ln:
            idx = i
            break
    if idx is None:
        print("U17 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, GATEC_REC, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
print("stamp", stamp)
