# R-07 第③步 U4 · JAS 结论强度校准与读者含义

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第四单元 U4，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U4 未改）。
> 结论前置：原稿 v0.6 正文（L1 至 L175）无因果化或预防效果声称，无裸用 significant，无 impact、due to、led to、demonstrate、confirm、prove、attributable、driver 等过度声称词。校准集中在 3 处 driven by（L21、L126、L154）与 1 处 reflects（L11），JAS v1 统一为会计表述 accounted for by，并删除 OEM Key messages 框。八条核心主张各配证据位置、关键统计、允许措辞上限与禁用措辞。面向 JAS 应用统计读者量化五条读数规则：同一分子下三种分母口径给出 -2.99%、-2.32%、+2.39%，极差 5.38 个百分点。27 个起点窗口 15 降 2 平 10 升，范围 -27.78% 至 +35.42%。HAC 滞后 3 下五序列趋势区间全部排除零，区间宽为 OLS 的 1.39 至 1.60 倍。132/133（99.25%）前年比一致，唯一异常分离 7.126 个百分点为允许舍入界的 75.9 倍。ILOSTAT 19/27（70.37%）年一致，LFS 覆盖 1999 至 2025 年由 36.67% 升至 78.79%。预写 JAS v1 Conclusions、Implications for statistical practice and official statistics 与摘要结论句三段的数字全部通过白名单核验，禁用词 0 命中。

## 一、数据、判定规则与参数

输入为 v0.6 稿、阶段 2 冻结面板与结果、U1 与 U2 与 U3 的 JSON（哈希逐一核对一致，U4 不改其内容）。结论强度审计对象为 v0.6 正文 L1 至 L175（References 起于 L176），对 20 个词族做正则扫描并逐次命中按语境分类，分类包括否定或边界语境、官方或统计术语、会计分解术语、描述或解释语境、OEM Key messages 框。另核验 15 条边界或非检出表述在位。主张证据阶梯 8 条，读者含义五条，措辞规则七条，预写英文三段。全部计算确定性，无随机种子，无新数据。

## 二、A 原稿结论强度审计（v0.6 正文 L1 至 L175）

**关键词扫描结果**

| 词族 | 命中数 | 语境分类 | 判定 |
|---|---:|---|---|
| cause 族（all-cause 与 causal） | 7 | 5 official_or_technical_term，2 negated_or_boundary | 通过 |
| effect 族 | 10 | 7 accounting_term，3 negated_or_caveated | 通过 |
| driven by | 3 | 1 oem_key_messages，1 principal_findings，1 conclusions | v1 校准点 |
| reflect 族 | 2 | 1 accounting_reading，1 composition_description | 会计读法可统一 |
| because | 7 | 7 definitional_or_data_explanation | 通过 |
| explain 族 | 2 | 1 candidate_explanation，1 negated | 通过 |
| risk | 1 | 1 negated_or_boundary | 通过 |
| prevent 族 | 2 | 1 caution，1 background | 通过 |
| affect 族 | 1 | 1 oem_heading | 通过 |
| impact 族 | 0 | 无命中 | 通过 |
| due to | 0 | 无命中 | 通过 |
| led/leads/leading to | 0 | 无命中 | 通过 |
| determinant 族 | 0 | 无命中 | 通过 |
| prove 族 | 0 | 无命中 | 通过 |
| confirm 族 | 0 | 无命中 | 通过 |
| demonstrate 族 | 0 | 无命中 | 通过 |
| significant 族 | 0 | 无命中 | 通过 |
| attributable/attribution/attribute | 0 | 无命中 | 通过 |
| driver 族 | 0 | 无命中 | 通过 |
| result in / responsible for | 0 | 无命中 | 通过 |

**边界与非检出表述在位核验**

- `cannot estimate true incidence, individual risk or under-reporting`：1 次
- `We do not estimate incidence, test causal effects or generalise beyond the audited products`：1 次
- `does not infer motives or causal effects`：1 次
- `cannot be used as a proxy`：1 次
- `cannot be equated with the number of platform workers`：1 次
- `cannot distinguish among reporting, recognition and true incidence`：1 次
- `is not a formal test`：1 次
- `do not use it for short-term changes, use published levels across the splice and do not interpolate`：1 次
- `cannot be reproduced`：2 次
- `is not comparable with capture-recapture estimates`：1 次
- `cannot explain a rise`：1 次
- `does not state another coverage change`：1 次
- `cannot be adjusted for`：1 次
- `a measurement finding, not a claim about platform employment`：1 次
- `the 2018 jump is not explained by the commuting-accident exclusion`：1 次

