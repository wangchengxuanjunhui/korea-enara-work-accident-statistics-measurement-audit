# JAS v1.3 投稿材料第一步：Title Page 与 Cover Letter 制作与核验记录

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

> 日期：2026-12-31 ｜ 对象：退稿处理车道 R-07（阶段3-B-韩国工作事故统计测量审计，Manuscript_en_v1_3_JAS.md）｜ 目标刊：Journal of Applied Statistics（JAS，Taylor & Francis 与 Routledge 出版，SCIE，JCR Q3，中科院 2025 数学 4 区，订阅路线 0 APC）｜ 文章类型：Research Article。
> 依据：质量标准.md 第六节与第九节、2026-12-30 用户令（四）英文 SCI(E) 期刊一律 the sole author 单一作者兼通讯作者、2026-12-30 用户令（五）通讯邮箱只能是 [corresponding-e-mail-redacted]、2026-12-28 与 2026-12-30 用户令（SCI 优先、三问选最优刊后直接投稿、优先无 APC、低门槛 SCI(E) 冲刺）、JAS T&F About 页与 Instructions for Authors 2026-12-30 直读快照中的硬项（非结构摘要不超过 200 词、正文不超过 20 页、关键词不超过 6 个、作者年制文献、单一作者与通讯邮箱、生成式 AI 披露、资助与利益冲突与数据可用性与伦理声明齐备）。
> 新版手册已读（2026-12-30）：第一件事完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、产物与哈希

| 产物 | 规格 | SHA-256 |
|---|---|---|
| `Title_Page_JAS_v1.3_2026-12-31.md` | 42 行，3,519 字节 | `ea54de53c89d6a612c3c4aa7c788409f935d8a3a9a5ceeb01f7c569b3893e46e` |
| `Cover_Letter_JAS_v1.3_2026-12-31.md` | 40 行，8,654 字节 | `1889d535e74e1e6edd599fddf2b45cf126dd193555c9220a80df31d3f53335ad` |
| `Title_Page_JAS_v1.3_2026-12-31.docx` | 37,983 字节，22 段，2 页，430 词 | `605ba74872aaf7bbed2ef53362996b8cff3f6865bc941e62823df3d1872fcc48` |
| `Cover_Letter_JAS_v1.3_2026-12-31.docx` | 40,017 字节，23 段，3 页，1,224 词 | `3db722381698cf1c306d09d1e74284351fd265be1382d6362d5f03b09afc4b51` |

源稿冻结：`Manuscript_en_v1_3_JAS.md`（319 行，54,934 字节，SHA-256 `6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c`）构建前后未变。校验用 PDF 存 `_src/round027_korea/stage3/retreat_r07/Title_Page_JAS_v1.3_check.pdf`（100,114 字节，2 页，SHA-256 `edda7ff60429672832e7c14296a6e897633cfe7427898ebabf60e356f80160ac`）与 `_src/round027_korea/stage3/retreat_r07/Cover_Letter_JAS_v1.3_check.pdf`（109,689 字节，3 页，SHA-256 `d32517ea7a3b8b152b8b3dba97ecc1aeff64c7a9ee15ae8e3de4d8a725bb05e4`）。

## 二、内容要点

**Title Page** 含 Article type（Research Article）、题名（与 v1.3 稿 L1 逐字一致）、Short title（Six measurement operators for auditing official statistics）、6 个关键词（与 v1.3 稿 L7 一致）、单一作者 the sole author（corresponding author）与 ORCID [ORCID-redacted]、单位（School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China）、通讯作者联系方式（E-mail [corresponding-e-mail-redacted]）、字数（main text 5,562 词，分节 Introduction 553、Methods 1,685、Results 2,074、Discussion 1,065、Conclusions 185，abstract 182 词，6 keywords，4 tables，3 figures，20 references，含 3 条 JAS 本刊自引）、CRediT 贡献（单一作者，The author read and approved the final manuscript）、生成式 AI 声明（与主稿 Use of artificial intelligence 声明一致，DeepSeek Harness 经模型 API 与本地脚本环境用于语言编辑、代码协助与起草支持，其他大模型作为独立审阅者，全部数据抽取、计算、文献与解释均对冻结源核验并经确定性脚本验证，作者承担全部责任）、Funding（无）、Competing interests（无）、伦理与 Consent（公开汇总数据，不适用）、Data availability（含公开仓库 URL `the public project repository (URL withheld in this public copy)`）、Code availability、Reporting guideline（STROBE，adapted to aggregate tables）、Acknowledgements（None）、Supplementary material（Supplementary Tables S1-S6 与 STROBE checklist）与 Submission declaration。全文不含 a co-author named in earlier versions、0000-0002-2849-2786、「first author」「second author」、「Occupational and Environmental Medicine」、旧刊名或空白模板标记。

