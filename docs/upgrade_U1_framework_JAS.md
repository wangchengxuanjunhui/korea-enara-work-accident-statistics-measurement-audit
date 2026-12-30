# R-07 第③步 U1 · JAS 测量审计方法框架形式化与基准复算

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第一单元 U1，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线为 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U1 未改）。
> 结论前置：把原稿 A1 至 A7 审计程序提炼为可迁移的六算子测量审计框架 R/D/C/B/M/L，用区间算术与精确恒等式复核 133 个可复算前年比单元、2024 至 2025 年率变化、分块分母闭合、三处断点方向、两个死亡指标差异与发布时点滞后，全部为确定性计算，独立断言 57 项，失败 0 项。

## 一、六算子框架总表

| 算子 | 名称 | 统计量 | 判定规则 | 韩国 1514 基准结果 |
|---|---|---|---|---|
| R | 舍入区间一致性 rounding consistency | 印刷前年比 p_t 与水平值复算 c_hat_t 之差 d_t，区间分离度 S_t | S_t = 0 一致，S_t > 0 为算术异常 | 133 个可复算单元中 132 个区间相交，1 个异常为 2003 年死亡前年比印刷 10.9% 对复算 3.69%，分离度 7.126 个百分点，允许舍入界 0.094 个百分点 |
| D | 率变化分解 rate decomposition | 分子比 rho_V、分母比 rho_N、率比 rho_r，乘性效应 a_V 与 a_N，对数贡献 L_V 与 L_N 及份额 | 恒等式 (1+a_V)(1+a_N) = rho_r，L_V + L_N = L_r | 2024 至 2025 年率比 0.970121，分子效应 +3.053%，分母效应 -5.862%，净变化 -2.988%，分母对数份额 1.991 |
| C | 分块闭合 coherence | 缺口 G_t^k = N_t - S_t^k，缺口份额 g_t^k | G_t^k = 0 闭合，否则报告分母偏差因子 1/(1-g_t^k) | 2025 年行业与规模两套分项가입자수合计均为 22,597,776，总括 22,754,436，缺口 156,660（0.6885%），2024 年缺口 0，分项分母率 0.6511% 与变化 -2.32% |
| B | 断点方向一致性 break-direction concordance | 断点年台阶 s_t0 = 100(y_t0/y_t0-1 - 1)，方向一致性 kappa = sign(s_t0) 乘 epsilon | kappa = +1 同向，kappa = -1 机制方向异常 | 2014 年 kappa = -1（率 -10.17%），2015 年 kappa = +1（率 -5.66%），2018 年 kappa = -1（印刷率 +12.50%，复算 +10.80%，受害者 +13.86%） |
| M | 指标分歧 metric divergence | 同分母两率之比 R_a/R_b = D_a/D_b = 1 + D_c/D_b | 报告精确计数比、印刷舍入区间与分子口径 | 指标 8102 全口径 0.9879 对 1514 事故口径 0.3832 每万人，比值 2.5780，等于 1 + 1,376/872，印刷比值 2.6 落在舍入区间 [2.558, 2.653] |
| L | 发布时点滞后 release lag | 叙述页更新日与最新附件发布日之差，叙述口径与最新附件口径的期数差 | 报告日期差与期数差，并逐值匹配最新版附件 | 指标页更新 2026-12-08 仍报 2026 Q2 累计值（0.32%、1,049 人、20,419 例），Q3 累计附件 2026-12-09 发布（0.50%、118,028 人、1,564 人、584 人、31,496 例），叙述落后 1 个季度，页更新早于 Q3 附件 1 天 |

A1 至 A7 与六算子的映射：A1 对应 R，A3 对应 D，A4 与 A5 对应 C，A6 对应 M 与 L，A2 的窗口口径保留为描述性背景而非独立算子，A7 的多项稳健性与敏感性由后续 U3 统一扩展。框架不增加新主结果，只把原稿已有的复算写成可迁移的统计定义、判定规则与误差界。

