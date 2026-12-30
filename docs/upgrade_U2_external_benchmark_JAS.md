# R-07 第③步 U2 · JAS 外部独立官方基准对照

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第二单元 U2，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `97e8f5f1187ae7c56d97ad527cd2eebabd1c7402fc6d32edc08e14a658ed4696`，U2 未改）。
> 结论前置：引入两个独立于韩国产业安全保健公团的官方产品做外部基准。一，ILOSTAT SDG 8.8.1 韩国致死事故率在 1999 至 2025 年 27 个可比年中，2007 至 2025 年 19 年全部与 1514 事故死亡率乘 10 在 0.05 每十万的舍入容差内一致，1999 至 2006 年 8 年全部超出，最大差 2.43 每十万（2001 年）。二，以韩国经济活动人口调查 LFS 就业人数为独立分母，参保覆盖由 1999 年 36.67% 升至 2025 年 78.79%，2024 至 2025 年升 4.14 个百分点，参保人数增 6.23% 而 LFS 就业仅增 0.65%。改用 LFS 就业分母后，2024 至 2025 年伤害率由官方 -2.99% 转为 +2.39%，事故死亡率由 ILOSTAT 印刷口径 -0.78% 转为 +4.76%，方向反转。1999 至 2025 年事故死亡率官方口径降 79.82%，LFS 分母口径降 56.61%，差 23.21 个百分点对应覆盖扩张。

## 一、外部官方数据源与冻结

外部基准来自国际劳工组织 ILOSTAT 公开 API 2026-12-31 获取的 6 个韩国过滤文件，服务端过滤参数 `ref_area=KOR`，无需密钥，原始字节逐件冻结在 `_src/round027_korea/stage3/retreat_r07/ilostat/`，清单 `ilostat_r07_manifest.json`（2,962 字节，SHA-256 `48fc443e7453…`）。

| 指标 | 文件 | 字节 | SHA-256 前 12 位 | 韩国来源标注 |
|---|---|---:|---|---|
| INJ_FATL_SEX_MIG_RT_A | `INJ_FATL_SEX_MIG_RT_A_KOR.csv` | 14,694 | `2a594bf14deb` | ADM-IR，参考人群为参保人员 |
| INJ_FATL_SEX_MIG_NB_A | `INJ_FATL_SEX_MIG_NB_A_KOR.csv` | 70,928 | `cca1e5d17d49` | ADM-IR，致死事故件数 |
| INJ_WORK_SEX_MIG_NB_A | `INJ_WORK_SEX_MIG_NB_A_KOR.csv` | 13,243 | `4d2fbd633b6e` | ADM-IR，参考人群人数千 |
| EMP_TEMP_SEX_AGE_NB_A | `EMP_TEMP_SEX_AGE_NB_A_KOR.csv` | 821,290 | `6b8bdb7d2bfe` | LFS 经济活动人口调查，就业人数千 |
| INJ_NFTL_SEX_MIG_RT_A | `INJ_NFTL_SEX_MIG_RT_A_KOR.csv` | 4,929 | `94751ce22237` | 无 1998 至 2025 年韩国数据 |
| INJ_NFTL_SEX_MIG_NB_A | `INJ_NFTL_SEX_MIG_NB_A_KOR.csv` | 4,727 | `5521aff3daae` | 无 1998 至 2025 年韩国数据 |

两套来源与韩国 1514 统计的产品线相互独立：ILOSTAT 致死指标标注来源为 ADM-IR 行政伤害记录且参考人群为参保人员，LFS 就业人数标注来源为韩国经济活动人口调查，二者均不取自 1514 年表本身。2025 年 ILOSTAT 速率记录同时标注 `Data reference period: End of the year` 与 `Reference group coverage: Insured persons`。

## 二、基准一：ILOSTAT 致死事故率与 1514 事故死亡率逐项对照

ILOSTAT 韩国 `INJ_FATL_SEX_MIG_RT_A` 为每十万人率，1514 的 `사고사망만인율` 为每万人率，两者单位相差 10 倍。1998 年 ILOSTAT 无值，1999 至 2025 年共 27 个可比年。以 1514 印刷率半宽 0.005 每万人乘 10 得 0.05 每十万作为舍入容差，19 个年份一致且全部落在 2007 至 2025 年，8 个年份超出且全部落在 1999 至 2006 年，最大绝对差为 2001 年的 2.43 每十万，最小超差为 1999 年的 0.62 每十万。