**Cover Letter** 致 JAS 编辑部，日期 31 December 2026，引用 JAS About 页原文三句（the editorial policy is to publish rigorous, clear and accessible papers on methods developed for real-life statistical problems, and which are anticipated to have a broad scientific impact，a forum for communication among statisticians and practitioners for judicious application of statistical principles and innovations of statistical methodology motivated by current and important real-world examples across a wide range of disciplines，papers demonstrating creative development of statistical techniques based on a true challenge in a subject area are strongly encouraged），写明研究空白、四项贡献（六算子测量审计框架 R 与 D 与 C 与 B 与 M 与 L 各含显式恒等式与判定规则与适用条件，280 个出版单元格与相关官方产品的应用，舍入区间与对数线性趋势界不确定性与含两套外部官方基准 ILOSTAT 与 LFS 的九项敏感性分析 R1-R9，五条面向统计实践与官方统计的读数规则）、方法要点（2026-12-29 冻结 indicator 1514 页面与年度表、2025 年度报告、2026 年第二与第三季度累计附件、indicator 8102 页面与 14 件历史文献，2026-12-31 冻结两套 ILOSTAT 序列，六算子逐项说明，舍入区间与盈亏平衡与 OLS 与 Newey-West HAC 与移动块 bootstrap 与留一年刀切，确定性可复算与无个体记录与 STROBE 口径）、主要发现（133 个可复算前年比 132 一致，2003 年死亡前年比印刷 10.9% 对复算 3.69% 对修订前报告 12.21%，分离 7.126 个百分点对允许界 0.0939，2024-2025 率 0.67% 降至 0.65% 而受害者增 3.05% 与参保增 6.23%，分解 +3.05% 与 -5.86% 与 -2.99%，印刷率变化舍入区间 [-4.44%, -1.50%]，2025 年行业与规模分项均低于总括 156,660 即 0.69%，分项分母变化 -2.32%，ILOSTAT 19/27 年一致且 2007-2025 全一致，LFS 覆盖率 1999 年 36.67% 升至 2025 年 78.79%，LFS 分母下 2024-2025 变化 +2.39% 对 -2.99%，27 个起点窗口变化 -27.78% 至 +35.42%，HAC 五序列区间全部排除零，描述性研究与不作因果推断）、3 条 JAS 本刊自引（Xu, Li, and Grannis 2022，Diop and Kengne 2024，Yang et al. 2026）、前投 Occupational and Environmental Medicine（稿号 oemed-2026-111700）外审后退稿的披露与改投 JAS 的重写与新增分析、伦理与资助与利益冲突与 CRediT 与 AI 使用声明、数据与代码可用性与公开仓库（accessed 31 December 2026）与补充材料 S1-S6 与 STROBE、稿件文件匿名化与单独 Title Page、字数与图表文献计数（5,562 词、182 词摘要、6 关键词、4 表、3 图、20 文献、3 条 JAS 自引）与不推荐审稿人，署名单一作者兼通讯作者 the sole author 与通讯邮箱 [corresponding-e-mail-redacted]。Cover Letter 全部数字 token 可回溯 v1.3 稿或投稿自身计数（日期、地址与稿号按规则排除后 0 越界）。

## 三、核验结果