## 二、算子 R：舍入区间一致性与识别精度

设水平序列 x_{t-1} 与 x_t 的公布精度半宽为 δ_{t-1} 与 δ_t（两位小数率为 0.005，整数人数为 0.5），印刷前年比 p_t 的印刷半宽为 h/2 = 0.05 个百分点。水平值复算 c_hat_t = 100(x_t/x_{t-1} - 1)。与舍入水平值相容的真实变化区间为 I_t = [100((x_t-δ_t)/(x_{t-1}+δ_{t-1})-1), 100((x_t+δ_t)/(x_{t-1}-δ_{t-1})-1)]，印刷值允许区间 J_t = [p_t-0.05, p_t+0.05]。区间分离度 S_t = max(0, (p_t-0.05) - sup(I_t), inf(I_t) - (p_t+0.05))。S_t = 0 表示存在一组在舍入误差内的真实水平值可产生该印刷变化，S_t > 0 表示算术不一致。

133 个可复算单元中，53 个为计数序列（死亡与疾病），80 个为率序列（整体率、300 人以下率、事故死亡率）。计数序列 52 个一致，唯一异常为 2003 年死亡前年比：印刷 10.9%，由 2002 年 2,605 与 2003 年 2,701 复算 3.69%，差 7.21 个百分点，相容区间仅 0.078 个百分点宽，分离度 7.126 个百分点，允许舍入界 0.094 个百分点。52 个一致计数单元最大差 0.05 个百分点，最大允许界 0.1178 个百分点。

80 个率序列单元全部区间相交，但两位小数率在低水平上舍入半宽相对较大。率序列允许界中位 1.471 个百分点，最大 2.647 个百分点（0.39 每万人附近）。因此率序列的区间一致是弱检验，真正给出识别精度的是计数。以 2024 至 2025 年整体率为例，印刷率 0.67% 与 0.65% 给出的率变化为 -2.9851%，舍入相容区间 [-4.4444%, -1.5038%] 宽 2.941 个百分点，而按人数与参保人数计算的精确率为 0.666514% 与 0.646599%，变化 -2.9879%，落在区间内。方法含义是审计必须同时报告计数口径的点估计与印刷率的识别区间，不能只用两位小数率判断变化显著性。

## 三、算子 D：率变化的乘性与对数分解

定义 r_t = 100 V_t / N_t，V_t 为受害者数，N_t 为参保人数。令 rho_V = V_t/V_{t-1}，rho_N = N_t/N_{t-1}，rho_r = r_t/r_{t-1} = rho_V/rho_N。乘性效应 a_V = rho_V - 1，a_N = 1/rho_N - 1，满足精确恒等式 (1+a_V)(1+a_N) = rho_r。加性对数分解为 L_V = 100 ln(rho_V)，L_N = -100 ln(rho_N)，L_r = 100 ln(rho_r) = L_V + L_N，份额 s_V = L_V/L_r 与 s_N = L_N/L_r 满足 s_V + s_N = 1。反事实率 r_t^cf = 100 V_t/N_{t-1} = r_{t-1} rho_V，其相对 2024 年精确率的变化等于 a_V。

2024 至 2025 年：V 从 142,771 增至 147,130（+4,359，+3.05%），N 从 21,420,560 增至 22,754,436（+1,333,876，+6.23%）。rho_V = 1.030531，rho_N = 1.062271，rho_r = 0.970121。a_V = +3.0531%，a_N = -5.8620%，净变化 -2.9879%。L_V = +3.0075%，L_N = -6.0409%，L_r = -3.0334%，份额 s_V = -0.9914，s_N = 1.9914。分母贡献抵消分子增长并决定下降方向。反事实率 0.686863%，相对 2024 年精确率 +3.0531%。乘性恒等式残差 0.00e+00，对数恒等式残差 4.44e-15 个百分点。

