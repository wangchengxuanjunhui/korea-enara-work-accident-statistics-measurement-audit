# R-07 第③步 U10 · JAS 英文升级稿 v1 的 Newey-West HAC 修正与级联重验

> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。
> 性质：R-07 退稿改投第③步内容升级第十单元 U10，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线为 U3 至 U9 冻结产物与 `Manuscript_en_v1_JAS.md`。
> 结论前置：按 U9 数字对账结论修正 U3 的 Newey-West HAC 标准误量纲错误（`nw_se` 由 `sqrt(s/sxx)` 改为 `sqrt(S/sxx²)`），五序列 HAC 滞后 3 的 95% 区间全部排除零，宽为 OLS 的 1.39 至 1.60 倍。级联重跑 U3 61 项、U4 55 项、U5 101 项、U6 45 项、U8 108 项、U7 结构校验 242 项与数字对账 474 项全部 0 失败。主稿更新为 319 行、65,033 字节、SHA-256 `40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea`，正文 7,261 词，摘要 199 词不变，表 2 与表 3 与全部非 HAC 数字零改动。

## 一、根因与修正公式

1. 原公式：U3 脚本 `nw_se` 计算 `h = resid * (x - xbar)`，`s = (1/n) * [Σh² + 2ΣwΣh_t h_{t-l}]`，返回 `sqrt(s / sxx)`。该式把 OLS 斜率方差的 Newey-West 估计遗漏一个 `sxx` 因子。
2. 正确公式：斜率方差应为 `S / sxx²`，其中 `S = Σh² + 2ΣwΣh_t h_{t-l}`，即返回 `sqrt(S / sxx²)`。对 28 年序列 `sxx = 1827`、`n = 28`，旧式把标准误放大 `sqrt(sxx / n) = 8.0777` 倍。
3. 对照验证：statsmodels `OLS(y, add_constant(x)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})` 对 RATE 给出标准误 0.0047098，与正确公式一致，旧式为 0.0380445。修正只涉及该函数，OLS t 区间、残差块 bootstrap（种子 20261231，B=10,000，块长 4）、留一年刀切与 R5 至 R9 与 ILOSTAT 与 LFS 全部未变。

## 二、修正后的 HAC 滞后 3 区间与宽比

| 序列 | 年化变化（%） | OLS 95% 区间 | HAC 滞后 3 区间 | HAC 与 OLS 宽比 | 是否排除零 |
|---|---:|---|---|---:|---|
| RATE | -1.21 | [-1.83, -0.59] | [-2.12, -0.30] | 1.47 | 是，负向 |
| LT300_RATE | -1.85 | [-2.39, -1.31] | [-2.62, -1.08] | 1.44 | 是，负向 |
| FATAL_RATE_10K | -5.88 | [-6.31, -5.44] | [-6.57, -5.18] | 1.60 | 是，负向 |
| DEATHS | -0.80 | [-1.30, -0.30] | [-1.50, -0.10] | 1.39 | 是，负向 |
| DISEASE | 6.99 | [5.24, 8.77] | [4.50, 9.54] | 1.42 | 是，正向 |

五序列 HAC 滞后 1 至 4 的完整区间已写入 `Supplementary_Tables_S1_S6_Korea_JAS.md` S6 面板 B。旧记录中四个序列含零与宽比 11.26 至 12.94 倍的表述全部废止。

## 三、级联修改清单与当前哈希

