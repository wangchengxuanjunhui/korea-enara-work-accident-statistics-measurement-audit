# -*- coding: utf-8 -*-
"""U11: update 论证链自检.md and AI使用记录.md for the Gate A proof step."""
import pathlib

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")
ARG = S3 / "论证链自检.md"
AIR = S3 / "AI使用记录.md"

GATE_LINE = (
    "> 门 A 状态：2026-12-31 U11 完成门 A 校样 `GateA_proof_Manuscript_en_v1_JAS.docx` 与 `.pdf`"
    "（36 页、行号 2 至 733 连续、4 表 216 非空单元格、3 图 p34 至 p36），版式逐页目检 PASS，独立核验 79 项 0 失败。"
    "双倍行距正文 p1 至 p25 共 25 页，超过 JAS 20 页门槛，列 v1.1 压缩整改项。"
    "源稿 L75 的 U1 至 U3 内部脚本代号列 v1.1 必改。"
)

NEW_ROW = (
    "| 门 A 校样与逐页目检（U11）：GateA_proof_Manuscript_en_v1_JAS.docx（1,696,147 字节、SHA-256 a824d356…）与 .pdf"
    "（839,120 字节、SHA-256 2e0c51cc…），36 页。题名至 Conclusions 为 p1 至 p25，Declarations 起于 p25，"
    "References p26 至 p29，Tables p30 至 p33，Figure legends p34 至 p36。行号连续 2 至 733 共 732 个，"
    "4 表 216 非空单元格与 Markdown 逐格一致，3 图各占 p34、p35、p36 并与图注同页。首版 Table 2 表注孤立到 p31，"
    "重建后同落 p31。独立核验 79 项 0 失败。20 页核对：双倍行距正文 25 页，超过 JAS 20 页门槛，"
    "按官方模板口径未能核验。源稿 L75（p12 行 257）U1 to U3 scripts 内部代号列为 v1.1 必改 "
    "| 门A_逐页目检记录_en_v1_JAS_2026-12-31.md，upgrade_U11_gateA_JAS.md，gate_a_proof_korea_v1_meta.json，"
    "verify_gate_a_proof_korea_v1_JAS.py 与 result.json（79 项 0 失败），build_gate_a_proof_korea_v1_JAS.py，"
    "render_gate_a_pages_korea_v1_JAS.py，18 张两页版图 gate_a_pages_korea_v1_JAS/spreads "
    "| 版式 A4 与 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距与三线表 9 pt 与连续行号与页脚 Page X of Y，"
    "图宽 14.0 cm。源稿 40fafacb… 与三图哈希构建前后未变。表格逐格一致，段落全部可在 PDF 检索，"
    "匿名 token 0 命中，DOCX 作者空无批注无修订 "
    "| 竞争解释为页数门槛可能按 JAS 官方模板而不是双倍行距稿面。本机未取得模板，2026-12-31 直连 T&F 403，"
    "故按现行稿面如实记为 25 页超 20 页，同时标官方模板口径待核，不把未核事项写成已达标 "
    "| 版式逐页目检 PASS，20 页门槛待 v1.1 压缩或模板复核，L75 内部代号待 v1.1 清理。"
    "未改主稿与其余冻结产物，未投稿未上锁，R-07 保持未完成 |"
)

