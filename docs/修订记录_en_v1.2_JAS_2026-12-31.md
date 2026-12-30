# 修订记录：JAS 英文升级稿 v1.2（R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、修订依据与范围

- 依据：`对抗自审_JAS_v1.1_20261231.md` 第三节 P1 四条（A 至 D）与第四节 P2 接受、部分接受项。
- 对象：由 `Manuscript_en_v1_1_JAS.md`（319 行、54,407 字节、SHA-256 `aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82`，冻结未改）生成 `Manuscript_en_v1_2_JAS.md`（319 行、54,620 字节、54,297 字符、SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`）。
- 范围：只做 P1 要求与已接受 P2 的文字、标签与算术表述澄清。全部数字、区间、口径、假设、结论强度、4 表 3 图 20 条文献与结构未改。表格外 4 处行级同步，行数仍为 319 行，行号锚点不变。

## 二、P1 逐条落实

| 编号 | 要求 | v1.2 落点与内容 |
|---|---|---|
| A | admissible bound 定义、0.0939 与 0.1178、0.05 容差口径、g 与 1/(1-g)、printed 133 与 2002 空白、参考人数顺序 | 2.4 节新增 `The admissible rounding bound is B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|), c_hat_t the change recomputed from levels`，写明 2003 死亡单元 0.0939、52 个一致计数单元上限 0.1178。3.1 节改写为 `133 printed recomputable cells` 与两个 2002 空白复算值 -5.20% 与 -22.45% 不计入 133，删去易混的 maximum 0.05 并写明 R5 容差网格从 0.05 至 0.50 只标同一单元。3.1 节补 `75.9 times the admissible bound of 0.0939`。3.4 节补 `g = 156,660/22,754,436 = 0.6885%`。3.6 节参考人数改为 2024 年 21,420,560 与 2025 年 22,754,436。4.4 节第四规则同步 0.0939 与 0.1178。Table 1 R 行同步 0.0939。 |
| B | 迁移性措辞改为在适用条件下可适用，删除已演示迁移的强表述 | 4.4 节 Implications 段改为 `The operators can be applied to other administrative series under the stated conditions because each operator states...`。5. Conclusions 末句改为 `that can be applied to other official statistical series under the stated conditions.`。1 节与摘要的 `transferable operator set` 与 `formalises a measurement audit` 同步改为 `common operator set` 与 `measurement-audit framework`。全文 `transferable` 与 `transfer` 0 命中。 |
| C | 方法学定位统一为 formalised measurement-audit framework 与 protocol，控制 method 与 novel 类措辞 | 摘要与 1 节改为 `formalises a measurement-audit framework with six operators`，1 节末句改为 `a six-operator measurement-audit protocol with explicit identities, rounding intervals and applicability conditions`。全文 `novel` 0 命中，`statistical measurement-audit method` 0 命中，六算子定义、恒等式与区间数值全部保留。 |
| D | OLS、HAC、bootstrap、刀切区间标为 descriptive trend bounds 与 non-inferential | 2.6 节末句改为 `These intervals are descriptive trend bounds for temporal variation and serial dependence in a deterministic series; they are non-inferential, not sampling intervals for a population.`。Table 4 标题改为 `Descriptive trend bounds for the five annual series, 1998-2025`。Table 4 注改为 `These descriptive trend bounds describe ... and are non-inferential; they are not sampling intervals for a population.` 全部区间数值未改。 |

## 三、P2 落实与未采纳部分

| 编号 | 来源 | 处理 |
|---|---|---|
| 1 | DeepSeek P2-1 | 3.6 节参考人数顺序改为 2024 年 21,420,560 与 2025 年 22,754,436。 |
| 2 | DeepSeek P2-2 | 3.1 节补 `printed` 限定，区分 133 个印刷可复算单元与两个 2002 空白复算值。 |
| 3 | DeepSeek P2-3，Kimi P2-1 | 2.8 节保留 203 项验证断言，未展开脚本细节，正文不新增脚本名，公开仓库验证输出留阶段 6 数据可用性声明覆盖。 |
| 4 | DeepSeek P2-4，GLM 同项 | 部分接受。未把恒等式改为独立行，以免改变 319 行结构与行号锚点并占用 20 页额度，恒等式在 2.4 节行内完整保留。 |
| 6 | GLM P2-3 | 并入 A，删去 maximum 0.05 混写，0.2 百分点为预设容差，0.1178 为计数单元允许舍入界。 |
| 7 | GLM P2-4 | 3.6 节补 `(+42.11 percentage points; unrounded values)`，说明 42.11、6.04 与 5.40 由未取整值计算。 |
| 8 | GLM P2-5 | 3.1 节 `close to 10.9%` 改为 `approximately the printed 10.9%`，未解释判断保留。 |
| 9 | GLM P2-6 | Table 1 B 行改为 `kappa = sign(s_t0) epsilon (not Cohen's kappa)`，标明非 Cohen kappa。 |
| 10 | GLM P2-7 | Declarations 的 AI 声明补服务与用途 `DeepSeek Harness, accessed through its model API and local scripting environment`，用途仍为语言编辑、代码辅助与起草支持。 |
| 11 | GLM P2-8 | 摘要删去重复的 156,660 一次，改为 `The 2025 industry and size tables close 0.69% below the published total.`，摘要 182 词不超过 200 词，U4 预写结论句保留（含一次 156,660）。 |
| 12 | GLM P2-9，Ling P2-2 | Table 3 注改为 `may reflect unallocated insured groups; it is not the number of platform workers`，并精简平台工人来源说明。 |
| 13 | GLM P2-10 | Table 4 注补 `The HAC/OLS width ratio is 1.39 to 1.60 from unrounded endpoints.`，正文 3.7 节数值未改。 |
| 14 | GLM P2-11 | 1 节 `existing audits mostly report discrepancies as lists` 改为 `existing audits often report discrepancies without a common operator set`，未新增无核验例证。 |
| 16 | Kimi P2-2 | 与第 12 项合并，Table 3 注平台工人来源句精简。 |
| 18 | Qwen P2-2 | 4.3 节 `hard break` 改为 `break pending official explanation`，保持不插值建议。 |
| 19 | Qwen P2-3 | 并入 D，2.6 节与 Table 4 标题与注统一标为非推断。 |
| 20 | Ling P2-1 | 3.6 节 LFS 覆盖句就近补 `(ILOSTAT, 2026)`。 |

- 第 5、15、17、22 项不接受的裁决与理由见 `对抗自审_JAS_v1.1_20261231.md` 第四节，稿件不作改动。
- 新增 P1 G 对应局限句：4.5 节补 `The 2003 death change remains unresolved.`，仅作记录，不改 4.3 节既有判断。

## 四、锁定段与不改项

- U5 五块 JAS 自引锁定段全部逐字保留（1 节两段、2.4 节一块、4.2 节一段、4.5 节一块）。
- U4 预写摘要结论句逐字保留且仍为摘要末句。U4 预写 Conclusions 与 Implications 只在 P1 B 要求的两个迁移性从句作替换，逐字对照见 `build_en_v1_2_JAS_meta.json`。
- 5 条因果边界措辞与 `causal` 计数 5 不变。全部 114 个数值 token 保留，`0.094` 由更精确的 `0.0939` 取代。表 1 至表 4 数值、图 1 至图 3 与图注、20 条作者年制文献与 3 条 JAS 本刊自引未改。
- 字数：摘要 185 词降至 182 词，正文 5,520 词至 5,522 词，题名至 5. Conclusions 5,736 词至 5,735 词，未增加，20 页校样口径不变。行数 319 不变。

## 五、构建与核验

- `build_en_v1_2_JAS.py` 61 项断言 0 失败，输出 `build_en_v1_2_JAS_meta.json`，验证源稿 v1.1 哈希未变、38 个段落块按预期改写、24 条必含新表述在场、13 条旧表述清零、锁定段与数值 token 完整。
- `check_en_v1_2_JAS.py` 304 项断言 0 失败，输出 `check_en_v1_2_JAS_result.json`（结构 319 行、54,620 字节、摘要 182 词、正文 5,522 词、20 条文献、3 图 4 表、6 关键词、单位与匿名检查、304 项含新增 25 条必含与 14 条必无表述）。
- 未改 v1.1 稿、v1 稿、v0.6 稿、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。

## 六、下一步

- 按 v1.2 重跑数字对账（`check_numbers_en_v1_2_JAS.py` 与 `数字对账_en_v1.2_JAS_2026-12-31.md`，文本断言按 v1.2 新句更新），重建 STROBE v1.2 与补充表 v1.2，重建门 A v1.2 校样并逐页目检。
- 随后以至少 2 家不同厂商（含 1 家 v1.1 轮未参与的新厂商，拟 ByteDance Seed-OSS-36B-Instruct）做门 B v1.2 复评确认 P0 清零，再做门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。