**v1 需处理的措辞校准点**

- CP-1 driven by 3 处（L21、L126、L154）在 JAS v1 统一改为 is accounted for by 或 the accounting decomposition assigns，避免把会计分解写成因果机制。L21 所在 OEM Key messages 框整框删除。
- CP-2 L11 reflects denominator expansion rather than fewer victims 在 JAS v1 统一为 is accounted for by denominator expansion while victims increased，与 L154 表述一致。
- CP-3 L23 标题 affect 与 L24 prevention effects 属 OEM Key messages 或提醒语境，JAS v1 删除 Key messages 框。若 Discussion 保留预防表述，用 confound coverage changes with prevention effects 的统计口径写法。
- CP-4 全文无裸用 significant（0 命中），无 causal 肯定句，无 impact、due to、led to、demonstrate、confirm、prove、attributable、driver 等词（各 0 命中）。132/133 一致性的措辞限定为 consistent with rounding，不写 proves accuracy。
- CP-5 all-cause 5 处保留为指标 8102 的官方口径名称，causal effects 2 处保留在否定句内（do not estimate、does not infer）。

**结论**：原稿结论强度总体合规，无因果化或预防效果声称，无裸用 significant 与过度声称动词。3 处 driven by 与 1 处 reflects 统一为会计表述，删除 OEM Key messages 框，保留否定句中的 causal 与官方术语 all-cause。

## 三、B 主张—证据阶梯（8 条）