NEW_CHANGE = (
    "- 2026-12-31（第③步 U11）：新版手册已读（2026-12-30）。完成 JAS 英文升级稿 v1 门 A 校样与逐页目检。"
    "写门 A 校样 GateA_proof_Manuscript_en_v1_JAS.docx（1,696,147 字节、a824d356…）与 .pdf（839,120 字节、2e0c51cc…），"
    "36 页，行号连续 2 至 733 共 732 个，4 表 216 非空单元格，3 图位于 p34 至 p36，页脚 Page X of 36 每页恰 1 次。"
    "首版 Table 2 表注孤立 p31，构建脚本对 Table 2 标题设 page_break_before 后重建，表与表注同页。"
    "渲染 36 张 110 dpi 单页并拼 18 张两页版图全部 read_image 逐页看完，修正后复看 p29 至 p34，版式结论 PASS。"
    "verify_gate_a_proof_korea_v1_JAS.py 79 项断言 0 失败。20 页上限核对：双倍行距正文 p1 至 p25 共 25 页，"
    "超过 JAS 20 manuscript pages 门槛，官方模板未取得，标为 v1.1 整改与阶段 6 必办。"
    "发现源稿 L75（p12 行 257）含 U1 to U3 scripts 内部流水线代号，列 v1.1 必改。"
    "写 门A_逐页目检记录_en_v1_JAS_2026-12-31.md 与 upgrade_U11_gateA_JAS.md，更新本文件与 AI使用记录.md。"
    "未改 Manuscript_en_v1_JAS.md（40fafacb… 未变）、v0.6、STROBE v1、补充表、图件源数据、公开仓库、"
    "投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步 v1.1 压缩正文并清理 L75，重跑 check_en、数字对账、STROBE v1.1 与门 A v1.1。"
)

NEW_AI_ROW = (
    "| U11 门 A 校样与逐页目检 | DeepSeek Harness 重读新版手册并起草 build_gate_a_proof_korea_v1_JAS.py、"
    "render_gate_a_pages_korea_v1_JAS.py、verify_gate_a_proof_korea_v1_JAS.py 与记录，"
    "本地 Word COM 转 PDF，PyMuPDF 与 python-docx 核验 "
    "| 生成 GateA_proof_Manuscript_en_v1_JAS.docx（1,696,147 字节、a824d356…）与 .pdf（839,120 字节、2e0c51cc…），"
    "36 页，行号 2 至 733 连续，4 表 216 非空单元格，3 图 p34 至 p36，表题与表注同页。"
    "写 门A_逐页目检记录_en_v1_JAS_2026-12-31.md 与 upgrade_U11_gateA_JAS.md "
    "| 79 项断言 0 失败。110 dpi 36 页拼 18 张两页版图全部 read_image 逐页看完，修正后复看 p29 至 p34，版式 PASS。"
    "20 页核对双倍行距正文 25 页超 20 页门槛，官方模板未取得。发现 L75 含 U1 to U3 scripts 内部代号，列 v1.1 必改。"
    "两件文档 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS "
    "| 是，门 A 校样与目检记录与论证链自检与 AI记录纳入阶段 6 归档，未改主稿 |"
)

NEW_AI_NOTE = (
    "- 2026-12-31 U11：由 DeepSeek Harness 重读新版手册并构建 JAS v1 门 A 校样、渲染逐页目检与独立核验，"
    "版式 PASS，79 项断言 0 失败。U11 只做校样与核验，不改主稿、数据或结论。"
    "核对发现双倍行距正文 25 页超过 JAS 20 页门槛（官方模板口径待核），且源稿 L75 含 U1 to U3 内部脚本代号，"
    "两项均如实写入记录并列为 v1.1 整改。作者手工通读与门 B 独立复核待阶段 6 完成。"
)


def apply():
    lines = ARG.read_text(encoding="utf-8").splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith("> v1 配套：")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, GATE_LINE)
    idx = [i for i, l in enumerate(lines) if l.startswith("| U10 HAC 修正与级联重验：")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, NEW_ROW)
    lines.append("")
    lines.append(NEW_CHANGE)
    ARG.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    lines = AIR.read_text(encoding="utf-8").splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith("- 记录范围：")]
    assert len(idx) == 1
    old = "、U10 HAC 修正与级联重验。"
    assert old in lines[idx[0]]
    lines[idx[0]] = lines[idx[0]].replace(old, "、U10 HAC 修正与级联重验、U11 门 A 校样与逐页目检。")
    idx = [i for i, l in enumerate(lines) if l.startswith("| U10 HAC 修正与级联重验 |")]
    assert len(idx) == 1
    lines.insert(idx[0] + 1, NEW_AI_ROW)
    if lines and lines[-1].strip() != "":
        lines.append("")
    lines.append(NEW_AI_NOTE)
    AIR.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("records updated", len(ARG.read_text(encoding="utf-8").splitlines()),
          len(AIR.read_text(encoding="utf-8").splitlines()))


if __name__ == "__main__":
    apply()