1. `阶段3-B-韩国工作事故统计测量审计/upgrade_U3_uncertainty_robustness_JAS.py`（55,009 字节，SHA-256 `54eb6b73…`）修正 `nw_se`、期望值与断言 Q3-HAC，重跑 61 项断言 0 失败。输出 `.json` 24,438 字节、SHA-256 `c4f3ea43…` 与 `.md` 21,638 字节、SHA-256 `08b2d1e1…`。
2. `upgrade_U4_claim_calibration_JAS.py`（65,140 字节，`815f93f8…`）更新 U3 输入哈希、CLAIM-7、B-08、C-06、C-07、I3 与读法句，重跑 55 项断言 0 失败。输出 `.json` 53,836 字节、`d021ef18…` 与 `.md` 25,335 字节、`530c0826…`。
3. `upgrade_U5_selfcitations_JAS.py` 只读输入，重跑 101 项断言 0 失败以同步 U4 哈希。输出 `.json` 32,736 字节、`683a5015…` 与 `.md` 16,586 字节、`ccb7181c…`。
4. `upgrade_U6_innovation_JAS.py`（50,123 字节，`4d269640…`）更新 U3 与 U4 的 HAC 断言与评估文本，重跑 45 项断言 0 失败。重写 `创新性评估.md`（22,626 字节，`4e13af36…`），输出 `.json` 11,280 字节、`5bfd59dd…` 与 `.md` 7,371 字节、`77f00ca7…`。
5. `Manuscript_en_v1_JAS.md` 由 65,108 字节、`87c6925b…` 改为 65,033 字节、`40fafacb…`，共 7 处行内修订：3.7 节两句、表 4 五行、表 4 表注、4.4 节第三条读数规则、4.5 节局限句，并补 3.7 节事故死亡率修正区间。摘要 199 词、关键词 6、20 条文献、表 2 与表 3 与 4 表 3 图结构未变，正文 7,261 词。
6. `_src/round027_korea/stage3/retreat_r07/build_u8_strobe_supp_v1_JAS.py` 更新主稿哈希与 S6 表注，重跑 108 项断言 0 失败。重建 `STROBE_checklist_en_v1_JAS.md`（44 行，15,524 字节，`2825c345…`）与 `Supplementary_Tables_S1_S6_Korea_JAS.md`（330 行，27,987 字节，`d41db9fe…`）。
7. `upgrade_U7_assembly_v1_JAS.md`（8,416 字节，`3469adf4…`）与 `upgrade_U8_strobe_supp_v1_JAS.md`（7,870 字节，`e17cc811…`）同步主稿哈希与 HAC 说明句。`论证链自检.md` 与 `AI使用记录.md` 补 U9 阻断已修正与 U10 记录，并重跑三门禁。
8. `_src/round027_korea/stage3/retreat_r07/check_en_v1_JAS.py` 更新冻结哈希与 HAC 数值断言，重跑 242 项断言 0 失败。`check_numbers_en_v1_JAS.py` 更新冻结哈希并把 16 项失败断言改为修正后期望，重跑 474 项断言全部通过，0 失败。`数字对账_en_v1_JAS_2026-12-31.md` 与 `upgrade_U9_numbers_v1_JAS.md` 保留为 U9 时点记录并加注 U10 已修正。

## 四、门禁与边界

1. 文档门禁：`Manuscript_en_v1_JAS.md`、`upgrade_U3_uncertainty_robustness_JAS.md`、`upgrade_U4_claim_calibration_JAS.md`、`upgrade_U6_innovation_JAS.md`、`创新性评估.md`、STROBE v1、补充表 S1 至 S6 与本说明均通过 writing_check（破折号 0、分号 0、省略号 0、AI 腔词无），gate_text 均 FAIL 0 与 WARN 0。writing-gate 主稿 PASS（AI 率 26.4 low，防御性命中 1 非阻断），U3 PASS（51.5 low），U4 PASS（53.6 low），U6 PASS（53.9 low），创新性评估 PASS（45.4 low），STROBE 与补充表 PASS_WITH_WARN（AI 率 60.7 与 65.3 偏高，防御性 8 与 0，无阻断）。
2. 阶段 3 门禁：`paper_quality_gate.py` PASS 100/100，`check_correspondence_email.py` PASS，`check_en_v1_JAS.py` PASS 242/242，`check_numbers_en_v1_JAS.py` PASS 474/474。日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
3. 边界：U10 只修正推导错误并同步数值与记录，不改数据、口径、假设、结论强度与因果边界。修正后 HAC 区间仍为描述性时间波动区间，不作总体抽样推断，不估计真实发生率，不写因果。旧记录中的 HAC 区间宽度与含零计数一律以本文件与 U3 至 U6 修正后 JSON 为准。
4. 未改：`Manuscript_draft_v0.6.md`（36,528 字节，`97e8f5f1…`）、阶段 2 结果与 7 件面板、6 件 ILOSTAT 文件与清单、U1 与 U2 JSON、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-07 保持未完成。

## 五、下一步

1. 重渲染门 A 校样并逐页目检，核对 JAS 正文 20 页上限与表 4 新 HAC 数值版式。
2. 门 B 至少 3 家不同厂商独立对抗审稿并复评 P0 清零，门 C 机械检查，writing-gate 与 paper_quality_gate 复核。
3. 公开仓库同步 JAS v1 修正后材料并匿名回读一致，随后 Title Page 与 Cover Letter 与投稿包与阶段 6 检查记录与投稿系统填报信息表，按 JAS ScholarOne 流程投稿并上锁、记投稿台账、同步看板 T-0086。