1. 构建与断言：`_src/round027_korea/stage3/retreat_r07/build_titlepage_coverletter_JAS_v1_3.py` 102 项断言 0 失败（两份 Markdown 与 DOCX 关键串、单一作者与署名、通讯邮箱与 ORCID、字数与分节合计与稿件复算一致、20 条文献含 3 条 JAS 自引、4 表 3 图、仓库 URL、先前投稿披露 oemed-2026-111700 唯一命中、所有 Markdown 段落均进入 DOCX、Cover Letter 数字 token 全部可回查 v1.3 稿或投稿自身计数、源稿与两份 Markdown 构建前后哈希不变），元数据 `_src/round027_korea/stage3/retreat_r07/titlepage_coverletter_JAS_v1.3_meta.json`。
2. writing_check：Title Page 通过（字数 3,068，引号 0，破折号 0，分号 0，AI 腔无），Cover Letter 通过（字数 7,412，破折号 0，分号 0，AI 腔无），日志 `_src/round027_korea/stage3/retreat_r07/logs/U20_writing_check_tp_md.txt` 与 `U20_writing_check_cl_md.txt`。
3. gate_text：两份 Markdown 与两份 DOCX 均 FAIL 0 / WARN 0，结论可交付，日志 `logs/U20_gate_text_tp_md.txt`、`U20_gate_text_tp_docx.txt`、`U20_gate_text_cl_md.txt`、`U20_gate_text_cl_docx.txt`。
4. writing-gate：Title Page Markdown 与 DOCX 均 PASS（AI 率 25.4 与 11.2 low），Cover Letter Markdown 与 DOCX 均 PASS（AI 率 8.5 与 8.3 low），防御性命中 0，AI 腔命中 0，无阻断项无警告项，日志 `logs/U20_writing_gate_*.txt`。
5. 通讯邮箱硬门槛：`check_correspondence_email.py` 对阶段 3 目录 PASS（7 个文件含通讯邮箱 [corresponding-e-mail-redacted] 明示记录，未发现通讯语境的非指定邮箱），日志 `logs/U20_check_correspondence_email.txt`。
6. 质量门禁与版式目检：`paper_quality_gate.py` PASS 100/100（2026-12-31 05:21，创新性 40 与学术性 30 与论文质量 30，日志 `logs/U20_paper_quality_gate.txt`）。Word 导出 PDF 分别 2 页与 3 页，页脚 Page X of Y 正常，首版 Cover Letter 因长段落整体换页出现第 1 页半页空白，构建脚本把正文段落改为可自然分页后重建为 3 页，110 dpi 全部 5 页渲染为三张拼版图并 read_image 逐一目检，无溢出、乱码、断页或跨页孤行问题，渲染脚本 `_src/round027_korea/stage3/retreat_r07/render_titlecover_JAS_v1_3.py`，图片在 `_src/round027_korea/stage3/retreat_r07/titlecover_pages_jas_v1_3/`。

7. 独立校验：`_src/round027_korea/stage3/retreat_r07/verify_r07_step3_u20_20261231.py` 26 项断言 0 失败 PASS，核对两份 Markdown 与两份 DOCX 与两份 PDF 的字节数与 SHA-256、102 项构建元数据、主稿 6640bd32… 与 v1.2 与 v1.1 与 v1 与 v0.6 未变、STROBE v1.3 与补充表 v1.3 与门 A v1.3 校样未变、门禁日志与版式目检记录、论证链自检.md 与 AI使用记录.md 的更新结果、退稿处理任务池与退稿处理车道进度的 U20 条目与 R-01 首位与 R-07 未完成状态，结果存 `_src/round027_korea/stage3/retreat_r07/verify_r07_step3_u20_20261231_result.json`。

## 四、边界与下一步

未改 `Manuscript_en_v1_3_JAS.md`（6640bd32… 未变）、`Manuscript_en_v1.2_JAS.md`、`Manuscript_en_v1.1_JAS.md`、`Manuscript_en_v1_JAS.md`、`Manuscript_draft_v0.6.md`、STROBE v1.3、数字对账 v1 至 v1.3、门 A v1 至 v1.3 校样、门 B v1.1 与 v1.2 记录、门 C 记录、Supplementary Tables S1 至 S6、创新性评估、目标刊推荐、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建投稿包，未投稿未上锁，R-07 保持未完成。

下一步组装 `投稿包_JAS_v1.3`（匿名主稿 DOCX、Title Page DOCX、Cover Letter DOCX、Supplementary Tables S1 至 S6、STROBE checklist、Figure 1 至 Figure 3 600 dpi 图件、UPLOAD_MANIFEST.json），写阶段 6 投稿就绪检查记录（Aims & Scope 逐条对应、Author Guidelines 逐条核对表、退稿风险自查 10 项与读者群优先级补问、论证链自检.md 与 AI使用记录.md 归档与 AI 披露核对、20 页门槛官方模板口径如实记录）与投稿系统填报信息表，重跑终检并同步公开仓库匿名回读，随后按 JAS 投稿流程提交，拿到稿号立即上锁、记投稿台账、追加进度并同步看板。
