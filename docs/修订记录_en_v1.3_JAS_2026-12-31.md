# 修订记录：JAS 英文升级稿 v1.3（R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、修订依据与范围

- 依据：`对抗自审_JAS_v1.2_20261231.md` 第四节 P1-1（接受，列 v1.3 必改）与第五节接受的 P2 项（第 1、2、3、6、8、9、10、12、13、14 项，其中第 10 项部分接受。第 15 项按非错误作可选措辞微调）。
- 对象：由 `Manuscript_en_v1_2_JAS.md`（319 行、54,620 字节、SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`，冻结未改）生成 `Manuscript_en_v1_3_JAS.md`（319 行、54,934 字节、54,611 字符、SHA-256 `6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c`）。
- 范围：只做 P1-1 的口径定义补写与已接受 P2 的文字、标签与算术表述澄清。全部数字、区间、口径、假设、结论强度、4 表 3 图 20 条文献、行数与行号锚点未改。

## 二、P1 逐条落实

| 编号 | 要求 | v1.3 落点与内容 |
|---|---|---|
| P1-1 | 2.4 节 admissible rounding bound 定义未写明 c_hat_t 舍入精度，精确 3.6852% 得 0.0891 与 80.0 倍，两位小数 3.69% 得 0.0939 与 75.9 倍 | L43 补为 `c_hat_t the change recomputed from levels and rounded to two decimals`。按 U1 源码 `recomputed` 存两位小数 3.69%，0.0939 与 75.9 倍由此口径计算，数值未改。两种口径下 7.126 均远超允许界（0.0891 或 0.0939），2003 年异常结论不变。 |
| P1-2 | 建议补第二套系列演示迁移性 | 不采纳为 P1，保留为未来工作建议。理由已写入 `对抗自审_JAS_v1.2_20261231.md` 第四节：稿件写明在所述条件下可适用，未声称已演示迁移，2.4 节与表 1 已列数据要求、判定规则与适用条件，新增第二套应用将超出 20 页额度与本文审计对象范围。 |

## 三、P2 落实与未采纳部分

| 编号 | 来源 | 处理 |
|---|---|---|
| 1 | DeepSeek P2-2 | L81 括注改为 `(R5 flags the same cell from 0.05 to 0.50; at 0.04 ten further cells exceed the 0.04 tolerance)`。按 U3 冻结结果，0.04 容差下 11 个单元失配，0.05 至 0.50 只余 2003 年死亡前年比 1 个单元，两个口径并列的歧义消除。 |
| 2 | DeepSeek P2-3，Seed P2-3 | L109 与 L153 统一改称 `2025 annual report footnote`。L293 删去 `The platform-worker note appears only in the 2025 and 2026 quarterly reports.` 一句，并将限定改为 `which the 2025 annual report footnote does not quantify`。源文件复核：2025 年度报告行业表脚注写平台从业者按净人数另行计算，2026 年两季报脚注写年度含平台从业者、季度不含，二者并非同一条说明，统一归属为 2025 年度报告脚注更准确。 |
| 3 | DeepSeek P2-4 | L163 的 `explains` 改为 `accounts for`，避免因果动词读法，数值与句意不变。 |
| 6 | Seed P2-2 | L157 改为 `treat the 2003 death cell as pending official explanation`，指代明确。 |
| 8 | GLM P2-1 | L81 与表 2 注的 `-5.20% (deaths)` 与 `-22.45% (accident fatality rate)` 改为 `death change` 与 `accident fatality rate change`，与空白格的年比属性一致。 |
| 9 | GLM P2-2 | L163 在 42.11 百分点后补 `(unrounded values)`，与 L125 一致。 |
| 10 | GLM P2-3（部分接受） | 表 2 注补 `the -22.45% recomputation uses the 2001 accident fatality rate of 1.47 per 10,000 (Supplementary Table S1)`。按冻结面板 2001 年事故死亡率 1.47 与 2002 年 1.14，1.14 除 1.47 减 1 得 -22.45%，数值可核对。 |
| 12 | GLM P2-5 | L81 的最大允许界单元写明为 `maximum 2.647 for the 2024 accident fatality rate change (0.39 to 0.39 per 10,000)`。按冻结面板复算，率序列最大允许界 2.6474 属 2024 年事故死亡率前年比单元。 |
| 13 | GLM P2-6 | L85 改为 `the 2003 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9%`，与水平值直接对应。 |
| 14 | GLM P2-7 | L27 改为 `starting-year windows and checks R1 to R4 were pre-specified; checks R5 to R9 were pre-specified in this audit plan and extend an earlier version, as do the six operators and external benchmarks.`，区分本审计计划锁定与沿用早期版本的两层口径。 |
| 15 | GLM P2-8（非错误，可选措辞） | L125 改为 `a log decomposition from unrounded components attributes 0.65 of the 6.04 log percentage points`，数值未改。 |
| 16 | GLM P2-9 | 转为门 C 检查项，投稿阶段公开仓库匿名回读时逐项扫描身份词与作者名，不改稿件正文。 |

- 第 4、5、7、11 项不接受的裁决与理由见 `对抗自审_JAS_v1.2_20261231.md` 第五节，稿件不作改动。

## 四、锁定段与不改项

- U5 五块 JAS 自引锁定段全部逐字保留。
- U4 预写摘要结论句逐字保留且仍为摘要末句。U4 预写 Conclusions 与 Implications 保持 v1.2 已落实的 P1 B 迁移性从句替换，v1.3 不再改动。
- 5 条因果边界措辞与 `causal` 计数 5 不变。原有 114 个数值 token 全部保留，新增 1.47 为表 2 注的来源水平值（与冻结面板一致）。表 1 至表 4 数值、图 1 至图 3 与图注、20 条作者年制文献与 3 条 JAS 本刊自引未改。
- 字数：摘要 182 词不变。正文 5,522 词增至 5,562 词。题名至 5. Conclusions 5,735 词增至 5,775 词。行数 319 不变。20 页门槛在门 A v1.3 校样中复核。

## 五、构建与核验

- `build_en_v1_3_JAS.py` 29 项断言 0 失败，输出 `build_en_v1_3_JAS_meta.json`，验证源稿 v1.2 哈希未变、14 处行内替换各命中 1 次、14 条必含新表述在场、13 条旧表述清零、锁定段与数值 token 完整。
- `check_en_v1_3_JAS.py` 337 项断言 0 失败，输出 `check_en_v1_3_JAS_result.json`（结构 319 行、54,934 字节、摘要 182 词、正文 5,562 词、20 条文献、3 图 4 表、6 关键词、单位与匿名检查，新增 V13 项含 2001 年 1.47 水平值、2024 年最大允许界单元与 R5 容差网格的冻结数据核对）。
- 未改 v1.2 稿、v1.1 稿、v1 稿、v0.6 稿、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。

## 六、下一步

- 按 v1.3 重跑数字对账，重建 STROBE v1.3 与补充表 S1 至 S6 v1.3，重建门 A v1.3 校样并逐页目检，确认题名至 Conclusions 仍不超过 20 页。
- 随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读，以及 Title Page、Cover Letter、投稿包与投稿系统填报信息表，最后按 SAGE ScholarOne 流程提交。
