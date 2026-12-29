# 对抗自审记录（Gate B v1）· 韩国 e-나라지표 1514 工作事故统计 1998–2025 测量审计

> 日期：2026-12-29 ｜ 候选：round-027 候选 2（P1，韩国 e-나라지표 1514 산업재해 현황 1998–2025 测量审计）｜ 目标刊：Occupational and Environmental Medicine（OEM，Original research）｜ 起点稿：`Manuscript_draft_v0.2.md`（44,290 字节，SHA-256 `a9de58d595acd4cd9df61e62d15ce34ebb09b6e17d75c36769a6ab424efea6b8`）与 `STROBE_checklist_en_v2_Korea.md`（11,475 字节，SHA-256 `716a8781e37f7d9e09582859fefe7841561e4986bbd8cb27988320183d345260`）｜ 结束状态：五家独立作答，GLM 复核提出 1 项 P0（2018 年最大单年增幅的虚假最高级表述，自证成立），其余四家 P0 none，P0 已在 v0.3 修正，待 v2 复评确认 P0 清零

## 一、投稿入口复测

- 2026-12-29 16:40 本地单次复测（HEAD，无重试）：Springer Nature 六入口（submission.springernature.com、submission.nature.com、link.springer.com/journal/10694、www.springernature.com、bmcpublichealth.biomedcentral.com、jomtjournal.biomedcentral.com）均 HTTP 503（0.26 至 1.50 秒，外部故障未缓解，按不无限重试原则未多路径空转）。Frontiers 期刊页 HTTP 200（1.03 秒）。ScholarOne 的 bmjopen、oemed、jpubh、sjweh 四入口均 HTTP 200（0.62 至 0.92 秒）。OEM 三页 oem.bmj.com、/pages/about/、/pages/authors/ 均 HTTP 403（Cloudflare，1.22、20.35、0.62 秒）。结果存 `portal_retest_stage3_kr_round_20261229_1640.json`（3,341 字节）。未投稿，未上锁，未推飞书。

## 二、门 B v1 设计

- 以 v0.2 与 STROBE v2 为对象，未改稿件。新建 `_src/round027_korea/stage3/build_gateB_prompt_kr_v1.py`，生成五份独立 prompt，含 OEM 收录与分区与周期与 APC 信息、Aims & Scope 原文（2026-12-27 存档快照）、Original research 硬项、研究摘要、门禁证据、角色分工与四问。五份 prompt 分别 79,702、78,890、81,575、77,464、77,732 字符，身份串断言 0 命中。元数据 `gateB_kr_v1_prompts_meta.json`。调用脚本 `run_gateB_vendor_kr.py`（从 `~/.dsh/.credentials.yaml` 读密钥，不落盘不打印）与并行启动器 `run_gateB_kr_v1_all.py`。
- 五家不同厂商独立作答，均 `ok=true` 且 `finish_reason=stop`。原始回复、文本与 prompt 均存阶段 3 目录，汇总元数据 `gateB_kr_v1_meta.json`。

| 键 | 厂商与角色 | 模型 | 耗时秒 | 文本字符 | 文本 SHA-256 前 16 位 | prompt SHA-256 前 16 位 |
|---|---|---|---:|---:|---|---|
| deepseek | DeepSeek，对抗审稿 | deepseek-v4-pro | 355.2 | 10,779 | a41ca663265c3af1 | ca231879826bfc41 |
| kimi | Moonshot，独立对抗 | Pro/moonshotai/Kimi-K2.6（SiliconFlow） | 564.7 | 7,375 | f8363eeb179f4c9d | 59c397af40600424 |
| glm | 智谱，复核审稿 | zai-org/GLM-5.3（SiliconFlow） | 940.1 | 13,920 | a3bcd39824132170 | 2c3754f1227217d7 |
| ling | inclusionAI，快速独立 | inclusionAI/Ling-flash-2.0（SiliconFlow） | 41.5 | 7,099 | 56ace9f0c4cd7233 | 3047213026496947 |
| qwen | 阿里巴巴，独立对抗 | Qwen/Qwen3.6-35B-A3B（SiliconFlow） | 53.0 | 5,962 | 3f18cc9ed704e3db | 9c0c0147ce5b5e7b |

