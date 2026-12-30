# -*- coding: utf-8 -*-
"""Apply R-07 v1.2 revision round records: append notes to 论证链自检.md and
AI使用记录.md, append a progress line to 退稿处理车道进度.md and insert the
v1.2 sub-bullet under R-07 in 退稿处理任务池.md. Idempotent."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
REC = os.path.join(S3, "修订记录_en_v1.2_JAS_2026-12-31.md")
MS = os.path.join(S3, "Manuscript_en_v1_2_JAS.md")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


rec_sha, rec_bytes = sha(REC)
ms_sha, ms_bytes = sha(MS)

AG_NOTE = (
    "\n- 2026-12-31（第③步 v1.2 修订）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.2 修订，"
    "落实门 B v1.1 采信的 P1 A 至 D 与接受的 P2 项，只改文字、标签与算术表述澄清，不改数字、口径、假设与结论强度。"
    "对象 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、{} 字符、SHA-256 {}），由冻结 v1.1 稿（SHA-256 aea4b9f6… 未变）经 build_en_v1_2_JAS.py 61 项断言 0 失败生成，"
    "check_en_v1_2_JAS.py 304 项断言 0 失败。P1 A 在 2.4 节写出 admissible rounding bound 定义与 0.0939 与 0.1178 两处数值，3.1 节区分 133 printed recomputable cells 与两个 2002 空白复算值并删去易混的 maximum 0.05，"
    "3.4 节补 g = 156,660/22,754,436 = 0.6885%，3.6 节参考人数改为 2024 年 21,420,560 与 2025 年 22,754,436，4.4 节第四规则与 Table 1 R 行同步 0.0939。"
    "P1 B 删除已演示迁移的强表述，4.4 节改为在所述适用条件下可适用于其他行政序列，Conclusions 末句同步。"
    "P1 C 统一为 formalised measurement-audit framework 与 six-operator measurement-audit protocol，novel 0 命中。"
    "P1 D 在 2.6 节与 Table 4 标题与注写明 descriptive trend bounds 与 non-inferential。"
    "P2 另落实参考人数顺序、approximately the printed 10.9%、not Cohen's kappa、AI 声明服务与用途、摘要 156,660 不重复、Table 3 注平台工人不等同缺口、"
    "Table 4 注 from unrounded endpoints、1 节 often report discrepancies without a common operator set、break pending official explanation、LFS 覆盖句就近 ILOSTAT 引文与 4.5 节 2003 未解决断点句。"
    "P2-4 恒等式独立行部分接受未改以保 319 行与 20 页额度。摘要 185 词至 182 词，正文 5,520 词至 5,522 词，题名至 Conclusions 5,736 词至 5,735 词，行数 319 不变。"
    "U5 五块锁定段逐字保留，U4 预写摘要结论句逐字保留，U4 Conclusions 与 Implications 只在 P1 B 要求的两个迁移性从句替换。"
    "写 修订记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}），主稿与记录均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS（AI 率 25.6 low）与记录 PASS。"
    "未改 v1.1 稿与 v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.1 与补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重跑数字对账 v1.2，重建 STROBE v1.2 与补充表 v1.2 与门 A v1.2 逐页校样，随后以至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(ms_bytes, ms_bytes if False else 54297, ms_sha[:8] + "…", rec_bytes, rec_sha[:8] + "…")

AI_NOTE = (
    "\n- 2026-12-31 v1.2 修订：由 DeepSeek Harness 重读新版手册并起草 build_en_v1_2_JAS.py 与 check_en_v1_2_JAS.py，"
    "按门 B v1.1 五家不同厂商的逐条裁决落实 P1 A 至 D 与接受的 P2 项，全部为文字、标签与算术表述澄清，不改数字、口径、假设与结论强度。"
    "u4 Conclusions 与 Implications 只在 P1 B 要求的两个迁移性从句替换，U5 五块锁定段与 U4 摘要结论句逐字保留。"
    "构建 61 项与检查 304 项断言 0 失败，摘 182 词、正文 5,522 词、题名至 Conclusions 5,735 词、319 行不变，主稿 SHA-256 {}。"
    "作者手工通读与门 B v1.2 独立复评待阶段 6 完成。\n"
).format(ms_sha[:8] + "…")

PROG_LINE = (
    "- 2026-12-31 04:16 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 v1.2 修订（Journal of Applied Statistics 标准）："
    "写 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、54,297 字符、SHA-256 {}），由冻结 v1.1 稿（319 行、54,407 字节、SHA-256 aea4b9f6… 未变）经 build_en_v1_2_JAS.py 61 项断言 0 失败生成，"
    "check_en_v1_2_JAS.py 304 项断言 0 失败。落实门 B v1.1 采信的 P1 A 至 D 与接受的 P2 项："
    "P1 A 在 2.4 节写出 admissible rounding bound 定义与 2003 死亡单元 0.0939 与 52 个一致计数单元上限 0.1178，3.1 节区分 133 printed recomputable cells 与两个 2002 空白复算值、删去 maximum 0.05 并写 R5 容差网格 0.05 至 0.50，"
    "3.4 节补 g = 156,660/22,754,436 = 0.6885% 与 1/(1-g) = 1.0069325，3.6 节参考人数改为 2024 年 21,420,560 与 2025 年 22,754,436，4.4 节第四规则与 Table 1 R 行同步 0.0939。"
    "P1 B 删除已演示迁移强表述，4.4 节改为在所述适用条件下可适用于其他行政序列，5. Conclusions 末句同步，全文 transferable 与 transfer 0 命中。"
    "P1 C 统一为 formalised measurement-audit framework 与 six-operator measurement-audit protocol，novel 0 命中。"
    "P1 D 在 2.6 节与 Table 4 标题与注写明 descriptive trend bounds 与 non-inferential，全部区间数值未改。"
    "P2 另落实 11.06% 改 approximately the printed 10.9%、Table 1 B 行 not Cohen's kappa、AI 声明补 model API and local scripting environment、摘要 156,660 只出现一次（182 词）、"
    "Table 3 注平台工人不等同缺口、Table 4 注 1.39 至 1.60 from unrounded endpoints、1 节 often report discrepancies without a common operator set、4.3 节 break pending official explanation、3.6 节 LFS 覆盖句补 (ILOSTAT, 2026) 与 unrounded values、4.5 节补 The 2003 death change remains unresolved.。"
    "P2-4 恒等式独立行部分接受未改以保 319 行与 20 页额度。摘要 185 词至 182 词，正文 5,520 词至 5,522 词，题名至 Conclusions 5,736 词至 5,735 词，行数 319 不变。"
    "U5 五块锁定段逐字保留，U4 预写摘要结论句逐字保留，U4 Conclusions 与 Implications 只在 P1 B 要求的两个迁移性从句替换。"
    "写 修订记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}），主稿与记录均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS 与记录 PASS。"
    "未改 v1.1 稿与 v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.1 与补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重跑数字对账 v1.2，重建 STROBE v1.2 与补充表 v1.2 与门 A v1.2 逐页校样，随后以至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零，再做门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(ms_bytes, ms_sha[:8] + "…", rec_bytes, rec_sha[:8] + "…")

POOL_LINE = (
    "  - 2026-12-31 04:16 新版手册已读（2026-12-30），已完成第③步 v1.2 修订：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 v1.2（Journal of Applied Statistics 标准）："
    "写 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、54,297 字符、SHA-256 {}），由冻结 v1.1 稿（SHA-256 aea4b9f6… 未变）经 build_en_v1_2_JAS.py 61 项断言 0 失败生成，check_en_v1_2_JAS.py 304 项断言 0 失败。"
    "落实门 B v1.1 采信的 P1 A 至 D 与接受的 P2 项（admissible rounding bound 定义与 0.0939 与 0.1178、printed 133 与 2002 空白、R5 容差网格、g = 0.6885%、参考人数顺序、"
    "迁移性措辞改在适用条件下可适用、method 与 novel 措辞控制、descriptive trend bounds 与 non-inferential、approximately 11.06%、not Cohen's kappa、AI 声明服务与用途、摘要 156,660 只出现一次、Table 3 与 Table 4 注、4.5 节 2003 断点句），"
    "P2-4 恒等式独立行部分接受未改以保 319 行与 20 页额度。摘要 185 词至 182 词，正文 5,520 词至 5,522 词，题名至 Conclusions 5,736 词至 5,735 词，行数 319 不变，U5 五块锁定段与 U4 摘要结论句逐字保留，U4 Conclusions 与 Implications 只在 P1 B 两个从句替换。"
    "写 修订记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}），主稿与记录 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 主稿 PASS 与记录 PASS。"
    "未改 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE 与补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步重跑数字对账 v1.2，重建 STROBE v1.2 与补充表 v1.2 与门 A v1.2 逐页校样，再以至少 2 家不同厂商含 1 家新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(ms_bytes, ms_sha[:8] + "…", rec_bytes, rec_sha[:8] + "…")

for path, note, tag in [(AG, AG_NOTE, "修订记录_en_v1.2_JAS_2026-12-31.md"), (AI, AI_NOTE, "2026-12-31 v1.2 修订")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "R-07 第③步 v1.2 修订" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 v1.2 修订" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:08 ") and "门 B v1.1" in ln:
            idx = i
            break
    if idx is None:
        for i, ln in enumerate(lines):
            if ln.startswith("  - 2026-12-31 04:08 "):
                idx = i
                break
    if idx is None:
        print("gateB v1.1 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [REC, AG, AI, PROG, POOL, MS]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
