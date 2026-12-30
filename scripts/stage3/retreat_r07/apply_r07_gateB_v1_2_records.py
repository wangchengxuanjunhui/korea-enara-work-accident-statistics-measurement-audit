# -*- coding: utf-8 -*-
"""Apply R-07 Gate B v1.2 re-review records: append notes to 论证链自检.md and
AI使用记录.md, append the progress entry to the lane progress file, and insert the
task-pool sub-bullet after the U14 line."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
REC = os.path.join(S3, "对抗自审_JAS_v1.2_20261231.md")
META = os.path.join(S3, "gateB_kr_v1_2_JAS_meta.json")
MS = os.path.join(S3, "Manuscript_en_v1_2_JAS.md")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


rec_sha, rec_bytes = sha(REC)
meta_sha, meta_bytes = sha(META)
ms_sha, ms_bytes = sha(MS)
rec_txt = open(REC, encoding="utf-8").read()
rec_chars = len(rec_txt)
rec_lines = rec_txt.count("\n") + (0 if rec_txt.endswith("\n") else 1)

AG_NOTE = (
    "\n- 2026-12-31（第③步 门 B v1.2 复评）：新版手册已读（2026-12-30）。完成 JAS v1.2 稿门 B 复评并逐条裁决。"
    "三家不同厂商全部有效回复（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、字节跳动 Seed-OSS-36B-Instruct 为新厂商），"
    "3/3 明确 No P0 remains，P0 合计 0，判定 Accept 1 家与 Minor revision 2 家。"
    "A 至 D 修订三项独立核验全部落地，P1 合并为两条：P1-1（L43 c_hat_t 舍入精度，0.0939 按两位小数复算值 3.69 计算，精确 3.6852 得 0.0891 与约 80.0 倍）接受并列 v1.3 必改，"
    "P1-2（补第二套系列演示）不采纳为 P1 并写明理由。P2 合并 16 项，接受 10 项列 v1.3、不采纳 5 项、1 项转门 C 检查项。"
    "写 对抗自审_JAS_v1.2_20261231.md（{} 字节、{} 字符、{} 行、SHA-256 {}），提示词与三家回复与 meta 存 阶段3目录 gateB_kr_v1_2_JAS_* 与 _src/round027_korea/stage3/retreat_r07/。"
    "未改 Manuscript_en_v1_2_JAS.md（SHA-256 {} 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。门 B v1.2 复评 P0 清零，下一步第③步 v1.3 小修落实 P1-1 与接受的 P2 措辞并复核数字对账、STROBE、补充表、门 A，闭合门 B 后做门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、Title Page 与 Cover Letter 与投稿包与投稿系统填报信息表。"
).format(rec_bytes, rec_chars, rec_lines, rec_sha[:8] + "…", ms_sha[:8] + "…")

AI_NOTE = (
    "\n- 2026-12-31 门 B v1.2 复评：由 DeepSeek Harness 组装三家不同厂商复评提示词并调用本机凭据运行时读取，"
    "DeepSeek deepseek-v4-pro（7,349 字符、161.1 秒）、智谱 GLM-5.3（10,202 字符、290.6 秒）、字节跳动 Seed-OSS-36B-Instruct 新厂商（6,596 字符、99.1 秒）"
    "全部 ok 与 finish_reason=stop，全部明确 No P0 remains。裁决由主控逐条对照稿件行号与 U1 至 U14 冻结输入完成，"
    "P1-1 c_hat 精度经 U1 源码核实，Seed 的 LFS 分母举例数字之误已单列记录，不把模型意见当作事实。"
    "审核期间主稿 SHA-256 {} 未变。门 B v1.2 复评 P0 清零，v1.3 小修与复核、门 C 与公开仓库与投稿包后续完成。作者手工通读待阶段 6 完成。\n"
).format(ms_sha[:8] + "…")

PROG_LINE = (
    "- 2026-12-31 04:34 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 门 B v1.2 复评（Journal of Applied Statistics 标准）："
    "对 Manuscript_en_v1_2_JAS.md（319 行、54,620 字节、54,297 字符、SHA-256 1daebc32…，审核前后未变）组织三家不同厂商复评，含 1 家 v1.1 轮未参与新厂商 ByteDance Seed-OSS-36B-Instruct，"
    "DeepSeek deepseek-v4-pro（7,349 字符、161.1 秒）、智谱 zai-org/GLM-5.3 经 SiliconFlow（10,202 字符、290.6 秒）、字节跳动 ByteDance-Seed/Seed-OSS-36B-Instruct 经 SiliconFlow（6,596 字符、99.1 秒），"
    "三家全部 ok=true、finish_reason=stop，3/3 明确 No P0 remains，P0 合计 0，判定 Accept 1 家与 Minor revision 2 家，达到至少 2 家不同厂商含 1 家新厂商 P0 清零标准。"
    "A 至 D 修订三家独立核验全部落地：admissible bound 定义与 0.0939 与 0.1178、133 printed recomputable cells 与两个 2002 空白 -5.20% 与 -22.45%、g = 0.6885% 与 1.0069325、参考人数顺序、迁移性改为 under the stated conditions、formalised measurement-audit framework 与 protocol、descriptive trend bounds 与 non-inferential、已接受 P2 逐项在位。"
    "P1 合并两条：P1-1（GLM P1-1 与 DeepSeek P2-1，L43 c_hat_t 舍入精度未写明，精确 3.6852% 得 B_t = 0.0891 与 80.0 倍，两位小数 3.69% 得 0.0939 与 75.9 倍，核对 U1 源码 rec = yoy_recomputed_from_levels 为 3.69）接受并列 v1.3 必改，只补定义句不改数字与结论，"
    "P1-2（补第二套系列演示）不采纳为 P1，理由为 v1.1 已按措辞校准删除已演示迁移强表述、2.4 节与表 1 已给适用条件与数据要求、新增第二套应用将超 20 页额度与审计范围。"
    "P2 合并 16 项：接受 10 项列 v1.3（R5 0.05 至 0.50 同一单元澄清、平台工人脚注来源统一、explains 改 accounts for、L157 改 2003 death cell、L81 rate change and death change、L163 unrounded、表 2 注补 2001 年水平 1.47、最大允许界单元注明、under-300 句改写、L27 pre-specified 与 extend 区分），"
    "不采纳 5 项并写明理由，1 项（公开仓库身份泄漏检查）转门 C 检查项。复核方 Seed 的 LFS 分母举例 29,174,000 与 78.79% 不自洽（实为 77.99%）已单列记录。"
    "写 阶段3-B-韩国工作事故统计测量审计/对抗自审_JAS_v1.2_20261231.md（{rec_bytes} 字节、{rec_chars} 字符、{rec_lines} 行、SHA-256 {rec_sha}），"
    "三家提示词与原始回复与文本与 meta（{meta_bytes} 字节、SHA-256 {meta_sha}）存 阶段3目录 gateB_kr_v1_2_JAS_*，脚本 build_gateB_kr_v1_2_JAS_prompt.py、run_gateB_kr_v1_2_JAS_all.py、collect_gateB_kr_v1_2_JAS_meta.py 存 _src/round027_korea/stage3/retreat_r07/。"
    "记录 writing_check 通过（破折号 0 分号 0 省略号 0 AI 腔无）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 52.3 low，防御性命中 2 非阻断，AI 腔 0）。"
    "同步更新 论证链自检.md 与 AI使用记录.md 门 B v1.2 复评记录。未改 v1.2 主稿与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。门 B v1.2 复评 P0 清零，下一步第③步 v1.3 小修落实 P1-1 与接受的 P2 措辞并复核数字对账、STROBE、补充表与门 A，闭合门 B 后做门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。"
).format(rec_bytes=rec_bytes, rec_chars=rec_chars, rec_lines=rec_lines,
         rec_sha=rec_sha[:16] + "…", meta_bytes=meta_bytes, meta_sha=meta_sha[:16] + "…")

POOL_LINE = (
    "  - 2026-12-31 04:34 新版手册已读（2026-12-30），已完成第③步门 B v1.2 复评 JAS v1.2 稿三家不同厂商独立对抗复评并逐条裁决："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步门 B v1.2 复评（Journal of Applied Statistics 标准）："
    "对象 Manuscript_en_v1_2_JAS.md（319 行、54,620 字节、SHA-256 1daebc32…，审核前后未变）。三家 DeepSeek deepseek-v4-pro、智谱 GLM-5.3、字节跳动 ByteDance-Seed/Seed-OSS-36B-Instruct 新厂商全部 ok=true 与 finish_reason=stop，"
    "3/3 明确 No P0 remains，P0 合计 0，判定 Accept 1 家与 Minor revision 2 家，达到至少 2 家不同厂商含 1 家新厂商 P0 清零标准。"
    "A 至 D 修订三项独立核验全部落地，已接受 P2 逐项在位。P1 合并两条：P1-1 c_hat_t 舍入精度（精确 3.6852% 得 B_t 0.0891 与 80.0 倍，两位小数 3.69% 得 0.0939 与 75.9 倍，U1 源码为 3.69）接受列 v1.3 必改，P1-2 补第二套系列演示不采纳为 P1 并写明理由。"
    "P2 合并 16 项，接受 10 项列 v1.3、不采纳 5 项、1 项转门 C 检查项。写 对抗自审_JAS_v1.2_20261231.md（{rec_bytes} 字节、{rec_chars} 字符、{rec_lines} 行、SHA-256 {rec_sha}），"
    "提示词与三家回复与文本与 meta 存 阶段3档 gateB_kr_v1_2_JAS_* 与 _src/round027_korea/stage3/retreat_r07/，writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS。"
    "未改 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE、补充表、门 A 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "门 B v1.2 复评 P0 清零，下一步 v1.3 小修落实 P1-1 与接受的 P2 并复核，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。"
).format(rec_bytes=rec_bytes, rec_chars=rec_chars, rec_lines=rec_lines, rec_sha=rec_sha[:8] + "…")

for path, note, tag in [(AG, AG_NOTE, "第③步 门 B v1.2 复评"), (AI, AI_NOTE, "2026-12-31 门 B v1.2 复评")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "门 B v1.2 复评" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("门 B v1.2 复评" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:28 新版手册已读") and "U14" in ln:
            idx = i
            break
    if idx is None:
        print("U14 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [REC, META, MS, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