| 年份 | 1514 事故死亡率（每万） | 乘 10（每十万） | ILOSTAT 率（每十万） | 差（每十万） |
|---:|---:|---:|---:|---:|
| 1999 | 1.96 | 19.60 | 18.98 | -0.62 |
| 2000 | 1.49 | 14.90 | 14.26 | -0.64 |
| 2001 | 1.47 | 14.70 | 12.27 | -2.43 |
| 2002 | 1.14 | 11.40 | 12.02 | +0.62 |
| 2003 | 1.24 | 12.40 | 13.28 | +0.88 |
| 2004 | 1.24 | 12.40 | 13.53 | +1.13 |
| 2005 | 1.07 | 10.70 | 11.65 | +0.95 |
| 2006 | 0.96 | 9.60 | 10.59 | +0.99 |

2024 与 2025 年两个锚点与原文一致。ILOSTAT 2024 年 3.86、2025 年 3.83，对 1514 印刷值 3.90 与 3.80 的差为 -0.04 与 +0.03，对按计数复算值 3.861 与 3.832 的差在舍入内。ILOSTAT 致死件数 2024 年 827、2025 年 872，与 2025 年年报事故死亡 827 与 872 相同。ILOSTAT 参考人群人数 2025 年 22,754.436 千人、2024 年 21,420.560 千人、2017 年 18,560.142 千人、2002 年 10,571.279 千人，分别与总括参保人数 22,754,436、21,420,560、18,560,142、10,571,279 逐人相等，说明国际报送使用总括分母而非分项合计 22,597,776。24 个有人数年份中，ILOSTAT 印刷率与按件数除人数乘十万复算的最大绝对残差为 0.004729，全部不超过 0.005 的印刷半宽。非致死两个指标在 ILOSTAT 中仅有韩国 1977 至 1993 年数据，1998 至 2025 年 0 条观测，因此国际数据库无法为非致死率提供基准，基准仅覆盖致死事件。

解读与边界：2007 至 2025 年 19 年一致表明 ILOSTAT SDG 8.8.1 韩国序列是 1514 事故死亡率的忠实换算，同时继承其分子口径（事故死亡）与分母口径（参保人员），并未提供独立的人群暴露分母。1999 至 2006 年 8 年系统性偏离无法从公开文件判定原因，可能来自国际数据库保留旧版序列或旧口径，应作为一项跨源版本断点处置，在国际比较中不与 2007 年后的序列直接拼接。该项是对两份已发布序列的一致性核验，不是对真实发生率的验证。

## 三、基准二：韩国 LFS 就业人数作为独立分母与覆盖缺口

ILOSTAT 参考人群参保人数序列缺 2018 至 2020 年三年，其余 24 年与 LFS 就业人数（15 岁及以上，千人）配对。参保覆盖等于参保人数除 LFS 就业人数。1999 年覆盖 36.67%，2000 年 44.37%，2007 年 52.80%，2013 年 60.67%，2014 年 65.39%，2015 年 68.20%，2017 年 69.08%，2021 年 70.72%，2022 年 71.46%，2023 年 72.29%，2024 年 74.65%，2025 年 78.79%。1999 至 2025 年覆盖升 42.11 个百分点，参保人数增 205.79%，LFS 就业增 42.33%。2017 至 2025 年覆盖升 9.71 个百分点，参保人数增 22.60%，LFS 就业增 7.49%。

| 年份 | 参保人数（千） | LFS 就业（千） | 覆盖（%） | ILOSTAT 致死率（每十万） | LFS 分母致死率（每十万） |
|---:|---:|---:|---:|---:|---:|
| 1999 | 7,441.160 | 20,291.000 | 36.67 | 18.98 | 6.9588 |
| 2000 | 9,485.557 | 21,377.575 | 44.37 | 14.26 | 6.3291 |
| 2007 | 12,528.879 | 23,728.583 | 52.80 | 9.07 | 4.7875 |
| 2013 | 15,449.228 | 25,464.943 | 60.67 | 7.06 | 4.2804 |
| 2014 | 17,062.308 | 26,092.354 | 65.39 | 5.81 | 3.8019 |
| 2015 | 17,968.931 | 26,347.652 | 68.20 | 5.31 | 3.6246 |
| 2017 | 18,560.142 | 26,867.857 | 69.08 | 5.19 | 3.5879 |
| 2021 | 19,378.565 | 27,400.584 | 70.72 | 4.27 | 3.0218 |
| 2022 | 20,173.615 | 28,229.340 | 71.46 | 4.33 | 3.0961 |
| 2023 | 20,637.107 | 28,548.989 | 72.29 | 3.93 | 2.8442 |
| 2024 | 21,420.560 | 28,695.214 | 74.65 | 3.86 | 2.8820 |
| 2025 | 22,754.436 | 28,880.992 | 78.79 | 3.83 | 3.0193 |

