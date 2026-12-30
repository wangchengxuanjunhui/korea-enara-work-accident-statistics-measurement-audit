# -*- coding: utf-8 -*-
"""Apply R-07 U16 (v1.3 STROBE + supplementary tables S1-S6 rebuild) records."""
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
STROBE = os.path.join(S3, "STROBE_checklist_en_v1_3_JAS.md")
SUPP = os.path.join(S3, "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md")
SUMMARY = os.path.join(S3, "upgrade_U16_strobe_supp_v1_3_JAS.md")
BUILD_RES = os.path.join(R07, "build_u16_strobe_supp_v1_3_result.json")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


ms_sha, ms_bytes = sha(MS)
st_sha, st_bytes = sha(STROBE)
su_sha, su_bytes = sha(SUPP)
sm_sha, sm_bytes = sha(SUMMARY)
br_sha, br_bytes = sha(BUILD_RES)

AG_NOTE = (
    "\n- 2026-12-31（第③步 U16）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.3 的 STROBE 清单与补充表 S1 至 S6 重建，"
    "对象 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}…，全程未改）。"
    "STROBE_checklist_en_v1_3_JAS.md（{} 字节、SHA-256 {}…）34 子项 33 Reported 与 1 N/A（6b），适用覆盖 33/33（100%）、33/34（97.1%），"
    "1b 条保持 182 words，全表改引 v1.3 与当前 SHA-256，行号锚点按 v1.3 新句逐项复核。"
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md（{} 字节、SHA-256 {}…）S1 至 S6 数值零改动，仅伴随稿指针改为 v1.3。"
    "build_u16_strobe_supp_v1_3_JAS.py 115 项断言 0 失败 PASS，新增 v1.3 专项断言覆盖 R5 容差 0.04 另 10 个单元超差、2025 annual report footnote、"
    "log decomposition from unrounded components、2003 death cell 四句新措辞在位与三处 v1.2 旧措辞清零。"
    "写 upgrade_U16_strobe_supp_v1_3_JAS.md（{} 字节、SHA-256 {}…），该说明 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 58.6 low，防御性 0，AI 腔 0），"
    "STROBE v1.3 与补充表 v1.3 两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS_WITH_WARN（AI 率 60.7 与 65.3，无阻断项）。"
    "未改 Manuscript_en_v1_3_JAS.md 与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。下一步门 A v1.3 校样与逐页目检并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(ms_bytes, ms_sha[:8], st_bytes, st_sha[:8], su_bytes, su_sha[:8], sm_bytes, sm_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U16：由 DeepSeek Harness 重读新版手册并起草 build_u16_strobe_supp_v1_3_JAS.py，由 U14 脚本逐处替换稿名、字节数、哈希与 v1.3 专项断言，"
    "重建 STROBE v1.3 与补充表 S1 至 S6 v1.3。STROBE 全表改引 v1.3 与当前 SHA-256，行号锚点按 v1.3 修订行复核，补充表数值零改动仅改伴随稿指针。"
    "115 项断言 0 失败，两份产物 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS_WITH_WARN 无阻断项，主稿 SHA-256 {}… 未变。"
    "作者手工核验与门 B 最终确认待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:49 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U16（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.3 的 STROBE 清单与补充表 S1 至 S6 重建。"
    "写 STROBE_checklist_en_v1_3_JAS.md（{} 字节、SHA-256 {}…）与 Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md（{} 字节、SHA-256 {}…），"
    "构建脚本 build_u16_strobe_supp_v1_3_JAS.py 与 build_u16_strobe_supp_v1_3_result.json（{} 字节、SHA-256 {}…），115 项断言 0 失败 PASS。"
    "STROBE 34 子项报告 33 与 1 N/A（6b），适用覆盖 33/33（100%）、33/34（97.1%），1b 条保持 182 words，全表改引 v1.3 与当前 SHA-256，补充表 S1 至 S6 数值零改动仅伴随稿指针改 v1.3。"
    "新增 v1.3 专项断言覆盖 R5 容差 0.04 另 10 个单元超差、2025 annual report footnote、log decomposition from unrounded components、2003 death cell 四句新措辞在位与三处 v1.2 旧措辞清零。"
    "写 upgrade_U16_strobe_supp_v1_3_JAS.md（{} 字节、SHA-256 {}…），三件 writing_check 通过、gate_text FAIL 0 与 WARN 0，writing-gate 说明 PASS（AI 率 58.6 low）与 STROBE 与补充表 PASS_WITH_WARN（AI 率 60.7 与 65.3，无阻断项）。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 A v1.3 校样与逐页目检并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(st_bytes, st_sha[:8], su_bytes, su_sha[:8], br_bytes, br_sha[:8], sm_bytes, sm_sha[:8], ms_bytes, ms_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:49 新版手册已读（2026-12-30），已完成第③步 U16 JAS 英文升级稿 v1.3 的 STROBE 清单与补充表 S1 至 S6 重建："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U16（Journal of Applied Statistics 标准）："
    "写 STROBE_checklist_en_v1_3_JAS.md（{} 字节、SHA-256 {}…）与 Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md（{} 字节、SHA-256 {}…），"
    "build_u16_strobe_supp_v1_3_JAS.py 115 项断言 0 失败 PASS，STROBE 33 Reported 与 1 N/A（6b）适用覆盖 33/33（100%）、33/34（97.1%），1b 条保持 182 words，全表改引 v1.3 与当前 SHA-256，补充表数值零改动仅改伴随稿指针。"
    "新增 v1.3 专项断言覆盖 R5 容差 0.04 另 10 个单元超差、2025 annual report footnote、log decomposition from unrounded components、2003 death cell 四句新措辞在位与三处 v1.2 旧措辞清零。"
    "写 upgrade_U16_strobe_supp_v1_3_JAS.md（{} 字节、SHA-256 {}…），三件 writing_check 通过、gate_text FAIL 0 与 WARN 0，writing-gate 说明 PASS（AI 率 58.6 low）与 STROBE 与补充表 PASS_WITH_WARN（AI 率 60.7 与 65.3，无阻断项）。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 A v1.3 校样与逐页目检并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(st_bytes, st_sha[:8], su_bytes, su_sha[:8], sm_bytes, sm_sha[:8], ms_bytes, ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U16"), (AI, AI_NOTE, "2026-12-31 U16")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 U16" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U16" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:46 ") and "U15" in ln:
            idx = i
            break
    if idx is None:
        print("U15 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, STROBE, SUPP, SUMMARY, BUILD_RES, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
