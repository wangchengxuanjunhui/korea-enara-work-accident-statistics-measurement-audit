# -*- coding: utf-8 -*-
"""Append one round line to PROGRESS.md using the same CRLF format as the file."""
import io

P = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md"
LINE = (
    "- 2026-12-29 15:02 ｜ 论文流水线轮次（自动事件）A 车道：14:59 本地单次复测门户，Springer Nature 六入口"
    "（submission.springernature.com、submission.nature.com、link.springer.com/journal/10694、www.springernature.com、"
    "bmcpublichealth.biomedcentral.com、jomtjournal.biomedcentral.com）均 HTTP 503（外部故障未缓解，按不无限重试原则"
    "未多路径空转、未重复推飞书、未投稿、未上锁），Frontiers 期刊页 HTTP 200，ScholarOne bmjopen、oemed、jpubh、sjweh "
    "四入口 HTTP 200，OEM 官方三页 HTTP 403，结果存 阶段3-B-韩国工作事故统计测量审计/portal_retest_stage3_kr_20261229.json"
    "（3,213 字节，SHA-256 1a7fb520…）。按上一轮下一步新建 论文流水线/阶段3-B-韩国工作事故统计测量审计/ 与 "
    "_src/round027_korea/stage3/，完成 round-027 候选 2（P1，韩国 e-나라지표 1514 산업재해 현황 1998–2025 测量审计）"
    "阶段 3 启动：① 创新性评估.md（15,874 字节，SHA-256 3c8c9f79…）：阶段 1 初评 36/40 按阶段 2 实证复评 38/40"
    "（研究空白 9、贡献增量 10、最接近 3 篇 9、最笨合理基准 10，达新稿 36/40 门槛），写足研究空白、贡献一句话、"
    "最接近 3 篇（Rhee 2013、Choi 2016、Park 2026）对比、四个最笨合理基准、阶段 2 三项条件核实（2025 分项가입자수"
    "缺口 156,660 人即 0.69% 且 2024 年为 0，2003 年사망자수前年比印刷 10.9% 对表列复算 3.69% 与改定前 12.21% 均不符"
    "列为不可复现单元，2014 与 2015 断点无台阶而 2018 跳升 +12.50% 与通勤事故排除方向相反）、四类稳健性与指标 8102 "
    "与季度附件外部对照。② 目标刊推荐.md（17,672 字节，SHA-256 848cd4e2…）：在投锁快照 74 条（locked 65、released 9，"
    "updated 2026-12-29T13:56:07，SHA-256 ad029d9b…）与台账 1,388 行（SHA-256 1b494557…）复核韩国与 1514 均 0 命中。"
    "三档为首选 Occupational and Environmental Medicine（OEM，BMJ，SCIE，JCR Q2 120/443，IF 3.2，2025 医学 2 区二手待核，"
    "接受率 13% 官方页快照，含外审首决中位 69 天，订阅 0 APC，0 locked，台账 5 条为 THOR 稿 oemed-2026-111691 退稿并 "
    "released 记录），备选 Journal of Public Health（OUP，SCIE 与 SSCI，Q1 96/443，IF 3.5，0 APC，第三方 12% 待核，"
    "0 locked），保底 Epidemiology and Health（韩国流行病学会，SCIE Q2 IF 2.4，接受率 9%，首决 19 天，APC USD 800，"
    "0 locked）。写三问比较表与排除清单（BMJ Open 已由匈牙利 bmjopen-2026-133135 上锁，Frontiers in Public Health 已由"
    " IIDB 2113013 上锁，Public Health Reports 已由 PHR-26-0928- 上锁，其余 20 余刊在投锁定或排队）、OEM 官方 Aims & "
    "Scope 原文与五维逐条对照、OEM 硬项与风险。③ 本刊自引：Crossref 期刊端点 1351-0711 六组检索取 28 条候选，入选 "
    "6 条 OEM 文章（Collie 2024 10.1136/oemed-2023-109318、Holm Ingelsrud 2023 10.1136/oemed-2022-108773、Lee 2020 "
    "10.1136/oemed-2020-106687、Orellana 2021 10.1136/oemed-2020-107257、Kreshpaj 2021 10.1136/oemed-2021-107856、"
    "Lilley 2020 10.1136/oemed-2020-106812）经 reference_verify 6/6 VERIFIED、retraction_watch 6 DOI 0 changed，"
    "存 oem_selfcite_metadata.json。④ 记录 阶段3_启动与创新性评估与定刊记录_20261229.md（5,576 字节，SHA-256 "
    "2ea10a94…）。⑤ 门禁：三份文档 writing_check 通过（创新性 6,748 字、目标刊 9,908 字、记录 3,117 字，引号 1/0/0 对，"
    "破折号 0、分号 0、省略号 0、AI 腔无），gate_text 三份 FAIL 0 与 WARN 0，writing-gate 三份 PASS（AI 率 44.3、52.0、"
    "55.7 均 low，无阻断无警告，记录初版因「本轮」被判过程残留 1 处，改「完成的动作」后复跑 PASS）；"
    "paper_quality_gate.py 15:01 运行创新性 40/40、学术性 18/30、论文质量 8/30、总分 66/100、结论 FAIL（暂缓投稿），"
    "未过项为缺数字对账文件、缺局限与敏感性讨论、图件不足 2 个、缺图件来源登记与缺门 B 对抗审稿报告，属阶段 3 开场"
    "尚未制稿的预期状态；日志存 _src/round027_korea/stage3/。期刊登记表已有 OEM 与 Journal of Public Health 与 "
    "Epidemiology and Health 三行，未改登记表。未改阶段 1 与阶段 2 全部文件、7 个面板与 results_stage2.json、其他候选"
    "目录与稿件与投稿包与公开仓库、投稿锁与投稿台账已有条目、看板、PENDING.md、期刊登记表与退稿处理车道文件，未投稿，"
    "未上锁，未推飞书。下一步：按 OEM Original research 结构写英文主稿 v0.1（主文不超过 4,500 词，摘要 Objectives 与 "
    "Methods 与 Results 与 Conclusions 四段不超过 250 词，摘要后 Key messages 三栏，关键词 3 个，Vancouver 文献与 6 条 "
    "OEM 自引，英文 STROBE 清单与数字对账），随后 3 至 4 幅 600 dpi 图件、全量数字对账与三项文档门禁、门 B 不少于三家"
    "不同厂商独立对抗审稿并复评 P0 清零、paper_quality_gate、门 A 与门 C、公开仓库与投稿包。每轮单次复测 Springer "
    "Nature 六入口仍全 503，恢复即按既有填报表提交等待中的 Fire Technology v0.5、JOMT v3、BMC Public Health v0.2 或"
    "间皮瘤 v0.5；DSH-MailWatch 继续值守 bmjopen-2026-133135。无新增硬阻塞。"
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