2024 至 2025 年覆盖由 74.65% 升至 78.79%，升 4.14 个百分点。参保人数由 21,420.560 千升至 22,754.436 千，增 6.23%，LFS 就业由 28,695.214 千升至 28,880.992 千，增 0.65%。乘性恒等式 1.062271 等于 1.006474 乘 1.055438 精确成立，对数分解为参保对数增长 6.04 个百分点等于就业增长 0.65 个百分点加覆盖扩张 5.40 个百分点。若覆盖维持 2024 年水平，按 LFS 就业增长推算的 2025 年参保人数为 21,559.241 千人，实际为 22,754.436 千人，超出 1,195.195 千人即 5.54%，对应新增覆盖部分。2014 年覆盖升 4.72 个百分点且参保增 10.44% 对 LFS 就业增 2.46%，与统计收集方式变更同一年，但外部数据不能把覆盖跳升归因于该规则。2025 年年报关于平台从业者按净额计入的脚注是一个可能来源，公开数据无法拆出其人数。

## 四、替代分母下的率水平、方向反转与恒等式

伤害率。以 2025 年年报冻结的受害者数 147,130 与 142,771 为分子，官方参保分母的精确率为 2024 年 0.6665% 与 2025 年 0.6466%，变化 -2.99%。改用 LFS 就业分母，率为 0.4975% 与 0.5094%，变化 +2.39%。同一分子下，分母选择把 2024 至 2025 年变化的方向由降转为升，两种口径变化相差 5.38 个百分点。原因可直接分解：受害者增 3.05% 高于 LFS 就业增 0.65%，受害者对就业人数之比必升 2.39%，而官方参保分母增 6.23% 高于受害者增 3.05%，官方率必降 2.99%。

事故死亡率。ILOSTAT 印刷率 2024 年 3.86 与 2025 年 3.83，变化 -0.78%，按件数与参保人数复算为 3.8608 与 3.8322，变化 -0.74%。改用 LFS 就业分母，事故死亡率为 2.8820 与 3.0193 每十万，变化 +4.76%，方向同样反转。1999 至 2025 年，ILOSTAT 印刷率由 18.98 降至 3.83，降 79.82%，LFS 分母率由 6.9588 降至 3.0193，降 56.61%，两口径差 23.21 个百分点。2017 至 2025 年，官方口径降 26.20%，LFS 分母口径降 15.85%，差 10.36 个百分点。2021 至 2025 年，官方口径降 10.30%，LFS 分母口径降 0.08%。

恒等式。对 24 个配对年，官方复算率除 LFS 分母率的比值与就业人数除参保人数的比值逐年在 1e-12 内相等，2025 年两者同为 1.269247，且等于覆盖 78.7869% 的倒数。率的水平差完全是分母覆盖比，不是数据错误。替代分母率是一个覆盖基准，分子仍只计参保人员被认定的伤害，分母为全部就业人员，包含自雇与其他未参保群体，因此不能解读为真实发生率，也不能写成因果效应。它证明的是官方率及其趋势对参保覆盖的依赖程度。

## 五、对论文论证链与 JAS 标准的贡献

第一，为原稿主结论二提供独立外部证据。原稿只靠 2024 至 2025 年的参保人数与受害者数分解说明率降由分母扩张主导，U2 用不取自 1514 的 LFS 就业序列证明分母增长远超就业增长，覆盖扩张 4.14 个百分点，并把覆盖史前推到 1999 年的 36.67%。第二，为原稿的结构与可比性结论提供国际参照。ILOSTAT 复用同一事故死亡分子与参保分母，2007 年后与 1514 一致，1999 至 2006 年偏离，说明跨源断点既存在于国内年表内部，也存在于国际编译序列与国内现行版本之间。第三，补上至少一项外部对照或独立验证的硬门槛，并增加一个可复用的外部基准算子 E。第四，边界清晰：只验证发布序列之间的一致性与分母覆盖，不估计真实发生率，不作因果推断，非致死率无国际数据。

## 六、JAS v1 英文方法与结果草稿（待装配）

### External official benchmarks