| 编号 | 核心主张 | 证据（表图结果文件与章节） | 关键统计（效应量、区间、恒等式） | 允许的措辞上限 | 禁用措辞 |
|---|---|---|---|---|---|
| CLAIM-1 | 133 个可复算前年比单元中 132 个与舍入相容，唯一异常为 2003 年死亡前年比印刷 10.9% | v0.6 L78-L82 与 Table 1 表注 L211，stage2_kr_results.json annual_table_structure，upgrade_U1_framework_JAS.json operator_R，upgrade_U3_uncertainty_robustness_JAS.json R5 | 133 可复算，132 一致（最大差 0.05 个百分点，阈值 0.2），1 标记（2003 DEATHS 印刷 10.9% 对水平复算 3.69%，差 7.21 个百分点）。区间 [3.646%, 3.724%] 对 [10.85%, 10.95%]，分离 7.126 个百分点，允许舍入界 0.094 个百分点。计数 52/53 一致，率 80/80 区间相交。阈值 0.04 至 0.50 网格失配 11→1，区间相交同为该单元 | consistent with rounding，the lone discordant cell，cannot be reproduced from the published levels | fabricated，agency error，deliberate，proves accuracy |
| CLAIM-2 | 2024 至 2025 年整体率由分母扩张驱动，受害者增加而率下降 | v0.6 L94-L96 与 Table 2 L213-L235，Figure 2 L243，upgrade_U1_framework_JAS.json operator_D.y2024_2025，upgrade_U3_uncertainty_robustness_JAS.json uncertainty，upgrade_U2_external_benchmark_JAS.json alternative_rates | 受害者 142,771→147,130（+4,359，+3.05%），参保 21,420,560→22,754,436（+1,333,876，+6.23%），率 0.6665%→0.6466%（印刷 0.67→0.65）。分子效应 +3.05%，分母效应 -5.86%，净变化 -2.99%，乘性恒等残差 0。反事实率 0.6869%，印刷率舍入区间 [-4.44%, -1.50%]，盈亏平衡分母 22,074,560 对实际 22,754,436（边际 3.17 个百分点），剔除缺口后 -2.32%。LFS 分母下 +2.39% | is accounted for by，the accounting decomposition assigns，while victims increased，rounding interval | caused by，due to，safety improved，prevented injuries，driven by |
| CLAIM-3 | 2025 年行业与规模分项参保合计均比总括少 156,660（0.6885%），2024 年闭合为 0 | v0.6 L102-L104 与 Table 2 L226-L227，upgrade_U1_framework_JAS.json operator_C，upgrade_U3_uncertainty_robustness_JAS.json R8 | 分项合计 22,597,776 对总括 22,754,436，缺口 156,660（0.6885%），2024 年缺口 0，受害者与死亡两年精确闭合。偏差因子 1/(1-g)=1.0069325，分项率 0.6511%，变化 -2.32%，绝对位移 +0.6725 个百分点。按比例分摊全部率同乘 0.993115 排序不变，极端归单类时其他服务业 -1.16%、制造业 -3.66%、建筑业 -6.26% | closure residual，unallocated in the published breakdown，cannot be equated with platform workers | platform worker count，missing injuries，under-reporting |
| CLAIM-4 | 2014 与 2018 年规则断点的方向与官方机制相反，2015 年方向一致但不能与其他同期变化分离 | v0.6 L110-L114 与 Supplementary Table S3，Figure 3C L247，upgrade_U1_framework_JAS.json operator_B，upgrade_U3_uncertainty_robustness_JAS.json R9 | 2014 率 0.59→0.53（-10.17%），受害者 -1.00%，死亡 -4.10%，方向一致性 -1。2015 率 0.53→0.50（-5.66%），受害者 -0.86%，死亡 -2.16%，一致性 +1。2018 印刷率 +12.50%，计数复算 +10.80%，受害者 +13.86%，死亡 +9.45%，参保 +2.77%，分解为分子 +13.86% 与分母 -2.69%。三年率变化舍入区间 [-11.76, -8.55]、[-7.48, -3.81]、[10.31, 14.74] 均不含零 | opposite direction to the rule as stated，direction-concordance check，unexplained discontinuity | the reform increased injuries，policy caused，the exclusion was ignored，under-reporting rose |
| CLAIM-5 | 指标 8102 全口径死亡率 0.9879 对 1514 事故死亡率 0.3832，精确比值 2.578 等于 1+1,376/872 | v0.6 L118 与 Figure 3A L247，upgrade_U1_framework_JAS.json operator_M，upgrade_U3_uncertainty_robustness_JAS.json rounding_intervals | 同一分母 22,754,436，分子为全部职业死亡 2,248 与事故死亡 872，疾病死亡 1,376。差 0.6047 每万，精确比 2.577982，印刷比 2.605，舍入区间 [2.5584, 2.6533] 同时含精确比与印刷比 | different numerators over a common denominator，ratio，rounding interval | one indicator is wrong，inflated，understates true fatality，caused |
| CLAIM-6 | 1514 指标页更新于 2026-12-08 仍报 Q2 累计值，Q3 累计附件 2026-12-09 发布，叙述落后一个季度 | v0.6 L120 与 Figure 3B L247，kr_quarterly_2026_panel.csv，upgrade_U1_framework_JAS.json operator_L | 页面更新 2026-12-08，Q2 发布 2026-09-16，Q3 发布 2026-12-09，页面早于 Q3 发布 1 天。Q2 率 0.32%、死亡 1,049、疾病 20,419，Q3 率 0.50%、受害者 118,028、死亡 1,564、事故死亡 584、疾病 31,496，率差 +0.18 个百分点，受害者 +42,156，死亡 +515 | vintage mismatch，matched to the latest attachment，release sequence | error，manipulated，concealed，wrong |
| CLAIM-7 | 长期率变化的幅度与方向依赖起点窗口、分母口径与序列相关假设 | v0.6 L86-L90 与 Supplementary Table S4，upgrade_U3_uncertainty_robustness_JAS.json uncertainty 与 R6 与 R7 与 jackknife，upgrade_U2_external_benchmark_JAS.json alternative_rates | 全段 -4.41%，2002-2025 -15.58%，2011-2025 0.00%，2017-2025 +35.42%，2019-2022 +12.07%。27 个起点窗口 RATE 15 降 2 平 10 升（-27.78% 至 +35.42%），2018 后 7 起点 4 升 1 平 2 降。OLS 5/5 区间排除零，HAC 滞后 3 五序列均排除零（宽为 OLS 的 1.39 至 1.60 倍），bootstrap 5/5 排除零。留一年最大偏离 0.65 个百分点。LFS 分母下整体率 +2.39% 对官方 -2.99%，事故死亡率 +4.76% 对 -0.74% | depends on the starting year，the direction reverses under，the interval is wider under HAC，the interval excludes zero under HAC | the series is unreliable，no real decline exists，the official trend is wrong，significant |
| CLAIM-8 | 六算子 R/D/C/B/M/L 可迁移，ILOSTAT 与 LFS 外部基准给出跨源一致性与覆盖边界 | upgrade_U1_framework_JAS.md 第一至八节，upgrade_U2_external_benchmark_JAS.md，upgrade_U2_external_benchmark_JAS.json benchmark1_ilostat_vs_1514 与 benchmark2_lfs_denominator，upgrade_U3_uncertainty_robustness_JAS.md | 恒等式残差小于 1e-12。ILOSTAT 致死率 27 个可比年中 19 年一致（2007-2025），8 年偏离（1999-2006）最大 2.43 每十万（2001 年）。2024 与 2025 年件数 827 与 872 及参保 21,420,560 与 22,754,436 与年报一致。LFS 覆盖由 1999 年 36.67% 升至 2025 年 78.79%（+42.11 个百分点），2024 至 2025 年参保 +6.23% 对就业 +0.65%。24 年率比恒等残差最大 4.44e-16 | consistent with the external series within the rounding tolerance，coverage benchmark，does not validate | validated，proves the method，the official data are wrong |

