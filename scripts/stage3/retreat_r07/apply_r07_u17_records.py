# -*- coding: utf-8 -*-
"""Apply R-07 U17 (v1.3 Gate A proof and page-by-page inspection) records."""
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
GATE_A_REC = os.path.join(S3, "门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md")
SUMMARY = os.path.join(S3, "upgrade_U17_gateA_v1_3_JAS.md")
META = os.path.join(R07, "gate_a_proof_korea_v1_3_meta.json")
VRES = os.path.join(R07, "verify_gate_a_proof_korea_v1_3_JAS_result.json")
DOCX = os.path.join(S3, "GateA_proof_Manuscript_en_v1_3_JAS.docx")
PDF = os.path.join(S3, "GateA_proof_Manuscript_en_v1_3_JAS.pdf")


def sha(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), len(b)


ms_sha, ms_bytes = sha(MS)
rec_sha, rec_bytes = sha(GATE_A_REC)
sum_sha, sum_bytes = sha(SUMMARY)
meta_sha, meta_bytes = sha(META)
vres_sha, vres_bytes = sha(VRES)
docx_sha, docx_bytes = sha(DOCX)
pdf_sha, pdf_bytes = sha(PDF)

AG_NOTE = (
    "\n- 2026-12-31（第③步 U17）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.3 门 A 逐页校样与逐页目检，"
    "对象 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}…，构建前后未改）。"
    "写 GateA_proof_Manuscript_en_v1_3_JAS.docx（{} 字节、SHA-256 {}…）与 .pdf（{} 字节、SHA-256 {}…），31 页，Word 词数 7,864。"
    "题名至 5. Conclusions 为 p1 至 p20（Conclusions 起于 p20 行 457，Declarations 起于 p20 行 472），References p21 至 p24，Tables p25 至 p28，"
    "Figure legends p29 至 p31，20 页门槛按双倍行距 12 pt 校样口径达标。行号连续 2 至 617 共 616 个，页脚 Page X of 31 每页 1 次，"
    "4 表 216 个非空单元格逐格一致，3 幅 600 dpi 图各与图注同页。v1.3 的 11 行修订正文 9 行与 Table 2 表注与 Table 3 表注逐页核对到位，旧版 9 处措辞 0 命中，内部流水线代号 0 命中。"
    "build_gate_a_proof_korea_v1_3_JAS.py 由 make_v1_3_gate_a_scripts.py 从 v1.2 脚本派生，verify_gate_a_proof_korea_v1_3_JAS.py 116 项断言 0 失败 PASS。"
    "110 dpi 渲染 31 张单页并拼 16 张两页版图全部 read_image 逐页看完，逐页目检 PASS。写 门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U17_gateA_v1_3_JAS.md（{} 字节、SHA-256 {}…），"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS。"
    "未改 Manuscript_en_v1_3_JAS.md（{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(ms_bytes, ms_sha[:8], docx_bytes, docx_sha[:8], pdf_bytes, pdf_sha[:8], rec_bytes, rec_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

AI_NOTE = (
    "\n- 2026-12-31 U17：由 DeepSeek Harness 按 v1.3 稿派生 build_gate_a_proof_korea_v1_3_JAS.py、render_gate_a_pages_korea_v1_3_JAS.py 与 verify_gate_a_proof_korea_v1_3_JAS.py，"
    "生成 31 页双倍行距校样并核对行号连续 2 至 617、4 表 216 个非空单元格、3 幅 600 dpi 图与图注同页，新增 14 项 v1.3 内容锚点与 9 项 v1.2 旧措辞清零断言，116 项断言 0 失败。"
    "31 张 110 dpi 页面与 16 张两页版图由模型逐页读图目检，结论 PASS，无阻断版式问题。"
    "主稿 SHA-256 {}… 未变，作者手工核验与门 B 最终确认待阶段 6 完成。\n"
).format(ms_sha[:8])

PROG_LINE = (
    "- 2026-12-31 04:52 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U17（Journal of Applied Statistics 标准）：JAS 英文升级稿 v1.3 门 A 逐页校样与逐页目检。"
    "写 GateA_proof_Manuscript_en_v1_3_JAS.docx（{} 字节、SHA-256 {}…）与 .pdf（{} 字节、SHA-256 {}…），31 页，Word 词数 7,864，"
    "题名至 Conclusions p1 至 p20（Conclusions 行 457，Declarations 行 472），References p21 至 p24，Tables p25 至 p28，Figure legends p29 至 p31，20 页门槛达标。"
    "行号连续 2 至 617 共 616 个，页脚每页恰 1 次，4 表 216 个非空单元格逐格一致，3 幅 600 dpi 图与图注同页。v1.3 的 11 行修订全部落点核对到位，旧版 9 处措辞 0 命中。"
    "verify_gate_a_proof_korea_v1_3_JAS.py 116 项断言 0 失败 PASS（结果 {} 字节、SHA-256 {}…），110 dpi 的 31 张单页与 16 张两页版图全部 read_image 逐页看完，门 A 版式结论 PASS。"
    "写 门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U17_gateA_v1_3_JAS.md（{} 字节、SHA-256 {}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(docx_bytes, docx_sha[:8], pdf_bytes, pdf_sha[:8], vres_bytes, vres_sha[:8], rec_bytes, rec_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

POOL_LINE = (
    "  - 2026-12-31 04:52 新版手册已读（2026-12-30），已完成第③步 U17 JAS 英文升级稿 v1.3 的门 A 逐页校样与逐页目检："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U17（Journal of Applied Statistics 标准）："
    "写 GateA_proof_Manuscript_en_v1_3_JAS.docx（{} 字节、SHA-256 {}…）与 .pdf（{} 字节、SHA-256 {}…），31 页，Word 词数 7,864，题名至 Conclusions p1 至 p20（Conclusions 行 457，Declarations 行 472），References p21 至 p24，Tables p25 至 p28，Figure legends p29 至 p31，20 页门槛达标。"
    "行号连续 2 至 617 共 616 个，页脚 Page X of 31 每页 1 次，4 表 216 个非空单元格逐格一致，3 幅 600 dpi 图各与图注同页；v1.3 的 11 行修订正文 9 行与表 2 与表 3 表注逐页核对到位，旧版 9 处措辞 0 命中。"
    "verify_gate_a_proof_korea_v1_3_JAS.py 116 项断言 0 失败 PASS，110 dpi 的 31 张单页与 16 张两页版图全部 read_image 逐页看完，门 A 版式结论 PASS。"
    "写 门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md（{} 字节、SHA-256 {}…）与 upgrade_U17_gateA_v1_3_JAS.md（{} 字节、SHA-256 {}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS。"
    "未改 Manuscript_en_v1_3_JAS.md（319 行、{} 字节、SHA-256 {}… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
).format(docx_bytes, docx_sha[:8], pdf_bytes, pdf_sha[:8], rec_bytes, rec_sha[:8], sum_bytes, sum_sha[:8], ms_bytes, ms_sha[:8])

for path, note, tag in [(AG, AG_NOTE, "第③步 U17"), (AI, AI_NOTE, "2026-12-31 U17")]:
    s = open(path, encoding="utf-8").read()
    if tag in s:
        print("already updated", os.path.basename(path))
    else:
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(note)
        print("appended", os.path.basename(path))

s = open(PROG, encoding="utf-8").read()
if "第③步 U17" in s:
    print("progress already has entry")
else:
    if not s.endswith("\n"):
        s += "\n"
    s += PROG_LINE + "\n"
    open(PROG, "w", encoding="utf-8", newline="\n").write(s)
    print("appended progress")

lines = open(POOL, encoding="utf-8").read().split("\n")
if any("第③步 U17" in x for x in lines):
    print("pool already has entry")
else:
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 04:49 ") and "U16" in ln:
            idx = i
            break
    if idx is None:
        print("U16 pool line not found")
    else:
        lines.insert(idx + 1, POOL_LINE)
        open(POOL, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("inserted pool line at", idx + 2)

for p in [MS, DOCX, PDF, GATE_A_REC, SUMMARY, META, VRES, AG, AI, PROG, POOL]:
    h, n = sha(p)
    print(os.path.basename(p), n, h)
