# -*- coding: utf-8 -*-
import pathlib

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
ARG = S3 / "论证链自检.md"
AIR = S3 / "AI使用记录.md"

V11_LINE = (
    "> v1.1 状态：2026-12-31 U12 完成 `阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md`"
    "（319 行、54,407 字节、SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82），"
    "正文由 7,261 词压至 5,520 词（净减 1,741 词），摘要由 199 词压至 185 词，全部数值、U4 与 U5 锁定段、"
    "4 表 3 图 20 条文献与 3 条 JAS 自引保留，2.8 节内部流水线代号已清理。STROBE v1.1 与补充表 S1 至 S6 v1.1 "
    "已重建（108 项断言 0 失败），数字对账 v1.1 474 项 0 失败，check_en v1.1 244 项 0 失败。"
)

GATE_LINE = (
    "> 门 A 状态：2026-12-31 U12 完成 v1.1 门 A 校样 `GateA_proof_Manuscript_en_v1_1_JAS.docx` 与 `.pdf`"
    "（31 页、行号 2 至 614 连续、4 表 216 非空单元格、3 图 p29 至 p31），版式逐页目检 PASS，独立核验 81 项 0 失败。"
    "双倍行距正文题名至 Conclusions 为 p1 至 p20 共 20 页，达到 JAS 20 页门槛（官方模板口径留阶段 6 核验）。"
    "v1 的 L75 内部流水线代号已清理并核验 0 命中。"
)

NEW_ROW = (
    "| v1.1 压缩与门 A 校样（U12）：正文 7,261 词压至 5,520 词（净减 1,741 词，23.98%），摘要 199 至 185 词，"
    "数值、U4 与 U5 锁定段、4 表 3 图 20 条文献保留，2.8 节内部流水线代号清零。"
    "GateA_proof_Manuscript_en_v1_1_JAS.docx（1,693,064 字节、SHA-256 39d08faa…）与 .pdf（818,368 字节、"
    "SHA-256 31c1fa73…）31 页，行号连续 2 至 614 共 613 个，4 表 216 非空单元格，3 图 p29 至 p31。"
    "题名至 Conclusions 为 p1 至 p20，Declarations 同页起于行 471，References p21 至 p24，Tables p25 至 p28，"
    "Figure legends p29 至 p31 "
    "| 门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md，数字对账_en_v1.1_JAS_2026-12-31.md，"
    "upgrade_U12_v1_1_compression_JAS.md，build_en_v1_1_JAS.py 与 meta（61 项 0 失败），"
    "check_en_v1_1_JAS.py 与 result.json（244 项 0 失败），check_numbers_en_v1_1_JAS.py 与 result.json（474 项 0 失败），"
    "STROBE_checklist_en_v1_1_JAS.md 与 Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md（108 项 0 失败），"
    "verify_gate_a_proof_korea_v1_1_JAS.py 与 result.json（81 项 0 失败），16 张两页版图 "
    "| 版本 319 行 54,407 字节，摘要 185 词，正文 5,520 词，A4 与 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距，"
    "4 表 216 非空单元格与 Markdown 逐格一致，3 图与图注同页，匿名 token 0 命中，DOCX 作者空无批注无修订，"
    "源稿与三图哈希未变 "
    "| 20 页门槛按双倍行距 12 pt 稿面口径达标，官方模板未取得，模板口径页数留阶段 6 终检如实记录。"
    "压缩只删减措辞与重复表述，不改数值、口径、假设与结论强度。未改 v1 稿、v0.6 稿、原始数据、STROBE v1、"
    "补充表 v1、公开仓库、投稿锁与台账、A 车道，未投稿未上锁，R-07 保持未完成 "
    "| PASS，20 页稿面门槛达标（模板口径待阶段 6 核验），内部代号清零。下一步门 B v1.1、门 C、writing-gate、"
    "paper_quality_gate 与公开仓库同步匿名回读 |"
)

NEW_CHANGE = (
    "- 2026-12-31（第③步 U12）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1.1 压缩、内部代号清理、"
    "配套重建与门 A v1.1 逐页目检。写 Manuscript_en_v1_1_JAS.md（319 行、54,407 字节、aea4b9f6…），"
    "正文 7,261 至 5,520 词（净减 1,741 词，23.98%），摘要 199 至 185 词，全部数值、U4 与 U5 锁定段、"
    "4 表 3 图 20 条文献与 3 条 JAS 自引保留，2.8 节内部流水线代号清零。"
    "build_en_v1_1_JAS.py 61 项与 check_en_v1_1_JAS.py 244 项断言 0 失败。"
    "数字对账 check_numbers_en_v1_1_JAS.py 474 项 0 失败，写 数字对账_en_v1.1_JAS_2026-12-31.md。"
    "STROBE v1.1（15,528 字节、ec799bb8…）与补充表 v1.1（27,989 字节、fda8434e…）由 build_u12_strobe_supp_v1_1_JAS.py "
    "108 项断言 0 失败重建。门 A v1.1 校样 31 页、行号 2 至 614 共 613 个、4 表 216 单元格、3 图 p29 至 p31，"
    "题名至 Conclusions 为 p1 至 p20 共 20 页，达到 JAS 20 页门槛（官方模板口径留阶段 6 核验），"
    "verify_gate_a_proof_korea_v1_1_JAS.py 81 项断言 0 失败，31 张 110 dpi 单页拼 16 张两页版图全部 read_image 逐页看完，"
    "版式 PASS。写 门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md 与 upgrade_U12_v1_1_compression_JAS.md，"
    "三件新文档均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS。"
    "未改 v1 稿（40fafacb… 未变）、v0.6 稿、原始数据与阶段 2 结果、STROBE v1、补充表 v1、图件源数据、公开仓库、"
    "投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
)