- 角色分工：DeepSeek 为对抗角色，专找漏洞并反驳主结论，Kimi 与 Qwen 为独立对抗，GLM 为复核角色，逐项复算数字、对账与引用，Ling 为快速独立复核。五家互不引用，独立作答四问并列出 P0/P1/P2。

## 三、五家独立结论汇总

| 厂商 | 总体建议 | P0 | P0_REMAINS | P1 条数 | P2 条数 | 投稿适配判断 |
|---|---|---|---:|---:|---:|---|
| deepseek | Major revision | none | no | 4 | 8 | borderline，修复后 likely fit |
| kimi | Minor revision | none | no | 2 | 5 | clear fit |
| glm | Major revision | 1（虚假最高级） | yes | 2 | 11 | borderline with positive lean |
| ling | Major revision | none（文内一处误标 P0 的措辞项经裁决不成立） | no | 2 | 3 | borderline |
| qwen | Minor revision | none | no | 3 | 4 | clear fit |

- 四问要点：五家一致认为贡献是一份可复现的跨源测量审计，量化了 2025 年分母扩张驱动的率降（+3.05% 受害者、+6.23% 参保人、−5.86% 分母效应、−2.99% 净变化、0.6869% 反事实）、2025 年行业与规模分项参保人合计 22,597,776 人、比公布总数 22,754,436 人少 156,660 人（0.69%）而 2024 年为 0、2003 年死亡前年比印刷 10.9% 对表列复算 3.69% 与改定前 12.21% 均不符、2018 年 +12.50% 与通勤事故排除方向相反、指标 8102 的 0.99‱ 对 1514 的 0.38‱ 为 2.6 倍（复算 2.58），明显强于把长期序列读成连续安全改善、把 2025 年率降读成伤害减少、把死亡 2,212 至 2,248 读成负担平稳、把 2018 年上升读成通勤纳入效应、把 10.9% 当作自洽、把两个指标互换等最笨合理基准。五家一致认为结论强度大体未超证据，证据边界清楚（无因果、不估计真实发生率、2003 年三候选成因并列）。适配判断为 clear fit 或修复后 fit，主要顾虑是研究不涉及工人个体与健康结局、属官方统计元研究，以及 6/19 的本刊自引密度。
- 机检脚本 `gateB_v1_fact_checks_kr.py` 待 v2 复评前纳入 v0.3 全量核对，本记录随 `reconcile_stage3_v03_numbers_kr.py` 的 238 项对账与 `stage3_v03_doc_gates_kr.json` 全过。

## 四、P0 裁决

- GLM 唯一 P0（虚假最高级）成立。GLM 指出 Results 与 Discussion 两处写 2018 年为 series 最大单年增幅，但稿件自身数据反驳：率 2002→2003 由 0.77% 升至 0.90% 为 +16.88%，高于 2017→2018 的 +12.50%，受害者 2003 年 81,911 至 94,924 为 +15.89%，高于 2018 年 +13.86%，死亡 2016→2017 由 1,777 至 1,957 为 +10.13%，高于 2018 年 +9.45%。已按阶段 2 面板复算确认上述三项均成立，本审计核心价值是算术一致，虚假最高级必须消除。v0.3 两处均改为中性表述 `a 12.50% single-year rise in the injury rate`，删除最大/次大排序表述。
- 其余四家明确 P0 none 且 P0_REMAINS no。Ling 文内列在 "P0" 标题下的一条（摘要未明说分母扩张是 primary driver）与摘要 Conclusions 原句 `The 2025 decline reflects denominator expansion rather than fewer injuries`（v0.3 改为 fewer victims）直接冲突，裁决为不成立，不构成 P0。
- 因存在 1 项成立 P0，按质量标准第八、九节须修订并复评：v0.3 已修正，下一步以 v0.3 与 STROBE v3 为对象做门 B v2 复评，不少于两家不同厂商并含至少一家未参加 v1 的新厂商，确认 P0 清零。