2017 至 2018 年按 2018 年报参保人数 18,560,142 与 19,073,438 做同一分解：V 从 89,848 增至 102,305，rho_V = 1.138645，rho_N = 1.027656，rho_r = 1.108003。a_V = +13.8645%，a_N = -2.6912%，净变化 +10.8003%，与印刷率 0.48% 至 0.54%（+12.50%）的差来自两位小数舍入。L_V = +12.9839%，L_N = -2.7280%，L_r = +10.2559%。精确率 0.484091% 与 0.536374% 对应复算变化 +10.80%。分解显示 2018 年上升来自分子增长，分母同期增长部分抵消。

## 四、算子 C：分块闭合与分母偏差恒等式

对分类 k，分项合计 S_t^k = sum_j x_{tj}^k，缺口 G_t^k = N_t - S_t^k，缺口份额 g_t^k = G_t^k/N_t。分项率 r_t_tilde = 100 V_t/S_t^k = r_t/(1-g_t^k)。相邻年的变化比满足 (1+Δ_t_tilde)/(1+Δ_t) = (1-g_{t-1}^k)/(1-g_t^k)。当前一年闭合且当年不闭合时，分项率变化被放大 1/(1-g_t^k) 倍，相对偏差因子为 g_t^k/(1-g_t^k)。

韩国 2025 年行业分项与规模分项参保人数合计均为 22,597,776，总括 22,754,436，两套分类缺口均为 156,660，g = 0.6885%。2024 年两套分项合计均等于 21,420,560，缺口 0。受害者与死亡分项两年均精确闭合（2025 年 147,130 与 2,248，2024 年 142,771 与 2,098）。以分项合计为分母的 2025 年率为 0.6511%，相对总括分母率 0.6466% 的比为 1.00693254，精确等于 1/(1-g) = 1.00693254。分项口径变化 -2.3153% 对总括口径 -2.9879%，比值 1.00693254，相对因子偏差 +0.6933%，把变化从 -2.99% 推到 -2.32%，绝对差 +0.6725 个百分点。缺口只存在于分母，不能等同于平台从业者人数，也不能归为漏报伤害。

## 五、算子 B：断点方向一致性

对规则变更年 t0 与受影响结局 y，设规则机制预期方向 epsilon 为 +1（扩大统计范围或纳入）或 -1（排除或收紧），观测台阶 s_t0 = 100(y_t0/y_t0-1 - 1)，方向一致性 kappa = sign(s_t0) 乘 epsilon。kappa = +1 表示观测方向与机制一致，kappa = -1 表示机制方向异常。该算子只做方向核对，不估计规则的处理效应，因为报告行为、执法、认定与真实发生率可同时变化。

| 断点 | 规则与预期方向 | 率变化 | 受害者变化 | 死亡变化 | kappa（率） | 解释边界 |
|---|---|---|---|---|---|---|
| 2014-07-01 | 统计收集方式变更，若扩大认定应向上，epsilon = +1 | -10.17% | -1.00% | -4.10% | -1 | 方向与扩大认定相反，2014 年报与 2015 年报对收集基础描述不同 |
| 2015-01-01 | 死亡定义明确化并排除场外交通、体育、暴力与一年后死亡，epsilon = -1 | -5.66% | -0.86% | -2.16% | +1 | 方向一致，但不能与其他同期变化分离 |
| 2018-01-01 | 通勤事故扩大补偿但从受害者计数排除，epsilon = -1 | 印刷 +12.50%，复算 +10.80% | +13.86% | +9.45% | -1 | 方向与排除相反，年报称各类伤害、规模与地方厅均增，未给归因 |

2018 年按算子 D 分解为分子效应 +13.86% 与分母效应 -2.69%，净 +10.80%。算子 B 识别出两处方向异常（2014 与 2018）与一处方向一致（2015），并把“方向一致不等于规则净效应”写入判定规则。

## 六、算子 M：同一分母下的指标分歧