## 四、C JAS 读者含义量化（五条读数规则 I1 至 I5）

| 编号 | 读数规则 | 量化依据 |
|---|---|---|
| I1 | 报告率变化须同时给出分母口径与分项闭合残差 | 同一分子下三种分母口径得 -2.99%、-2.32%、+2.39%，极差 5.38 个百分点，3 个口径中 1 个为正。事故死亡率三种口径 -0.74%、-0.78%、+4.76%，极差 5.54 个百分点 |
| I2 | 报告长期变化须给出起点窗口分布，不只报单一全段值 | 27 个起点窗口 15 降 2 平 10 升，占 55.6%、7.4%、37.0%，范围 -27.78% 至 +35.42%，极差 63.20 个百分点，2018 后 7 个起点仍 4 升 1 平 2 降 |
| I3 | 报告整段趋势须并列 OLS 与序列相关稳健区间 | OLS 5/5 序列区间排除零，HAC 滞后 3 5/5 排除零，HAC 区间宽为 OLS 的 1.39 至 1.60 倍，RATE 为 1.47 倍。bootstrap 5/5 排除零。留一年最大偏离 0.65 个百分点 |
| I4 | 报告计数差异与舍入差异双口径，并给允许舍入界 | 132/133（99.25%）一致，唯一异常分离 7.126 个百分点为允许界 0.094 的 75.9 倍。2024-2025 率差印刷区间宽 2.9407 个百分点，为点估计绝对值的 98.42%，上限距零仅 1.5038 个百分点。死亡率印刷区间含零而计数复算 -0.74%，指标比区间 [2.5584, 2.6533] 同时含精确比与印刷比 |
| I5 | 跨源基准用于给出容差与覆盖边界，不用于验证单一官方值 | ILOSTAT 27 个可比年 19 年一致（70.37%），8 年偏离最大 2.43 每十万。LFS 覆盖由 36.67% 升至 78.79%（+42.11 个百分点），2024 至 2025 年参保增 6.23% 对就业增 0.65%，覆盖比增 5.54%，超额参保 1,195.2 千人（5.54%），长期死亡率降幅差 23.21 个百分点 |

**I3 序列相关区间宽度明细（年化 % 每年）**

| 序列 | 年化变化 | OLS 95% 区间 | OLS 宽 | HAC 滞后 3 区间 | HAC 宽 | 倍数 | OLS/HAC/bootstrap 排除零 |
|---|---:|---|---:|---|---:|---:|---|
| RATE | -1.21 | -1.83 至 -0.59 | 1.24 | -2.12 至 -0.30 | 1.82 | 1.47 | 是 / 是 / 是 |
| LT300_RATE | -1.85 | -2.39 至 -1.31 | 1.07 | -2.62 至 -1.08 | 1.54 | 1.44 | 是 / 是 / 是 |
| FATAL_RATE_10K | -5.88 | -6.31 至 -5.44 | 0.87 | -6.57 至 -5.18 | 1.39 | 1.60 | 是 / 是 / 是 |
| DEATHS | -0.80 | -1.30 至 -0.30 | 1.01 | -1.50 至 -0.10 | 1.40 | 1.39 | 是 / 是 / 是 |
| DISEASE | +6.99 | +5.24 至 +8.77 | 3.54 | +4.50 至 +9.54 | 5.04 | 1.42 | 是 / 是 / 是 |