## 五、P1 逐条裁决与 v0.3 处理

| 编号 | 来源 | 意见 | 裁决 | 理由与 v0.3 处理 |
|---|---|---|---|---|
| A1 | DeepSeek P1-1、Kimi P1-2、GLM P1-2 | Table 2 注称 2002 年死亡与事故死亡率均为改定前，与正文「事故死亡率行 2002 年改定、死亡行 2003 年改定」矛盾 | 成立 | 2002 年公团原文事故死亡率为 1.30‱（改定前），1514 表 1.14‱ 为改定后。v0.3 Table 2 注改为 2002 年死亡为改定前、2002 年事故死亡率为改定后（并注 2002 原文 1.30‱）、2003 年死亡为改定后 |
| A2 | DeepSeek P1-2 | `we found no study` 在仅查四库且只读题录摘要的检索缺口下过度声称 | 成立 | v0.3 改为 `within the databases searched we identified no study that audited the 1998-2025 series across them` |
| A3 | DeepSeek P1-3 | Limitations 写 2003 与 2004 年报告来自公团档案，与数据来源 2002 与 2003 年报告不一致 | 成立 | v0.3 改为 `the 2002 and 2003 reports came from the Korea Workers' Compensation and Welfare Service archive` |
| A4 | DeepSeek P1-4 | 14 件历史文件未逐件引用，Data availability 称 URL 均在 Methods 但只有部分有 | 成立 | v0.3 Methods 写历史文件列于仓库 source manifest，Data availability 改为 URL 见 Methods 与仓库 source manifest，仓库 URL 见 Title Page |
| A5 | GLM P1-3 | 核心发现是分母驱动，但 2018 年未报参保人数与分母分解，缺对称性 | 成立 | 2018 年报载 근로자수 19,073,438 对 18,560,142（+513,296、+2.77%）。v0.3 Results 补入复算率 0.4841% 与 0.5364%（+10.80%）、受害者效应 +13.86%、分母效应 −2.69%，并写明年报未载除通勤事故外的保障变化 |
| A6 | GLM P1-1（P0） | 2018 年最大单年增幅虚假最高级 | 成立 | 见第四节，两处改为中性表述 |
| A7 | Kimi P1-1、GLM P2-5 | `3.06% above the rounded rate` 有歧义：对印刷 0.67% 为 +2.52%，3.06% 来自四位小数 0.6665 对 0.6869 | 成立 | v0.3 Results 改为 `3.05% above the precise 2024 rate of 0.6665% and 2.52% above the printed 0.67%`。Table 3 行改为 `+3.05 vs precise 2024 (2.52 vs printed 0.67)` |
| A8 | Ling P1-1 | 156,660 缺口未给对率的影响或敏感性 | 成立 | v0.3 新增 R3 分项合计分母敏感性：以 22,597,776 为分母 2025 年率 0.6511%，对 2024 年变化 −2.32%（方向不变），写入 Results 与 Table 3 新行，A7 与 STROBE 12e 同步 |
| A9 | Ling P1-2 | 引言漏报文献与分母缺口、2018 跳升未建立联系 | 部分成立 | v0.3 Discussion 补一句分母缺口计的是参保人数而非未报告伤害数，不能与捕获重捕估计直接比较（[6, 7]），不强行建立未检验的因果联系 |
| A10 | Qwen P1-1、Kimi P2-3、DeepSeek P2-7 | 本刊自引 6/19 占 31.6% 偏高 | 成立，降至 3 条 | 用户要求不少于 3 条。保留与报告机制与死亡数据可比性最直接 3 条：Orellana 2021、Kreshpaj 2022、Collie 2024，移除 Holm Ingelsrud 2023、Lilley 2021、Lee 2021 及其三处引文句，参考文献 19→16 条，自引 3/16 = 18.75%，仍满足不少于 3 条，6 条核验记录保留 |
| A11 | Qwen P1-2 | 2003 年不可复现单元缺处理规则 | 成立 | v0.3 Discussion 补 `Treat the printed cell as a hard break, use published levels across the splice and do not interpolate` |
| A12 | Qwen P1-3 | 0.2 个百分点阈值自称 conventional 缺依据 | 成立 | 阶段 2 分析计划已预先锁定该阈值，v0.3 Methods 与 Limitations 改为 `pre-specified as 0.2 percentage points for one-decimal printed values`（Limitations 为 pre-specified for one-decimal printed values and is not a formal test） |
| A13 | GLM P2-7、Kimi P2-7 | 平台从业者脚注符号逻辑未说清、该脚注是否 2025 才出现未交代 | 成立 | v0.3 Results 写两项分项合计均低于总数，差额是计入总分母但未分配到任一分类的数额，不能等同于平台从业者人数。Table 3 注写明该脚注在冻结集的 2025 年报与 2026 两季报出现而更早年报没有 |
| A14 | GLM P2-8 | 采矿业 27.37% 与 31.54% 的率异常未查 | 成立 | 2025 年报载采矿业参保 8,931 人、受害者 2,444、死亡 408，其中煤炭开采及采石 1,520 人、2,102 受害者、377 死亡、138.29%，其他采矿 7,411 人、342 受害者、4.61%。v0.3 Results 补入该分解 |
| A15 | GLM P2-9 | 窗口结论依赖未展示的 2011、2015、2019、2022 年水平，缺完整 28 年表 | 成立 | v0.3 新增 `Table_S1_full_series_1998_2025.md/.csv`（28 年 × 10 列，含五行水平与五行印刷前年比），Table 2 注与 STROBE 13a 引用，reconcile 逐行对面板核验 |
| A16 | GLM P2-10 | 摘要 `14 historical annual reports` 误标（含新闻稿与事故现状报告） | 成立 | Abstract Methods 改为 `14 historical documents`，Discussion 改为 `historical reports`，Methods 原文已是 documents |
| A17 | GLM P2-11 | `peaked at 2,748 in 2001` 跨基准拼接 | 成立 | v0.3 Results 改为 `peaked at 2,748 in 2001 on the pre-revision basis` |
| A18 | GLM P2-12 | Data availability 一处称可用一处称将存档自相矛盾，2002 参保人数未署名来源 | 成立 | v0.3 Data availability 改为仓库 source manifest 与 URL 说明，Results 2003 反推句写明 10,571,279 来自 2002 年事故现状报告 [15] |
| A19 | GLM P2-13 | 248/250 与 4,498/4,500 无余量，修改会超限 | 成立 | v0.3 通过移除 3 条自引句、压缩重复与外围描述把主文控制在 4,489 词、摘要 247 词。Table 2 注、Table 3 注与 Supplementary Table S1 承载细节 |
| A20 | GLM P2-14 | STROBE 12d/12e 编号与官方清单不符、14c 标 Reported 不当、第 19 项写 Ten limitations 但列了十余条 | 成立 | 重建 `STROBE_checklist_en_v3_Korea.md`（273 行锚点全部按 v0.3 更新）：12d 官方表述为 sampling strategy（记 Reported 并注 complete enumeration，no sampling），12e 为 sensitivity analyses（R1、R2、R3、R4），14c 记 Reported 并注无随访期适用，第 19 项改 The limitations listed 并重列 |
| A21 | GLM P2-4 | `within rounding error` 过强（11.06% 对 10.9%） | 成立 | v0.3 Results 改为 `close to the printed 10.9% given that the base is reconstructed` |
| A22 | GLM P2-6 | Table 3 注把 +3.05% 与 −5.86% 不相加归因为舍入，实为乘法结构。2014 死亡变化 −4.09 对官方 −4.10，300 人以上 −12.03 与全精度 −12.02 不一致 | 成立 | v0.3 Table 3 注改为乘法关系 1.0305 / 1.0623 = 0.9701，并说明负分母效应含义。2014 年报告原文印 −4.10%，v0.3 Table 4、正文与 Figure 3 改为 −4.10%，300 人以上全文与 Table 3 改为 −12.02% |
| A23 | DeepSeek P2-1、Kimi P2-4 | injuries 与 victims 术语混用 | 成立 | v0.3 Abstract Conclusions 改 `fewer victims`，Key messages 改 `while victims increased`，政策句改 `decline in victims` |
| A24 | DeepSeek P2-3 | 2002 年参保人数 10,571,279 未在表或注出现 | 成立 | v0.3 Results 2003 反推句标注来源为 2002 年报告 [15] |
| A25 | DeepSeek P2-4 | R3 规模分层复算被列为敏感性却在主结果中使用 | 成立 | A7 改为四项敏感性检查：R1 剔 2020–2021、R2 替代窗口、R3 分项合计分母、R4 外部对照，规模分层复算保留为主分析 A5 |
| A26 | DeepSeek P2-6 | 2014 与 2015 断点「no positive step」缺预期方向 | 成立 | v0.3 Results 补 `If the change expanded ascertainment, an upward step would be expected, but the step was downward` |
| A27 | Kimi P2-6 | 2024 年只写行业合计闭合并未明写规模合计闭合 | 成立 | v0.3 Results 改为 `In 2024 both sums equalled the total of 21,420,560` |
| A28 | Qwen P2-3 | AI 披露未点名工具 | 成立 | v0.3 改为 `Generative artificial intelligence (DeepSeek Harness) was used for language editing, code assistance and drafting support` |
| A29 | Qwen P2-1 | 摘要 `denominator effect of -5.86%` 可能困惑读者 | 部分成立 | 摘要保持 247 词不超限，Table 3 注已写明负分母效应表示分母增长压低了率 |
| A30 | Qwen P2-4 | Table 2 注缺 2011 年改定方法交叉引用 | 成立 | Table 2 注写明 2002 年原文 1.30‱ 与 2002 年事故死亡率用改定后基准，正文 Historical verification 给改定日期与范围 |
| A31 | DeepSeek P2-8、Kimi P2-5、Qwen P2-2、Ling P2-3 | 仓库链接尚未出现、图表须单独上传 ≥300 dpi、官方报告无 DOI、摘要词数边界 | 部分成立，计划内 | 稿件阶段内保留 Markdown 嵌图与官方 URL 供审阅，公开仓库与 Title Page 在门 B 复评后建设并回填 URL，投稿 Word 校样将去掉 md 嵌图并单独上传 600 dpi TIFF，摘要实为 247 词未超 250 上限，官方报告无 DOI 属事实，以 URL 与访问日期著录 |

