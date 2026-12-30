# -*- coding: utf-8 -*-
"""Apply R-07 U14 (v1.2 STROBE + supplementary + Gate A) records."""
import hashlib
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(ROOT, "阶段3-B-韩国工作事故统计测量审计")
R07 = os.path.join(ROOT, "_src", "round027_korea", "stage3", "retreat_r07")
AG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")
PROG = os.path.join(ROOT, "退稿处理车道进度.md")
POOL = os.path.join(ROOT, "退稿处理任务池.md")
MS = os.path.join(S3, "Manuscript_en_v1_2_JAS.md")
STROBE = os.path.join(S3, "STROBE_checklist_en_v1_2_JAS.md")
SUPP = os.path.join(S3, "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md")
DOCX = os.path.join(S3, "GateA_proof_Manuscript_en_v1_2_JAS.docx")
PDF = os.path.join(S3, "GateA_proof_Manuscript_en_v1_2_JAS.pdf")
RECORD = os.path.join(S3, "门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md")
SUMMARY = os.path.join(S3, "upgrade_U14_strobe_supp_gateA_v1_2_JAS.md")
BUILD_RES = os.path.join(R07, "build_u14_strobe_supp_v1_2_result.json")
VERIFY_RES = os.path.join(R07, "verify_gate_a_proof_korea_v1_2_JAS_result.json")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


ms_sha, ms_bytes = sha(MS)
st_sha, st_bytes = sha(STROBE)
su_sha, su_bytes = sha(SUPP)
dx_sha, dx_bytes = sha(DOCX)
pf_sha, pf_bytes = sha(PDF)
rc_sha, rc_bytes = sha(RECORD)
sm_sha, sm_bytes = sha(SUMMARY)
br_sha, br_bytes = sha(BUILD_RES)
vr_sha, vr_bytes = sha(VERIFY_RES)