若两个官方指标使用同一分母 N_t，分子分别为 D_a 与 D_b，且 D_a = D_b + D_c，则 R_a/R_b = D_a/D_b = 1 + D_c/D_b，率差为 10000(D_a-D_b)/N_t。韩国 2025 年指标 8102 全口径死亡率为 2,248/22,754,436 乘 10,000 = 0.987939（印刷 0.99），1514 事故死亡率为 872/22,754,436 乘 10,000 = 0.383222（印刷 0.38）。精确比值 2.577982，等于 1 + 1,376/872 = 1 + 1.577982，率差 0.604717 每万人。印刷值 0.99 与 0.38 的比值 2.605263，两位小数舍入区间 [2.558442, 2.653333] 同时包含精确比与印刷比。该差异是分子口径不同，不是算术错误，两个指标应分别用于全因职业死亡与事故死亡。

## 七、算子 L：发布时点滞后

比较叙述页更新日与最新附件发布日，记录叙述值对应期数与最新附件期数之差。冻结的 1514 指标页更新于 2026-12-08，叙述值 2026 年 6 月末率 0.32%、死亡 1,049 人、疾病 20,419 例，与 2026-09-16 发布的 Q2 累计附件一致。Q3 累计附件于 2026-12-09 发布，数值为率 0.50%、受害者 118,028 人、死亡 1,564 人、事故死亡 584 人、疾病 31,496 例。指标页更新早于 Q3 附件发布 1 天，叙述 vintage 落后最新附件 1 个季度。Q3 较 Q2 率升 0.18 个百分点，受害者增 42,156 人，死亡增 515 人。该算子为版本核对，不把不同 vintage 的差异当作数值错误。

## 八、适用条件与边界

- 适用条件：公布水平值且有明确舍入精度，率有明确定义的分子与分母，至少一套分类同时公布总括与分项，官方文本记录定义断点并给出预期方向，两个以上指标共享分母，叙述页与附件有发布日期。
- 边界一：R 算子对两位小数低水平率只能给宽区间，算术判定的核心证据来自整数计数。边界二：D 是会计恒等式，不识别真实发生率、报告行为或因果效应。边界三：C 只量化分母不闭合对率的机械影响，不把缺口分配给任何未公布群体。边界四：B 的方向一致性不排除同期其他变化，kappa = -1 也只是需要解释的异常。边界五：M 只比较共享分母的指标，不同分母的指标不能直接比较。边界六：L 只比较已发布日期，不能推断未公布数据的真实值。所有算子均只用公开汇总数据，无个体记录、无插补、无因果估计。
- 可迁移性：任何国家的年度事故统计、社会保险统计或行政监测表，只要满足上述输入条件，都可按同一算子集输出算术一致性、率分解、闭合缺陷、断点方向、指标分歧与发布滞后六类审计结果。这正是 JAS 所要求的由真实统计问题驱动的方法贡献。

## 九、JAS v1 方法节英文预写（草稿，待装配）

### Measurement audit framework

We treat each published table as a measurement system with level series x_t, printed year-on-year changes c_t, classification components and companion products. Six operators summarise its audit properties. Let delta_t denote the publication half-width of a printed level (0.005 for rates printed to two decimals and 0.5 for integer counts), and let h/2 = 0.05 percentage points for changes printed to one decimal.

The rounding-consistency operator R compares each printed change p_t with the interval of exact changes compatible with the rounded levels, I_t = [100((x_t-delta_t)/(x_{t-1}+delta_{t-1})-1), 100((x_t+delta_t)/(x_{t-1}-delta_{t-1})-1)], and the printed rounding interval J_t = [p_t-h/2, p_t+h/2]. A cell is consistent when I_t and J_t intersect. The separation between I_t and J_t quantifies a failure in percentage points. The operator is exact for published counts. For rates printed to two decimals, delta_t is large relative to the level and the interval is wide, so the operator is a necessary check of arithmetic consistency. We therefore report count-based identities and the width of the rounding envelope separately.