NEW_AI_ROW = (
    "| U12 v1.1 压缩与门 A v1.1 | DeepSeek Harness 重读新版手册并起草 build_en_v1_1_JAS.py、check_en_v1_1_JAS.py、"
    "check_numbers_en_v1_1_JAS.py、build_u12_strobe_supp_v1_1_JAS.py、build_gate_a_proof_korea_v1_1_JAS.py、"
    "verify_gate_a_proof_korea_v1_1_JAS.py 与记录，本地 Word COM 转 PDF，PyMuPDF 与 python-docx 核验 "
    "| 产出 Manuscript_en_v1_1_JAS.md（319 行、54,407 字节、aea4b9f6…，摘要 185 词，正文 5,520 词，净减 1,741 词），"
    "STROBE v1.1（15,528 字节、ec799bb8…）与补充表 v1.1（27,989 字节、fda8434e…），"
    "GateA_proof_Manuscript_en_v1_1_JAS.docx（1,693,064 字节、39d08faa…）与 .pdf（818,368 字节、31c1fa73…）31 页，"
    "写三件记录文档 "
    "| build 61 项、check_en 244 项、数字对账 474 项、STROBE 与补充表 108 项、门 A v1.1 独立核验 81 项全部 0 失败。"
    "110 dpi 31 页拼 16 张两页版图全部 read_image 逐页看完，版式 PASS。正文题名至 Conclusions 为 p1 至 p20 共 20 页，"
    "达到 JAS 20 页门槛（官方模板口径留阶段 6 核验），L75 内部代号 0 命中。三件文档 writing_check 通过、"
    "gate_text FAIL 0 与 WARN 0、writing-gate PASS "
    "| 是，v1.1 主稿与 STROBE v1.1 与补充表 v1.1 进入阶段 6 归档，门 A 与数字对账记录归档。"
    "未改 v1 稿、数据、图件与结论 |"
)

NEW_AI_NOTE = (
    "- 2026-12-31 U12：由 DeepSeek Harness 重读新版手册并完成 JAS v1.1 压缩、内部代号清理、配套重建、数字对账与"
    "门 A v1.1 校样及逐页目检。v1.1 只删减措辞与重复表述，不改数字、公式、口径、假设与结论强度，全部数值与"
    "U4 与 U5 锁定段逐字保留，对账 474 项 0 失败。正文压缩至 5,520 词，双倍行距稿面题名至 Conclusions 为 20 页，"
    "达到 20 页门槛，官方模板口径页数留阶段 6 终检如实记录。门 A 独立核验 81 项 0 失败，31 页逐页看完版式 PASS。"
    "作者手工通读与门 B v1.1 独立复核待阶段 6 完成。"
)


def apply():
    lines = ARG.read_text(encoding="utf-8").splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith("> v1 配套：")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, V11_LINE)
    idx = [i for i, l in enumerate(lines) if l.startswith("> 门 A 状态：")]
    assert len(idx) == 1
    lines[idx[0]] = GATE_LINE
    idx = [i for i, l in enumerate(lines) if l.startswith("| 门 A 校样与逐页目检（U11）：")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, NEW_ROW)
    if lines and lines[-1].strip() != "":
        lines.append("")
    lines.append(NEW_CHANGE)
    ARG.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    lines = AIR.read_text(encoding="utf-8").splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith("- 稿件：")]
    assert len(idx) == 1
    lines[idx[0]] = lines[idx[0]].rstrip() + (
        " 2026-12-31 U12 产出 JAS 英文升级稿 `阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md`"
        "（319 行、54,407 字节、SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82，"
        "摘要 185 词，正文 5,520 词）。"
    )
    idx = [i for i, l in enumerate(lines) if l.startswith("- 记录范围：")]
    assert len(idx) == 1
    old = "、U11 门 A 校样与逐页目检。"
    assert old in lines[idx[0]]
    lines[idx[0]] = lines[idx[0]].replace(old, "、U11 门 A 校样与逐页目检、U12 v1.1 压缩与门 A v1.1 校样。")
    idx = [i for i, l in enumerate(lines) if l.startswith("| U11 门 A 校样与逐页目检 |")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, NEW_AI_ROW)
    if lines and lines[-1].strip() != "":
        lines.append("")
    lines.append(NEW_AI_NOTE)
    AIR.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("records updated", len(ARG.read_text(encoding="utf-8").splitlines()), len(AIR.read_text(encoding="utf-8").splitlines()))


if __name__ == "__main__":
    apply()