- 读法：同一份 28 年序列，OLS、残差块 bootstrap 与允许残差序列相关的 HAC 滞后 3 区间均全部排除零，HAC 区间宽为 OLS 的 1.39 至 1.60 倍。整段单斜率不能代替分段斜率与窗口分布，JAS v1 须并列报告三套区间与窗口数。
- 分母口径的量化含义：同一受害者数与参保总括分母给出 2024 至 2025 年 -2.99%，改用分项合计分母为 -2.32%，改用 LFS 就业分母为 +2.39%，符号翻转只取决于分母定义。事故死亡率在总括精确口径为 -0.74%，印刷口径 -0.78%，LFS 分母为 +4.76%，极差 5.54 个百分点。
- 舍入与精确计数：2024 至 2025 年印刷率区间宽 2.9407 个百分点，为点估计绝对值的 98.42%，上限仍低于零 1.5038 个百分点。事故死亡率印刷区间 [-5.0633%, 0.0000%] 含零，按 872 与 827 件复算 -0.74%。指标 8102 对 1514 比值舍入区间 [2.5584, 2.6533] 同时含精确比 2.577982 与印刷比 2.605。

## 五、D 措辞规则 C1 至 C7（JAS v1 与 STROBE 须遵守）

| 编号 | 名称 | 规则 |
|---|---|---|
| C1 | 会计分解不写因果 | 率变化分解只写 is accounted for by、the accounting decomposition assigns、victim effect 与 denominator effect，不写 caused by、due to、driven by。 |
| C2 | 份额与率需带分母 | 任何率、比、份额均写清分子、分母与口径，无就业分母不写风险，跨指标比较须写闭合同一分母。 |
| C3 | 按精度报区间 | 印刷值只给舍入区间，计数给整数精确值，两种情况并列报告，区间含零时写明不能排除零变化。 |
| C4 | 序列相关并列三套区间 | 整段趋势同时报 OLS、HAC 滞后 3 与残差块 bootstrap 区间，并写明窗口与断点分布，不以单一斜率概括 28 年序列。 |
| C5 | 断点写方向核对不写处理效应 | 规则变化前后只写方向一致性检验与描述性异常，不估计规则处理效应，不把方向一致写成规则有效。 |
| C6 | 缺口不分配群体 | 闭合残差只写未分配余额，不能等同于平台从业者人数，不能当作漏报伤害，极端分摊情景只作数学上界。 |
| C7 | 不用裸用 significant | 不用 significant 一词，比较差幅写相对允许舍入界、区间是否含零与阈值网格范围，不写显著或不显著。 |

## 六、E JAS v1 预写英文段落（数字白名单核验）

**Conclusions 预写段（176 词）**

> The 1998-2025 Korean work accident series is arithmetically consistent in 132 of 133 recomputable year-on-year cells, and the single discordant cell, the 2003 death change printed as 10.9%, cannot be reproduced from the published levels or the pre-revision reports. In 2024-2025 the published injury rate fell from 0.67% to 0.65% while victims rose 3.05% and the insured denominator rose 6.23%: the accounting decomposition assigns +3.05% to the numerator, -5.86% to the denominator and -2.99% to the net change, and the rounding interval of the printed rates, [-4.44%, -1.50%], lies entirely below zero. The 2025 industry and size tables each sum to 156,660 insured workers (0.69%) below the published total, and the component-sum denominator gives a change of -2.32%. Because the change reverses sign to +2.39% under an employment-based denominator and ranges from -27.78% to +35.42% across starting years, a single published rate change does not by itself describe workplace safety. The audit defines six operators (R, D, C, B, M, L) with explicit identities, rounding intervals and applicability conditions that transfer to other official statistical series.

**Implications for statistical practice and official statistics 预写段（146 词）**

> For statistical practice, the audit shows that a rate change should be reported with its numerator and denominator counts, the rounding interval implied by printed precision, the closure residual between published totals and component sums, and the minimum set of definitional breaks. For official statistics, reconciliation identities and release-vintage checks can be published alongside the series, so that users can reproduce year-on-year changes from adjacent levels, identify components that do not close, and match a narrative page to its latest attachment. The same operators transfer to other administrative series because each operator states the data requirement, the identity, the interval rule and the condition under which it is uninformative, including two-decimal rates for which rounding intervals are wide. The 156,660 insured-worker gap illustrates a reporting requirement rather than an estimate of any group: totals and component sums should be published together, with the unallocated remainder stated.

**摘要结论句预写（45 词，用于不超过 200 词的非结构摘要）**

> The 2025 decline is accounted for by denominator growth while victims increased, the 2025 component sums close 156,660 insured workers below the published total, and a six-operator audit framework with rounding intervals and external benchmarks separates arithmetic consistency from reading choices in the published series.