The decomposition operator D writes the published rate as r_t = 100 V_t/N_t, where V_t is the numerator (victims) and N_t the denominator (insured workers). With rho_V = V_t/V_{t-1}, rho_N = N_t/N_{t-1} and rho_r = r_t/r_{t-1}, the exact identity rho_r = rho_V/rho_N gives multiplicative effects a_V = rho_V-1 and a_N = 1/rho_N-1 satisfying (1+a_V)(1+a_N) = rho_r. An additive version defines L_V = 100 ln(rho_V) and L_N = -100 ln(rho_N), with L_r = 100 ln(rho_r) = L_V+L_N and contribution shares s_V = L_V/L_r and s_N = L_N/L_r. The counterfactual rate with the previous denominator is r_t_cf = 100 V_t/N_{t-1} = r_{t-1} rho_V, so its relative difference from r_{t-1} equals a_V. These are accounting identities and do not identify causal effects.

The closure operator C compares each published total N_t with the sum of its components S_t^k in classification k. Define G_t^k = N_t-S_t^k and g_t^k = G_t^k/N_t. A component-based rate r_t_tilde = 100 V_t/S_t^k equals r_t/(1-g_t^k). For year-on-year comparisons, the ratio of component-based to total-based rate changes is (1-g_{t-1}^k)/(1-g_t^k). When the previous year closes and the current year does not, the component-based rate change is inflated by the factor 1/(1-g_t^k). The operator reports G_t^k, g_t^k, the implied rate under each denominator and the sign of the gap for each classification. It does not assign the unallocated amount to any group.

The break-direction operator B takes a documented definitional change at year t0 with an expected sign epsilon (positive for an expanded ascertainment rule, negative for an exclusion rule) and compares it with the observed sign of the step s_t0 = 100(y_t0/y_{t0-1}-1), where y is the affected outcome. The concordance kappa = sign(s_t0) epsilon is +1 when the observed step points in the documented direction and -1 when it points in the opposite direction. Because other reporting, enforcement or incidence changes can coincide with a rule change, kappa = -1 identifies an anomaly that requires explanation, not a causal effect of the rule.

The metric-divergence operator M compares two published rates that share a denominator and differ in their numerator definitions. If D_a = D_b+D_c, then R_a/R_b = D_a/D_b = 1+D_c/D_b and the difference is 10000(D_a-D_b)/N_t. The operator reports the exact ratio from counts and the interval compatible with printed rounding, which separates definitional differences from arithmetic errors.

The release-lag operator L compares the vintage of a narrative page with the latest dated attachment. It records the narrative update date, the attachment release date, the period covered by the narrative values and the period of the latest attachment, and the number of quarters between them. This is a version-control check that does not treat differences between vintages as errors in either product.

We applied the six operators to the 1998-2025 annual table of indicator 1514, its 2025 annual report, the 2026 second and third quarter cumulative reports, indicator 8102 and 14 historical reports. All computations used frozen source files and a deterministic Python script. No values were imputed and no individual-level records were used.

## 十、断言与复现

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U1_framework_JAS.py`，输出 `upgrade_U1_framework_JAS.json` 与本文件。
- 输入冻结：Manuscript_draft_v0.6.md（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，未改），stage2_kr_results.json（14,426 字节、SHA-256 `1516cc86d57a6868d9c28d80311830867d6ec78d8d6cba27d431ceff14d998b2`，未改），7 个面板哈希全部与阶段 2 清单一致。
- 断言 57 项，通过 57 项，失败 0 项，结论 PASS。
- U1 未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U2 外部独立官方基准对照（Eurostat ESAW 或 ILO 等官方源，按 JAS 标准补至少 1 项外部对照），随后 U3 不确定性与三项以上稳健性敏感性分析、U4 结论强度校准、U5 JAS 本刊自引并入、U6 创新性重评与 v1 装配。