AG_NOTE = (
    "\n- 2026-12-31（第③步 U14）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.2 的 STROBE 清单与补充表 S1 至 S6 重建，"
    "并完成门 A v1.2 校样、独立核验与逐页目检，对象 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}…，全程未改）。"
    "STROBE_checklist_en_v1_2_JAS.md（{} 字节、SHA-256 {}…）34 子项同 v1.1 结构 33 Reported 与 1 N/A（6b），适用覆盖 33/33（100%）、33/34（97.1%），"
    "1b 条旧遗留 199 words 改正为 v1.2 的 182 words，全表改引 v1.2 与当前 SHA-256。"
    "Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md（{} 字节、SHA-256 {}…）数值零改动，仅伴随稿指针改为 v1.2。"
    "build_u14_strobe_supp_v1_2_JAS.py 112 项断言 0 失败 PASS。GateA_proof_Manuscript_en_v1_2_JAS.docx 与 .pdf（{} 与 {} 字节、SHA-256 {}… 与 {}…）"
    "31 页，行号连续 2 至 614 共 613 个，4 表 216 非空单元格逐格一致，3 图在 p29 至 p31 与图注同页，题名至 5. Conclusions 为 p1 至 p20 达标 20 页门槛，"
    "verify_gate_a_proof_korea_v1_2_JAS.py 95 项断言 0 失败 PASS，16 张两页版图全部 read_image 逐页看完，结论 PASS。"
    "写 门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U14_strobe_supp_gateA_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 55.2 与 59.8 low），"
    "主稿与 STROBE 与补充表三门禁通过，check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md 与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。下一步门 B v1.2 至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(ms_bytes, ms_sha[:8], st_bytes, st_sha[:8], su_bytes, su_sha[:8], dx_bytes, pf_bytes,
         dx_sha[:8], pf_sha[:8], rc_bytes, rc_sha[:8], sm_bytes, sm_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U14：由 DeepSeek Harness 重读新版手册并起草 build_u14_strobe_supp_v1_2_JAS.py 与 verify_gate_a_proof_korea_v1_2_JAS.py，"
    "由 v1.1 脚本逐处替换稿名、字节数与哈希并新增 v1.2 专项断言，重建 STROBE v1.2、补充表 S1 至 S6 v1.2 与门 A v1.2 校样。"
    "STROBE 1b 条旧稿遗留 199 words 纠正为 182 words，全表改引 v1.2，补充表数值零改动仅改指针，校样仅重排不改变原文。"
    "112 项与 95 项断言全部 0 失败，31 页逐页看完版式 PASS，主稿 SHA-256 {}… 未变。作者手工核验与门 B v1.2 独立复评待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:28 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U14（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.2 的 STROBE 清单、补充表 S1 至 S6 重建与门 A v1.2 逐页校样。"
    "写 STROBE_checklist_en_v1_2_JAS.md（{} 字节、SHA-256 {}…）与 Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md（{} 字节、SHA-256 {}…），构建脚本 build_u14_strobe_supp_v1_2_JAS.py 与 build_u14_strobe_supp_v1_2_result.json（{} 字节、SHA-256 {}…），112 项断言 0 失败 PASS。"
    "STROBE 34 子项报告 33 与 1 N/A（6b），适用覆盖 33/33（100%）、33/34（97.1%），1b 条旧稿遗留 199 words 改正为 182 words，全表改引 v1.2 与当前 SHA-256，补充表 S1 至 S6 数值零改动仅伴随稿指针改 v1.2。"
    "门 A v1.2 校样 GateA_proof_Manuscript_en_v1_2_JAS.docx 与 .pdf（{} 与 {} 字节、SHA-256 {}… 与 {}…，31 页，行号连续 2 至 614 共 613 个，页脚 Page X of 31 每页 1 次，4 表 216 非空单元格逐格一致，3 图在 p29 至 p31 与图注同页），"
    "verify_gate_a_proof_korea_v1_2_JAS.py 95 项断言 0 失败 PASS（结果 {} 字节、SHA-256 {}…），题名至 5. Conclusions 为 p1 至 p20 达 20 页门槛，Declarations 同页行 470 起，References p21 至 p24，Tables p25 至 p28，Figure legends p29 至 p31。"
    "110 dpi 渲染 31 张并拼 16 张两页版图全部 read_image 逐页看完，v1.2 修订落点（admissible rounding bound 0.0939 与 0.1178、133 printed recomputable cells、g = 0.6885% 与 1.0069325、descriptive trend bounds 与 non-inferential、formalised measurement-audit framework、transferable 与 novel 0 命中）版面无截断无溢出，结论 PASS。"
    "写 门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U14_strobe_supp_gateA_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 55.2 与 59.8 low），主稿与 STROBE 与补充表三门禁通过，check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 B v1.2 至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(st_bytes, st_sha[:8], su_bytes, su_sha[:8], br_bytes, br_sha[:8], dx_bytes, pf_bytes, dx_sha[:8], pf_sha[:8],
         vr_bytes, vr_sha[:8], rc_bytes, rc_sha[:8], sm_bytes, sm_sha[:8], ms_bytes, ms_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:28 新版手册已读（2026-12-30），已完成第③步 U14 JAS 英文升级稿 v1.2 的 STROBE 清单、补充表 S1 至 S6 重建与门 A v1.2 逐页校样："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U14（Journal of Applied Statistics 标准）："
    "写 STROBE_checklist_en_v1_2_JAS.md（{} 字节、SHA-256 {}…）与 Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md（{} 字节、SHA-256 {}…），"
    "build_u14_strobe_supp_v1_2_JAS.py 112 项断言 0 失败 PASS，STROBE 33 Reported 与 1 N/A（6b）适用覆盖 33/33（100%）、33/34（97.1%），1b 条旧遗留 199 words 改正为 182 words，补充表数值零改动仅改伴随稿指针。"
    "门 A v1.2 校样 GateA_proof_Manuscript_en_v1_2_JAS.docx 与 .pdf（{} 与 {} 字节、SHA-256 {}… 与 {}…，31 页，行号连续 2 至 614，4 表 216 非空单元格，3 图 p29 至 p31 与图注同页），"
    "verify_gate_a_proof_korea_v1_2_JAS.py 95 项断言 0 失败 PASS，题名至 Conclusions p1 至 p20 达标 20 页门槛，16 张两页版图全部 read_image 逐页看完结论 PASS。"
    "写 门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U14_strobe_supp_gateA_v1_2_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS，check_correspondence_email PASS，paper_quality_gate PASS 100/100。"
    "未改 Manuscript_en_v1_2_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 B v1.2 至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零。"
).format(st_bytes, st_sha[:8], su_bytes, su_sha[:8], dx_bytes, pf_bytes, dx_sha[:8], pf_sha[:8],
         rc_bytes, rc_sha[:8], sm_bytes, sm_sha[:8], ms_bytes, ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U14"), (AI, AI_NOTE, "2026-12-31 U14")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 U14" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U14" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:20 新版手册已读") and "U13" in ln:
            idx = i
            break
    if idx is None:
        print("U13 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, STROBE, SUPP, DOCX, PDF, RECORD, SUMMARY, BUILD_RES, VERIFY_RES, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