**核验**：三段数字 token 全部在白名单（白名单 21 个数值串），白名单外 0 个。禁用词正则 19 组全部 0 命中，含 cause 族、due to、led to、impact、risk、prove、confirm、demonstrate、significant、driven by、driver、stable、equivalent、no change occurred、attributable、prevent、caused、resulted in、responsible for。Conclusions 段含 132 of 133、10.9%、-5.86%、-2.99%、[-4.44%, -1.50%]、156,660、-2.32%、+2.39%、-27.78%、+35.42% 与 does not by itself describe workplace safety 句。Implications 段只含 156,660 一个数字，含 reporting requirement 与 unallocated remainder 的限定。摘要结论句只含 2025 与 156,660。三段无作者身份 token。

## 七、F 与 OEM 退稿意见对应的实质增量

**编辑原话**：It was sent out for review and discussed by the editors, but I am sorry to say that we have decided not to publish it. This decision is a result both of the reviewers' comments and of our view of the scientific content and reader interest relative to other contributions. Because of intense competition for space, we can only publish papers that are highest in priority, and this means we must decline over 85% of the contributions we receive, including some interesting work.

**审稿意见核验**：邮件正文与 ScholarOne 决定信两处 Reviewer(s)' Comments to Author 段均为空，无审稿意见原文可引，下表只对应编辑原话。

| 编辑原话 | 含义 | 对应动作 | 增量 |
|---|---|---|---|
| It was sent out for review and discussed by the editors | 编辑确认送外审，未附审稿意见原文（邮件与 ScholarOne 决定信两处 Reviewer(s)' Comments to Author 段均为空） | 根因只按编辑原话记为 reader interest 与 scientific content 判断，不虚构审稿意见。改投按 H 类外审后拒的读者群教训重定位到应用统计方法读者 | U4 结论强度审计与 I1 至 I5 读者含义量化 |
| This decision is a result both of the reviewers' comments and of our view of the scientific content | 科学贡献与证据厚度不足 | U1 六算子框架与恒等式、U2 两项官方外部基准、U3 不确定性区间与五项稳健性、U4 八条主张证据阶梯与 C1 至 C7 措辞规则，把单一国家测量审计提升为可迁移的统计测量审计方法 | U1 76 项加 U2 66 项加 U3 61 项加 U4 55 项 |
| and of our view of the scientific content and reader interest relative to other contributions. Because of intense competition for space, we can only publish papers that are highest in priority, and this means we must decline over 85% of the contributions | 版面竞争超过 85% 退稿，reader priority 不足 | 读者群优先级列为三问比较表首项，首选 JAS 以 methods developed for real-life statistical problems 与 rigorous, clear and accessible papers on methods 为 scope 原文落点，v1 用统计方法与数据质量叙事替代职业医学叙事，并以 I1 至 I5 给出对应用统计读者的可操作读数规则 | 三问定刊记录、JAS scope 逐条对照与 U4 I1 至 I5 |

**累计断言**：U1 76 项、U2 66 项、U3 61 项、U4 55 项，合计 258 项，0 失败。

## 八、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U4_claim_calibration_JAS.py`，输出 `upgrade_U4_claim_calibration_JAS.json` 与本文件 `upgrade_U4_claim_calibration_JAS.md`。
- 输入冻结：Manuscript_draft_v0.6.md（`97e8f5f1…` 未改）、stage2_kr_results.json（`1516cc86…` 未改）、kr_annual_1998_2025_panel.csv（`5411b822…` 未改）、kr_industry_2025_2024_panel.csv（`d92781f5…` 未改）、kr_size_2025_2024_panel.csv（`ce25a235…` 未改）、upgrade_U1_framework_JAS.json（`c472845a…` 未改）、upgrade_U2_external_benchmark_JAS.json（`aad029d8…` 未改）、upgrade_U3_uncertainty_robustness_JAS.json（`c4f3ea43…`，U10 修正后未改）。
- 断言 55 项，通过 55 项，失败 0 项，结论 PASS。全部确定性计算，无随机种子，无新数据。
- 边界：结论强度审计只针对 v0.6 正文，不代替 JAS v1 全文审校。读者含义量化只重述冻结结果，不新增因果主张，不估计真实发生率。预写英文段落为待装配草稿，须在 v1 装配后重跑数字对账、STROBE、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate 与公开仓库匿名回读。未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U5 JAS 本刊自引并入（3 条已核 JAS 文献），随后 U6 创新性重评与 v1 装配。
