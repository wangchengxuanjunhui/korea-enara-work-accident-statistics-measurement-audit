# R-07 第③步 U5 · JAS 本刊自引并入与参考文献适配

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第五单元 U5，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U5 未改）。
> 结论前置：3 条 JAS 本刊自引 Xu 2022（记录链接）、Diop 与 Kengne 2024（整数值时间序列变点）、Yang 等 2026（易错计数推断）经 Crossref 与 PubMed 元数据复核，cite_batch 3/3 ok，retraction_watch 3 条 0 changed，retraction_check 3/3 clear，按 JAS 作者年制在 5 个改写块（Introduction 新增 1 段、Methods 新增 1 段并追加 1 句、Discussion 新增 1 段并追加 1 句）实质并入，首现顺序 Xu 2022 -> Diop and Kengne 2024 -> Yang et al. 2026，自引计数 3 条达到不少于 3 条门槛，新增 394 词，全部数字在白名单内，禁用词 0 命中，v0.6 的 16 条文献无重复且不含 JAS 论文。

## 一、方法与口径

输入为 v0.6 稿（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c5…`）、目标刊推荐_改投_JAS_20261231.md（41806 字节、SHA-256 `f5e0e00a6abfdde5…`）与 upgrade_U4_claim_calibration_JAS.json（55 项断言）。只读输入，不改 v0.6 稿、原始数据、阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。
3 条 JAS 本刊自引的元数据于 2026-12-31 复核：paper_get 与 Crossref works API 直读，Xu 2022 与 Diop 与 Kengne 2024 另经 PubMed 与 Europe PMC 索引，Yang 等 2026 仅有 Crossref 记录而无摘要字段，摘要证据取自同文 arXiv 预印本 2506.20596 HTML（2026-12-31 经 paper_read 读取）。cite_batch 3/3 ok，retraction_watch 3 条 0 changed，retraction_check 3/3 clear。clear 只表示 Crossref 无已登记撤稿或更正通知，不等同有效性证明。
JAS 已发表论文使用作者年制参考文献，v0.6 使用 Vancouver 编号制，升级稿 v1 将全稿统一转为作者年制并同步正文引用。U5 锁定 3 条 JAS 自引的作者年制条目与首现次序，编号制条目另列供核对。

## 二、A 3 条 JAS 本刊自引元数据复核

| 序号 | 作者年制条目 | 卷期页 | DOI | PMID | 核验 |
|---|---|---|---|---|---|
| 1 | Xu, H., Li, X., and Grannis, S. (2022). A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage. Journal of Applied Statistics | 49(11), 2789-2804 | 10.1080/02664763.2021.1922615 | 35909667 | paper_get ok，Crossref ok，cite_batch ok，retraction_check clear，retraction_watch unchanged |
| 2 | Diop, M. L., and Kengne, W. (2024). Epidemic change-point detection in general integer-valued time series. Journal of Applied Statistics | 51(6), 1131-1150 | 10.1080/02664763.2023.2179567 | 38628444 | paper_get ok，Crossref ok，cite_batch ok，retraction_check clear，retraction_watch unchanged |
| 3 | Yang, Y., Vu, C., Potgieter, C. J., Wang, X., and Kamata, A. (2026). Inference for error-prone count data: estimation under a binomial convolution framework. Journal of Applied Statistics | Online first, 1-22 | 10.1080/02664763.2026.2646574 | 无 | paper_get ok，Crossref ok，cite_batch ok，retraction_check clear，retraction_watch unchanged |

**摘要证据引文核验（逐条为存储摘要子串，大小写与连字符规范化后比对）**

- Xu 2022：3 条引文全部命中。paper_get 返回摘要（Europe PMC 与 OpenAlex 索引，PMC9336505 开放获取）。
- Diop 2024：3 条引文全部命中。paper_get 返回摘要（Europe PMC 与 OpenAlex 索引，PMC11018010 开放获取）。
- Yang 2026：4 条引文全部命中。Crossref 未存摘要，摘要取自同文 arXiv 预印本 2506.20596 HTML（2026-12-31 paper_read 读取）。

## 三、B 首现顺序与正文位置设计

| 块 | 章节与位置 | 方式 | 引用 JAS 自引 | 首现 |
|---|---|---|---|---|
| I-P5_new | Introduction · 新增第 5 段（接 v0.6 L32 之后、L34 之前） | insert_after | Xu et al., 2022、Diop and Kengne, 2024、Yang et al., 2026 | 首次 |
| M-A1 | Methods · Audit procedures A1 段末追加 1 句（v0.6 L54） | append_to_paragraph | Xu et al., 2022 | 重复 |
| M-B | Methods · Audit procedures 新增 1 段（接 v0.6 L66 之后、Historical verification 小节之前） | insert_after | Diop and Kengne, 2024 | 重复 |
| D-P4_new | Discussion · Relation to previous work 新增 1 段（接 v0.6 L132 之后，讨论末节之前） | insert_after | Xu et al., 2022、Diop and Kengne, 2024、Yang et al., 2026 | 重复 |
| D-Lim | Discussion · 讨论末节段末追加 1 句（v0.6 L150） | append_to_paragraph | Yang et al., 2026 | 重复 |

首现顺序在改写块内按阅读顺序扫描为 Xu et al., 2022 -> Diop and Kengne, 2024 -> Yang et al., 2026，三条均在 Introduction 与 Discussion 重复出现，引用形式与 JAS 作者年制一致。每条引用至少出现 2 次（实质复用）。

## 四、C 5 个改写块的英文新增句

**I-P5_new · Introduction · 新增第 5 段（接 v0.6 L32 之后、L34 之前）（新增 146 词）**

> Three statistical literatures inform how such a series is read. Probabilistic record linkage scores agreement across files and adjusts match weights for the frequency of field values when error rates are unknown (Xu et al., 2022), which is analogous to checking that one year's value agrees across a webpage, a quarterly attachment, an annual report and a second indicator. Change-point tests for integer-valued time series formalise shifts in the conditional mean under a specified model (Diop and Kengne, 2024), whereas the present audit compares the sign of a year-before and year-after change with the direction implied by each documented rule change. Models for error-prone count data express observed counts as over- or under-counted versions of latent counts under assumed accuracy rates (Yang et al., 2026), and because the audited tables provide no accuracy rates, the audit reports arithmetic and rounding bounds instead of estimating reporting error.

**M-A1 · Methods · Audit procedures A1 段末追加 1 句（v0.6 L54）（新增 31 词）**

> 锚点原文：A1 parsed the table cell by cell, counted numeric cells, blanks and printed year-on-year values, and recomputed each printed change from adjacent levels with a threshold pre-specified as 0.2 percentage points.

> 追加句：Each cross-source comparison is a deterministic reconciliation of named cells that should agree by definition, with no match weights of the kind used in probabilistic record linkage (Xu et al., 2022).

**M-B · Methods · Audit procedures 新增 1 段（接 v0.6 L66 之后、Historical verification 小节之前）（新增 54 词）**

> Break checks compare the sign of the year-before and year-after change with the direction expected from each documented rule change. This sign concordance is a deterministic check on published levels and does not estimate a model-based change-point or its date, which would require a specified model for the integer-valued series (Diop and Kengne, 2024).

**D-P4_new · Discussion · Relation to previous work 新增 1 段（接 v0.6 L132 之后，讨论末节之前）（新增 138 词）**

> Three statistical methods clarify the boundary between this audit and model-based inference. Record linkage evaluates agreement across files under probabilistic models when identifiers are noisy (Xu et al., 2022), whereas the cells compared here are named and should agree by definition, so a discrepancy is a reporting or vintage issue. Change-point tests for integer-valued time series estimate break dates and evaluate shifts in the conditional mean under a specified model (Diop and Kengne, 2024), while with 28 annual observations, several documented rule changes and no individual data, the audit restricts itself to sign concordance at the documented dates. Count measurement-error models require accuracy parameters such as sensitivity and specificity (Yang et al., 2026), which the aggregate tables do not provide, so the 156,660 insured-worker gap and the 2003 discordant cell are reported as arithmetic findings with rounding bounds.

**D-Lim · Discussion · 讨论末节段末追加 1 句（v0.6 L150）（新增 25 词）**

> 锚点原文：This study audits aggregate tables and cannot estimate true incidence, individual risk or under-reporting. It lacks individual data, working hours, exposure, age and sex, so composition changes cannot be adjusted for. The historical report set is incomplete: the 1514 attachment list begins in 2007, the 2002 and 2003 reports came from the Korea Workers' Compensation and Welfare Service archive, the 2017 file is a press release with a table image, and the 2013-2014 comparison came from the 2014 report. The 0.2 percentage point threshold was pre-specified for one-decimal printed values and is not a formal test. Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched. Quarterly values are cumulative. The audit does not infer motives or causal effects.

> 追加句：Because no validation data or accuracy parameters accompany the tables, misclassification cannot be modelled (Yang et al., 2026), and the audit provides no corrected counts.

新增句数字共 6 个不同 token，全部在白名单（156,660、2003、2022、2024、2026、28），白名单外 0 个。禁用词与 not-but 对仗正则 15 组全部 0 命中。新增句只引用 3 条 JAS 本刊自引，无第四条新文献。

## 五、D 实质并入清单

| 文献 | 具体发现 | 摘要引文 | 论证挂接 | 删去后的损失 |
|---|---|---|---|---|
| Xu 2022 | 概率记录链接在字段值频率上调整匹配权重，不依赖先验错误率或训练数据，真实应用与模拟中性能相当于或优于未调整方法 | Matching weights are adjusted based on frequency distributions of the agreed field values among matches and non-matches / Through a real-world application and simulation, our method is found to produce comparable or better performance than the unadjusted method. | Introduction 定位段说明跨源核对与概率记录链接的类比，Methods A1 说明本文逐格核对为确定性对账且不设匹配权重，Discussion 关系段区分命名单元格核对与概率匹配，支撑跨源差异归为报告或版本问题 | 跨源核对与记录链接方法的分界，Methods 与 Discussion 各少一处方法定位 |
| Diop and Kengne 2024 | 对一般整数值时间序列在条件分布未知时用 Poisson 拟极大似然构造流行病式变点检验统计量，原假设下收敛到布朗桥增量分布，备择下发散且功效一致 | We consider an epidemic change-point detection and propose a test statistic based on the QMLE of the parameter. / The test statistic diverges to infinity under the epidemic alternative, which establishes that the proposed procedure is consistent in power. | Introduction 与 Methods B 段把断点方向核对定位为已记录规则日期上的符号一致性确定性检查，Discussion 关系段说明 28 个年度观测与多个规则变更不支持模型化断点日期估计 | 断点方向算子与整数值时间序列变点检验文献的区分，B 算子的方法定位变弱 |
| Yang et al. 2026 | 有界离散计数的测量误差用二项卷积框架建模，允许过度计数与计数不足并存，区分真阳性率与真阴性率并保持计数有界性 | we propose a binomial convolution framework that extends binary misclassification models to settings where only the aggregate number of correct responses is observed / errors may involve both overcounting and undercounting the number of events / The model accommodates distinct true positive and true negative accuracy rates and preserves the bounded nature of the data. | Introduction 定位段说明误差模型需要准确率参数，Discussion 关系段与讨论末节把 156,660 缺口与 2003 异常单元定位为带舍入界的算术发现，并说明无准确率参数时不产生校正计数 | 报告误差建模参数与算术界之区分的依据，讨论末节对为何不估计误分类的说明变弱 |

## 六、E JAS 作者年制参考文献条目（按正文首现顺序）

1. Xu, H., Li, X., and Grannis, S. (2022). A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage. Journal of Applied Statistics, 49(11), 2789-2804. https://doi.org/10.1080/02664763.2021.1922615
2. Diop, M. L., and Kengne, W. (2024). Epidemic change-point detection in general integer-valued time series. Journal of Applied Statistics, 51(6), 1131-1150. https://doi.org/10.1080/02664763.2023.2179567
3. Yang, Y., Vu, C., Potgieter, C. J., Wang, X., and Kamata, A. (2026). Inference for error-prone count data: estimation under a binomial convolution framework. Journal of Applied Statistics, Online first, 1-22. https://doi.org/10.1080/02664763.2026.2646574

**NLM 编号制条目（供与 v0.6 现有编号制体系核对）**

1. Xu H, Li X, Grannis S. A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage. J Appl Stat. 2022;49(11):2789-2804. doi:10.1080/02664763.2021.1922615.
2. Diop ML, Kengne W. Epidemic change-point detection in general integer-valued time series. J Appl Stat. 2024;51(6):1131-1150. doi:10.1080/02664763.2023.2179567.
3. Yang Y, Vu C, Potgieter CJ, Wang X, Kamata A. Inference for error-prone count data: estimation under a binomial convolution framework. J Appl Stat. 2026;Online first:1-22. doi:10.1080/02664763.2026.2646574.

升级稿 v1 将以作者年制重排全稿 16 条既有参考文献加 3 条 JAS 本刊自引，正文引用一一对应，编号制条目只作交叉核对用。

## 七、F 自引计数与 v0.6 既有文献区分

| 规则项 | 要求 | 现状 | 结论 |
|---|---|---|---|
| 目标刊自身文章数 | 不少于 3 条 | 3 条（Xu 2022、Diop and Kengne 2024、Yang et al. 2026） | 满足 |
| 近 5 年 | 2021 至 2026 | 2022、2024、2026 | 满足 |
| DOI 与注册库核验 | 逐条 | 3/3 cite_batch ok，Crossref 与 paper_get 复核 | 满足 |
| 撤稿核对 | 逐条 | 3/3 clear，retraction_watch 0 changed | 满足 |
| 正文实质引用 | 每条至少 2 处，Introduction 与 Discussion 均有 | 见 B 与 C 表 | 满足 |
| 与 v0.6 既有文献重复 | 0 条 | 16 条既有文献中 JAS 论文 0 条，姓重复 0 条 | 满足 |
| 其他刊自引 | 不计数 | JOSE 4 条与 ICSP 4 条不计入 JAS 自引 | 已区分 |

## 八、G 字数预算

| 项 | 词数 |
|---|---:|
| v0.6 摘要（Abstract 至 Key messages 前） | 254 |
| v0.6 正文（Introduction 至 Conclusions） | 3469 |
| U5 新增句 | 394 |
| 并入后正文合计 | 3863 |

JAS 官方未设固定字数上限，正文不超过 20 页。改投建议区间约 6,000 至 8,000 词用于 v1 装配，U1 至 U4 的方法框架、外部基准、不确定性与含义增量另计。U5 只并入自引句，不做压缩，v1 装配时统一控制在 20 页内。

## 九、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U5_selfcitations_JAS.py`，输出 `upgrade_U5_selfcitations_JAS.json` 与本文件。
- 输入冻结：Manuscript_draft_v0.6.md（`97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696` 未改）、目标刊推荐_改投_JAS_20261231.md（`f5e0e00a6abfdde5…`）、upgrade_U4_claim_calibration_JAS.json（`d021ef1810f4cc33…`）。
- 断言 101 项，通过 101 项，失败 0 项，结论 PASS。全部确定性计算，无随机种子，无新数据。
- 边界：U5 只完成 JAS 本刊自引元数据复核、位置设计、英文新增句与参考文献适配，不改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。英文新增句为待装配草稿，须在 JAS v1 装配后重跑数字对账、STROBE、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate 与公开仓库匿名回读。
- 下一步：U6 创新性重评（目标不低于 36/40）与 JAS 英文升级稿 v1 装配。