We added two external official series that are not produced by the Korea Occupational Safety and Health Agency. The first is the ILOSTAT fatal occupational injury series for the Republic of Korea, indicators INJ_FATL_SEX_MIG_RT_A and INJ_FATL_SEX_MIG_NB_A, retrieved on 31 December 2026. ILOSTAT labels the Korean source as administrative occupational accident and injury records with insured persons as the reference group. The series reports fatal occupational injuries per 100,000 workers and fatal case counts for 1999 to 2025. We compared the published rate with ten times the accident fatality rate printed in indicator 1514. A printed rate of two decimals per 10,000 carries a half-width of 0.005 per 10,000, or 0.05 per 100,000. A year is consistent when the absolute difference is at most 0.05 per 100,000. We also recomputed the ILOSTAT rate as fatal cases divided by reference-group workers for the years in which workers are published, and compared ILOSTAT worker counts and fatal case counts with the corresponding published national values. The second external series is total employment at ages 15 and above from the Economically Active Population Survey (LFS), indicator EMP_TEMP_SEX_AGE_NB_A, in thousands. For each year in which ILOSTAT publishes the insured reference group, we defined coverage as insured workers divided by LFS employment. We formed an alternative rate by dividing the same national numerator by LFS employment instead of insured workers, and decomposed the growth of the insured denominator into employment growth and coverage growth. The LFS denominator includes all employed persons, whereas the numerator counts recognised injuries among insured workers, so the alternative rate is a coverage benchmark rather than an estimate of incidence.

### Results

ILOSTAT publishes the Korean fatal rate for 1999 to 2025 and fatal case counts for 1999 to 2025. Nineteen of the 27 comparison years, all from 2007 to 2025, agreed with the 1514 accident fatality rate within 0.05 per 100,000. The eight exceptions, all from 1999 to 2006, differed by 0.62 to 2.43 per 100,000, with the largest difference in 2001. In 2024 and 2025, ILOSTAT reported 3.86 and 3.83 per 100,000, within rounding of the 1514 values of 0.39 and 0.38 per 10,000, or 3.861 and 3.832 recomputed from counts. ILOSTAT fatal cases were 827 in 2024 and 872 in 2025, equal to the annual report counts, and ILOSTAT reference-group workers were 22,754,436 in 2025 and 21,420,560 in 2024, equal to the published totals. For all 24 years with published worker counts, the ILOSTAT rate matched fatal cases divided by workers within 0.0048 per 100,000. The two non-fatal injury indicators contain no Korean observations after 1993.

The insured denominator covered 36.67% of LFS employment in 1999, 69.08% in 2017, 74.65% in 2024 and 78.79% in 2025, a rise of 42.11 percentage points over 1999 to 2025. Between 2024 and 2025, insured workers grew 6.23% while LFS employment grew 0.65%, so coverage rose 4.14 percentage points. A log decomposition attributes 0.65 of the 6.04 log percentage points of insured growth to employment growth and 5.40 to coverage growth. If coverage had stayed at its 2024 level, insured workers would have been 21,559,241 rather than 22,754,436, an excess of 1,195,195 workers. Using LFS employment as the denominator, the injury rate was 0.4975% in 2024 and 0.5094% in 2025, a rise of 2.39%, whereas the official insured-denominator rate fell 2.99% from 0.6665% to 0.6466%. The fatal rate with the LFS denominator rose 4.76% from 2.882 to 3.019 per 100,000, whereas the published ILOSTAT rate fell 0.78% from 3.86 to 3.83. From 1999 to 2025 the published fatal rate fell 79.82% and the LFS-denominator rate fell 56.61%, a difference of 23.21 percentage points. Across the 24 paired years, the ratio of the official to the LFS-denominator rate equalled employment divided by insured workers, so the level difference is the coverage ratio itself.

## 七、断言、复现与边界

- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U2_external_benchmark_JAS.py`，输出 `upgrade_U2_external_benchmark_JAS.json` 与本文件 `upgrade_U2_external_benchmark_JAS.md`。取数脚本 `_src/round027_korea/stage3/retreat_r07/fetch_external_ilostat_r07.py`。
- 输入冻结：Manuscript_draft_v0.6.md（SHA-256 `97e8f5f1…` 未改）、stage2_kr_results.json（`1516cc86…` 未改）、kr_annual_1998_2025_panel.csv（`5411b822…` 未改）、6 个 ILOSTAT 韩国文件（清单 `ilostat_r07_manifest.json`，SHA-256 `48fc443e7453…`）。
- 断言 66 项，通过 66 项，失败 0 项，结论 PASS。
- U2 未改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。
- 下一步：U3 不确定性量化与至少三项稳健性敏感性分析，随后 U4 结论强度校准、U5 JAS 本刊自引并入、U6 创新性重评与 v1 装配。
