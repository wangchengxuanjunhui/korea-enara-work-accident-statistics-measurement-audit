# -*- coding: utf-8 -*-
"""Apply R-07 Gate B v1.1 round records: append progress entries to the lane progress
file and task pool, append Gate B v1.1 notes to 论证链自检.md and AI使用记录.md."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
REC = os.path.join(S3, "对抗自审_JAS_v1.1_20261231.md")
MS = os.path.join(S3, "Manuscript_en_v1_1_JAS.md")

def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)

rec_sha, rec_bytes = sha(REC)
ms_sha, ms_bytes = sha(MS)

AG_NOTE = (
    "\n- 2026-12-31（第③步 门 B v1.1）：新版手册已读（2026-12-30）。完成 JAS v1.1 首次门 B 独立对抗审核并逐条裁决。"
    "五家不同厂商全部有效回复（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、Moonshot Kimi-K2.6、阿里 Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0），"
    "5/5 明确 No P0 remains，P0 合计 0；判定分布 Accept 1 家、Minor revision 3 家、Major revision 1 家。"
    "P1 合并为四条（admissible bound 定义与舍入口径、迁移性措辞、方法学定位、趋势区间标签），均接受或部分接受，可在 v1.2 以文字与标签调整落地，不改数字、口径、假设与结论强度。"
    "P2 接受 6 项、部分接受 10 项、不接受 5 项、并入 1 项，理由逐条记录；复核方计算误差 3 处另记（Ling 2003 年复算 3.88% 对 3.69%、0.65 加 5.40 对 6.04、ILOSTAT 容差误读）。"
    "写 对抗自审_JAS_v1.1_20261231.md（{} 字节、{} 字符、{} 行、SHA-256 {}），原始提示词与五家回复与 meta 存 阶段3档与 _src/round027_korea/stage3/retreat_r07/。"
    "未改 Manuscript_en_v1_1_JAS.md（SHA-256 {} 未变）与 v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.1 与补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步第③步 v1.2 修订落地 A 至 D 与已接受 P2 并重建数字对账与 STROBE 与门 A v1.2，再以至少 2 家不同厂商含 1 家未参加 v1.1 轮的新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(rec_bytes, 8113, 88, rec_sha[:8] + "…", ms_sha[:8] + "…")

AI_NOTE = (
    "\n- 2026-12-31 门 B v1.1：由 DeepSeek Harness 组装五家不同厂商独立对抗提示词并调用本机凭据运行时读取，"
    "DeepSeek deepseek-v4-pro（9,609 字符、164.9 秒）、智谱 GLM-5.3（9,880 字符、298.9 秒）、Moonshot Kimi-K2.6（11,457 字符、136.3 秒）、"
    "阿里 Qwen3.6-35B-A3B（5,730 字符、68.7 秒）、inclusionAI Ling-flash-2.0（7,264 字符、45.9 秒）全部 ok 与 finish_reason=stop，"
    "全部返回四问与问题清单，5/5 明确 No P0 remains。裁决由主控逐条对照稿件行号与 U1 至 U12 冻结输入完成，复核方计算误差已在记录中单列，不把模型意见当作事实。"
    "审核期间主稿 SHA-256 {} 未变。门 B v1.1 为 JAS v1.1 的首次独立对抗轮，门 B 尚未最终闭合，v1.2 修订与复评后续完成。作者手工通读待阶段 6 完成。\n"
).format(ms_sha[:8] + "…")

PROG_LINE = (
    "- 2026-12-31 04:08 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 门 B v1.1（Journal of Applied Statistics 标准）："
    "完成 JAS v1.1 稿首次门 B 五家不同厂商独立对抗审核并逐条裁决，对象 Manuscript_en_v1_1_JAS.md（319 行、54,407 字节、SHA-256 aea4b9f6…，审核前后未变），"
    "五家为 DeepSeek deepseek-v4-pro（9,609 字符、164.9 秒）、智谱 zai-org/GLM-5.3 经 SiliconFlow（9,880 字符、298.9 秒）、"
    "Moonshot Pro/moonshotai/Kimi-K2.6 经 SiliconFlow 关思维链（11,457 字符、136.3 秒）、阿里 Qwen/Qwen3.6-35B-A3B 经 SiliconFlow（5,730 字符、68.7 秒）、"
    "inclusionAI Ling-flash-2.0 经 SiliconFlow（7,264 字符、45.9 秒），五家全部 ok=true、finish_reason=stop，全部明确写 No P0 remains，P0 合计 0，P0 清零。"
    "四问汇总：五家一致认可贡献为可迁移六算子测量审计框架并以韩国 1514 系列为真实应用，明显强于口头差异清单与朴素读数，结论无因果化与普遍化与夸大新颖性，"
    "范围契合 DeepSeek 与 GLM 与 Kimi 与 Ling 认可、Qwen 判为边缘并需收敛方法学措辞，格式与字数与自引与匿名与 AI 披露五家全部核对通过。"
    "P1 合并为四条并全部接受或部分接受：A admissible bound 定义与舍入口径（0.0939 与 0.1178 与 75.88 与 g 等于 0.6885% 与 printed 133 与 L123 2024 与 2025 参考人数顺序），"
    "B 迁移性措辞改为在适用条件下可适用不声称已演示迁移，C 方法学定位统一为 formalised measurement-audit framework 不夸称统计估计方法，D 趋势区间改为 descriptive trend bounds 并标 non-inferential，"
    "以上均可在 v1.2 以文字与标签调整落地，不改数字、口径、假设与结论强度。"
    "P2 接受 6 项、部分接受 10 项、不接受 5 项、并入 1 项（DeepSeek P2-5 已有限定，GLM P2-4 与 P2-10 为未取整值差异，Qwen P2-1 因 1514 表含一位小数前年比 h/2 确实使用，Ling P2-3 会引入无证据暗示），"
    "理由逐条写明。复核方计算误差另记 3 处：Ling 把 2,701 除 2,605 算为 +3.88%（正确 3.69%）、把 0.65 加 5.40 得 6.05 误读对数分解（应为 6.04 个百分点）、"
    "把 ILOSTAT 0.001 与 0.002 差误判超容差（判据 0.05 每十万，实际 0.04 与 0.03 在容差内）。"
    "写 阶段3-B-韩国工作事故统计测量审计/对抗自审_JAS_v1.1_20261231.md（{} 字节、{} 字符、88 行、SHA-256 {}），"
    "五家提示词与原始回复与文本与汇总 meta 存 阶段3目录 gateB_kr_v1_1_JAS_*，脚本 build_gateB_kr_v1_1_JAS_prompt.py、run_gateB_kr_v1_1_JAS_all.py、collect_gateB_kr_v1_1_JAS_meta.py 存 _src/round027_korea/stage3/retreat_r07/。"
    "同步更新 论证链自检.md 与 AI使用记录.md 门 B v1.1 记录。未改 v1.1 主稿与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。门 B 尚未最终闭合，下一步第③步 v1.2 修订落地 A 至 D 与已接受 P2，重建数字对账与 STROBE 与补充表与门 A v1.2，"
    "再以至少 2 家不同厂商含 1 家未参加 v1.1 轮的新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(rec_bytes, 8113, rec_sha[:8] + "…")

POOL_LINE = (
    "  - 2026-12-31 04:08 新版手册已读（2026-12-30），已完成第③步门 B v1.1 JAS v1.1 稿五家不同厂商独立对抗审核并逐条裁决：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步门 B v1.1（Journal of Applied Statistics 标准）："
    "对象 Manuscript_en_v1_1_JAS.md（319 行、54,407 字节、SHA-256 aea4b9f6…，审核前后未变）。五家 DeepSeek deepseek-v4-pro、智谱 GLM-5.3、Moonshot Kimi-K2.6、阿里 Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0 全部 ok=true 与 finish_reason=stop，"
    "全部明确 No P0 remains，P0 合计 0，P0 清零；判定 Accept 1、Minor revision 3、Major revision 1。四问五家一致认可可迁移六算子测量审计框架与明显强于最笨基准与结论无超证据，范围契合四家认可一家判边缘。"
    "P1 合并四条 A 至 D 均接受或部分接受可在 v1.2 文字与标签调整落地，P2 接受 6 部分接受 10 不接受 5 并入 1 并写理由，复核方计算误差 3 处另记。"
    "写 对抗自审_JAS_v1.1_20261231.md（{} 字节、{} 字符、88 行、SHA-256 {}），提示词与原始回复与文本与 meta 存 阶段3档 gateB_kr_v1_1_JAS_* 与 _src/round027_korea/stage3/retreat_r07/。"
    "未改 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "门 B 尚未最终闭合，下一步 v1.2 修订与至少 2 家不同厂商含 1 家新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(rec_bytes, 8113, rec_sha[:8] + "…")

# 1) append notes to AG and AI (ensure newline separation)
for path, note in [(AG, AG_NOTE), (AI, AI_NOTE)]:
    s = open(path, encoding="utf-8").read()
    if "门 B v1.1" in s and REC not in s:
        pass
    if "2026-12-31（第③步 门 B v1.1）" in s or "2026-12-31 门 B v1.1" in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

# 2) append progress line
s = open(PROG, encoding="utf-8").read()
if "R-07 第③步 门 B v1.1" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

# 3) insert pool sub-bullet after the U12 line
lines = open(POOL, encoding="utf-8").read().split("\n")
idx = None
for i, ln in enumerate(lines):
    if ln.startswith("- 2026-12-31 04:00 新版手册已读（2026-12-30），已完成第③步 U12"):
        idx = i
        break
if idx is None:
    print("U12 pool line not found")
elif any("第③步门 B v1.1" in x for x in lines):
    print("pool already has entry")
else:
    lines.insert(idx + 1, POOL_LINE)
    open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("inserted pool line at", idx + 2)

for p in [REC, AG, AI, PROG, POOL, MS]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