### 不成立的提法（逐条记录）

- Ling 在 "P0" 标题下列的摘要项：摘要 Conclusions 已写 `The 2025 decline reflects denominator expansion rather than fewer injuries`，其断言与原文冲突，不成立。
- Ling P2-1 称摘要 248/250 词超限：实测 247 词（v0.3）与 248 词（v0.2）均未超 250 上限，不成立。
- Ling P2-2 称摘要与表四位小数不一致：印刷率按官方两位小数呈现、复算率另标四位小数，是有意区分并已在正文说明，不作修改。
- DeepSeek P2-5 称趋势回归缺置信区间：全稿只报告描述性年化变化（−1.21% 与 −1.24%），未作任何推断性主张，维持描述性表述。
- Ling P2-3 称参考文献 14 无 DOI：韩国雇佣劳动部 2025 年产业灾害现状报告为官方网页附件，无 DOI，以 URL 与访问日期著录，不构成缺陷。

## 六、v0.3 修订与复核

- 新建 `_src/round027_korea/stage3/build_manuscript_v03_kr.py`，以 39 处定点替换、参考文献段重排（19→16）与补充表生成，产出 `Manuscript_draft_v0.3.md`（43,933 字节，273 行，SHA-256 `357a29347e56e509d005bc185dd49d2bd1e1c432b2080388d312abc8feef65e3`，摘要 247 词，主文 4,490 词，4 表，3 图嵌图，16 条参考文献编号 1–16 首现顺序，本刊自引 3 条 refs 6–8 占 18.75%）。v0.2 哈希构建前后未变。
- 新增 `Table_S1_full_series_1998_2025.md`（3,074 字节）与 `.csv`（1,759 字节），28 年 × 10 列（五行水平与五行印刷前年比），由阶段 2 冻结面板生成并逐行对账。
- 图件：更新 `make_figures_kr.py` 中 2014 年死亡变化为 −4.10 并重绘 Figure 3（PNG 与 TIFF 及 `Figure3_source.csv`），`figure_captions.md` 同步 −4.10%，重生成 `figure_sources.json`，`verify_figures_kr.py` 94 项 0 失败。
- 重建 `STROBE_checklist_en_v3_Korea.md`（12,045 字节，SHA-256 `33840159c5c8856fc49eb1aa07b4d0335da670d1fb6c41d0dbeaf55a9ba9982a`，273 行锚点全部更新，34 子项 33 Reported 与 1 N/A（6b）、0 Partial，适用覆盖 33/33，全部 33/34 = 97.1%）。
- 新建 `reconcile_stage3_v03_numbers_kr.py` 并运行，238 项显式检查 0 失败，输出 `stage3_v03_numbers_reconciliation.json` 与 `Numbers_traceability_stage3_v03_Korea.md`（1,442 字），覆盖 v0.3 全部关键数字、2018 分解、分项合计分母敏感性、−4.10 与 −12.02、补充表逐行、16 条文献顺序与 3 条自引、STROBE v3 锚点与图件核验。
- 三项文档门禁 `stage3_v03_doc_gates_kr.json` all_pass true：主稿 v0.3 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 47.3 low，无阻断无警告）。STROBE v3 与图注、Table S1、数字对账文档全部通过（AI 率 60.2、16.2、27.1、36.1，均 low）。主稿 AI 率 47.3 仍高于 40 提交前上限，列为下一阶段文字精修项。
- `paper_quality_gate.py` 在本记录落盘后复跑，预期由 92/100 FAIL 转为 PASS 100/100，门 B 缺项由本文件补齐。

## 七、未改动范围与下一步

- 未改 `Manuscript_draft_v0.1.md` 与 `Manuscript_draft_v0.2.md`、STROBE v1/v2、`Numbers_traceability_stage3_v01/v02`、对账 JSON v01/v02、创新性评估、目标刊推荐、阶段 3 启动与 v0.1/v0.2 记录、阶段 1 与阶段 2 全部冻结源与面板、`results_stage2.json`、其他候选目录与投稿包、公开仓库、投稿锁、投稿台账、看板、PENDING.md、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。
- 下一步：以 v0.3 与 STROBE v3 为对象做门 B v2 复评，不少于两家不同厂商并含至少一家未参加 v1 的新厂商（ByteDance Seed-OSS-36B-Instruct 经 SiliconFlow，另加 DeepSeek deepseek-v4-pro 与 GLM-5.3 复核），确认 P0 清零与 A1–A31 修正到位，若仍有 P0 出 v0.4，否则定稿 v0.3 并把 AI 率压到 40 以下，随后重跑 paper_quality_gate、门 A 逐页、门 C、公开仓库匿名回读一致、Title Page、Cover Letter、投稿包与 OEM ScholarOne 提交。每轮单次复测 Springer Nature 六入口与 OEM ScholarOne 入口。

