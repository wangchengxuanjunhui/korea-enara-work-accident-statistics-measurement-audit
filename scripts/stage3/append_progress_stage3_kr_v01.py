# -*- coding: utf-8 -*-
"""Append one round line to PROGRESS.md using the file's CRLF format."""
import io

P = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md"
LINE = (
    "- 2026-12-29 15:20 ｜ 论文流水线轮次（自动事件）A 车道：15:18 本地单次复测门户，Springer Nature 六入口均 HTTP 503"
    "（submission.springernature.com、submission.nature.com、link.springer.com/journal/10694、www.springernature.com、"
    "bmcpublichealth.biomedcentral.com、jomtjournal.biomedcentral.com，0.27 至 1.30 秒，外部故障未缓解，按不无限重试原则"
    "未多路径空转、未重复推飞书、未投稿、未上锁），Frontiers 期刊页 HTTP 200（2.74 秒），ScholarOne bmjopen、oemed、"
    "jpubh、sjweh 四入口 HTTP 200（0.60 至 0.93 秒），OEM 两页 HTTP 403 与一页超时，结果存 "
    "阶段3-B-韩国工作事故统计测量审计/portal_retest_stage3_kr_20261229.json（3,283 字节，SHA-256 39658ee8…）。"
    "按上一轮下一步完成 round-027 候选 2（P1，韩国 e-나라지표 1514 산업재해 현황 1998–2025 测量审计）阶段 3 v0.1 "
    "英文主稿、STROBE 清单与数字对账：① 英文主稿 Manuscript_draft_v0.1.md（43,783 字节，269 行，SHA-256 f6c5b02f8fed6321…，"
    "OEM Original research 结构）：题名 Denominators, definitional breaks and internal consistency of South Korea's national "
    "work accident statistics, 1998-2025: a measurement audit，四段式摘要 248 词（≤250），Key messages 三栏，关键词 3 个"
    "（Occupational injuries、Data accuracy、Population surveillance），Introduction、Methods、Results、Discussion、"
    "Conclusions、Declarations、19 条 Vancouver 参考文献、4 张表与 3 条图注，主文 4,492 词（≤4,500），正文无分号与破折号，"
    "正文首现引用顺序 1 至 19，OEM 本刊自引 6 条（refs 6 至 11：Orellana 2021、Kreshpaj 2022、Holm Ingelsrud 2023、"
    "Collie 2024、Lilley 2021、Lee 2021），12 条期刊文献均经 Crossref 核对元数据，6 条官方报告对应冻结源。核心数字："
    "2025 年재해율 0.65% 对 0.67%，재해자수 147,130 对 142,771（+3.05%），가입자수 22,754,436 对 21,420,560（+6.23%），"
    "victim effect +3.05%、denominator effect −5.86%、net −2.99%、反事实 0.6869%；分项가입자수行业与规模两套合计均 "
    "22,597,776，缺口 156,660 即 0.69% 而 2024 年为 0；재해자수与사망자数分项精确闭合；300 人以下 0.7009% 对 0.7030%"
    "（−0.30%）与 300 人以上 0.4389% 对 0.4989%（−12.03%）；133 个可算前年比仅 2003 年死亡印刷 10.9% 对表列复算 3.69% "
    "与改定前 12.21% 失配；2014 与 2015 断点无正向台阶，2018 年率 +12.50% 与通勤事故排除方向相反；指标 8102 全口径 0.99‱ "
    "对 1514 사고성 0.38‱ 即 2.6 倍（复算 2.58）；2026 Q2 与 Q3 累计对照显示指标页叙述滞后一季。② 英文 STROBE 清单 "
    "STROBE_checklist_en_v1_Korea.md（11,431 字节，SHA-256 0d2e221c…）：34 子项 Reported 33、Not applicable 1（6b，无个体"
    "参与者）、Partial 0，适用子项 33/33（100%），全部 33/34（97.1%），逐项给主稿章节与行号。③ 数字对账 "
    "reconcile_stage3_v01_numbers_kr.py 运行 170 项检查全部通过、0 失败，输出 stage3_v01_numbers_reconciliation.json（25,333 "
    "字节，2c56993f…）与 Numbers_traceability_stage3_v01_Korea.md（2,226 字节，cd3428e9…），覆盖结构计数、2003 失配、"
    "2002 与 2003 历史数字与 11.06% 反推、2025 分解、闭合、规模分层、断点台阶、8102 与季度对照、R1 与 R2、表 2 与表 3 "
    "数值、词数、引用顺序、OEM 自引与 STROBE 覆盖。④ 门禁：主稿 writing_check 通过、gate_text FAIL 0 与 WARN 0、"
    "writing-gate PASS（AI 率 48.7 low，无阻断无警告，4 处超长句提示非阻断；AI 率高于 40 上限列为提交前文字精修项），"
    "STROBE writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS_WITH_WARN（AI 率 61.4，表格化清单重复句式，"
    "无阻断），数字对账文档 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 38.4 low），"
    "记录 阶段3_v0.1_英文主稿与STROBE与数字对账记录_20261229.md 三项门禁全过（AI 率 50.2 low）。paper_quality_gate.py "
    "复跑创新性 40/40、学术性 30/30、论文质量 8/30、总分 78/100、结论 FAIL（暂缓投稿），未过项为图件不足 2 个与缺门 B "
    "对抗审稿报告，另 WARN 缺图件来源与脚本登记，属主稿 v0.1 完成、图件与门 B 尚未制作的预期状态，未据此投稿。未改阶段 1 "
    "与阶段 2 全部文件、7 个面板、results_stage2.json、创新性评估、目标刊推荐、阶段 3 启动记录、其他候选目录与稿件与"
    "投稿包、公开仓库、投稿锁、投稿台账、看板、PENDING.md、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。"
    "下一步：绘制 3 至 4 幅 600 dpi 图件（长序列与断点、2025 年率降与闭合、外部产品对照）并生成图源 CSV、figure_sources.json "
    "与绘图脚本，嵌入主稿后重跑数字对账与三项文档门禁，再以 v0.1 为对象做门 B 不少于三家不同厂商独立对抗审稿（含对抗角色"
    "与复核角色、分歧逐条裁决），出 v0.2 并复评 P0 清零，重跑 paper_quality_gate 达 PASS，随后门 A 逐页、门 C、公开仓库"
    "匿名回读一致、Title Page 与 Cover Letter 与投稿包与提交前检查记录，按 OEM ScholarOne 填报提交；提交前把主稿 AI 率"
    "压到 40 以下并复核。每轮单次复测 Springer Nature 六入口，恢复即按既有填报信息表提交等待中的 Fire Technology v0.5、"
    "JOMT v3、BMC Public Health v0.2 或间皮瘤 v0.5；DSH-MailWatch 继续值守 BMJ Open 在审稿 bmjopen-2026-133135。无新增硬阻塞。"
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
