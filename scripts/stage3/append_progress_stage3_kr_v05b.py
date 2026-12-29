# -*- coding: utf-8 -*-
"""Append one round line to PROGRESS.md using the file's CRLF format."""
import io

P = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md"
LINE = (
    "- 2026-12-29 17:36 ｜ 论文流水线轮次（自动事件）A 车道：17:36 本地单次复测门户，Springer Nature 六入口均 HTTP 503"
    "（submission.springernature.com、submission.nature.com、link.springer.com/journal/10694、www.springernature.com、"
    "bmcpublichealth.biomedcentral.com、jomtjournal.biomedcentral.com，0.23 至 0.50 秒，外部故障未缓解，按不无限重试原则"
    "未多路径空转、未重复推飞书、未投稿、未上锁），Frontiers 期刊页 HTTP 200（0.62 秒），ScholarOne bmjopen 与 oemed 与 "
    "jpubh 与 sjweh 四入口 HTTP 200（0.62 至 0.74 秒），OEM 三页均 HTTP 403（0.16 至 0.18 秒），结果存 "
    "阶段3-B-韩国工作事故统计测量审计/portal_retest_stage3_kr_round_20261229_1736.json（3,212 字节，SHA-256 5ecd9174…）。"
    "按上一轮下一步完成 round-027 候选 2（P1，韩国 e-나라지표 1514 산업재해 현황 1998–2025 测量审计）阶段 3 v0.5 OEM 格式"
    "投稿 Word 校样与 PDF 构建、门 A 逐页目检与门 C 与校样 writing-gate：① 校样构建：新建 _src/round027_korea/stage3/"
    "build_oem_v05_proof_kr.py（28,676 字节 2ba37b7b…），只读读取 Manuscript_draft_v0.5.md（44,735 字节 ee07f3c0…）与 "
    "STROBE_checklist_en_v5_Korea.md（12,045 字节 d4adf5c3…）与 Table_S1_full_series_1998_2025.md（3,074 字节 019ed549…），"
    "生成前后源哈希一致，按 BMJ Author Hub 版式（A4、Times New Roman 12 pt、页脚 Page X of Y 域、正文边距 2.2 cm、" 
    "STROBE 与 Table S1 横向边距 1.5 cm、一级标题加粗大写、图宽 15.2 cm）产出三份校样：Manuscript_v0.5_OEM_门A校样.docx "
    "（1,689,250 字节 0be9bef1…）与 .pdf（780,502 字节 b8331c12…，15 页，Word 6,603 词，1 题名 11 一级标题 20 二级标题 "
    "68 段 16 条文献 4 表 3 幅嵌图），STROBE_v5_OEM_门A校样.docx（42,710 字节 0aa728de…）与 .pdf（138,857 字节 e6a992e9…，"
    "2 页，1,623 词），Table_S1_OEM_门A校样.docx（39,499 字节 fdb1152f…）与 .pdf（138,548 字节 1b3d20c2…，1 页，409 词，"
    "11 列 28 年）；结构回读三份段落 PDF 缺失 0 与表格单元格 PDF 缺失 0 与未完成标记 0，页脚域在位，主稿嵌入图片 3 幅，"
    "摘要 247 词与关键词 3 个，表格源与校样 4 对 4 行数相符，文献 16 条，OEM 本刊自引 3 条，匿名性检查通过（作者名 0、"
    "学校邮箱 0、ORCID 0、@ 字符 0），元数据 build_oem_v05_proof_kr_meta.json（4,783 字节 ae06fa09…）。② 门 A：新建 "
    "render_proof_pages_oem_v05_kr.py（2,253 字节 180c11b2…）按 110 dpi 渲染 18 页到 _visual_check_oem_v05 并出 6 张 2×2 "
    "拼图，read_image 逐页目检 18 页（主稿 15 页、STROBE 2 页、Table S1 1 页），无溢出、无表格吞正文、无跨页错位、无乱码、"
    "无 markdown 残留、页码齐全，新建 make_gateA_inventory_oem_v05_kr.py（1,947 字节 874cc2eb…）与 "
    "stage3_gateA_visual_check_inventory_oem_v05.json（3,893 字节 61269587…，declared 18、rendered 18、inspected 18、"
    "missing 0、all_pass true）。③ 门 C 与校样 writing-gate：新建 run_v05_proof_gates_kr.py（4,038 字节 dc58c413…），"
    "三份校样 DOCX gate_text 均 returncode 0 与 FAIL 0 与 WARN 0（日志 gateC_oem_v05_proof_1 至 3_20261229.log），"
    "主稿校样 DOCX writing-gate PASS（无阻断项与无警告项，AI 率 29.8 low 低于 40 上限，advisory 1 处局限表述提示与 60 条"
    "超长句建议，日志 oem_v05_writing_gate_proof_Manuscript_20261229.log 哈希 fb16c5b8…），汇总 "
    "stage3_v05_proof_gates_kr.json（2,714 字节 ce908df4…，阶段 3 目录与 _src 各一份，all_pass true）。④ 记录：新建 "
    "阶段3_v0.5_OEM门A校样与门C与校样writing-gate记录_20261229.md（7,000 字节 4d250e39…），三项文档门禁 all_pass true"
    "（writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS，AI 率 53.0 low，stage3_v05_oem_record_gates_kr.json）。"
    "未改 v0.1 至 v0.4 主稿与 STROBE v1 至 v4 与对账 v01 至 v04、v0.5 主稿与 STROBE v5 与 Table S1 源稿、创新性评估、"
    "目标刊推荐、阶段 3 各记录、阶段 1 与阶段 2 全部冻结源与面板、results_stage2.json、figures 11 件、其他候选目录与"
    "投稿包、投稿锁、投稿台账、看板、PENDING.md、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。下一步：新建"
    "公开 GitHub 仓库并匿名回读一致，补 Title Page 与 Cover Letter 与提交前检查记录与投稿包，按 OEM ScholarOne 填报"
    "信息表提交，提交成功后上锁、记投稿台账、同步看板 T-0086 并按手册第六.6 向作者飞书汇报一次；每轮单次复测 Springer "
    "Nature 六入口与 OEM ScholarOne 入口；DSH-MailWatch 继续值守 BMJ Open 在审稿 bmjopen-2026-133135。无新增硬阻塞。"
)

with io.open(P, "r", encoding="utf-8", newline="") as f:
    text = f.read()
if not text.endswith("\r\n"):
    text = text.rstrip("\r\n") + "\r\n"
if LINE in text:
    raise SystemExit("line already present")
text = text + LINE + "\r\n"
with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("appended", len(LINE), "chars; total chars", len(text))
