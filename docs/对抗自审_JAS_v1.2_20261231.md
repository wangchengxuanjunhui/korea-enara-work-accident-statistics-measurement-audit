# 对抗自审记录 · R-07 · Journal of Applied Statistics v1.2 复评（2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，本记录开头注明。
> 阶段：R-07 退稿改投第③步门 B v1.2 复评（至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商）。对象：`Manuscript_en_v1_2_JAS.md`（319 行、54,620 字节、54,297 字符、SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`，审核前后未改）。
> 规范：质量标准.md 第十三节第 4 条与第 7 条，门 B 复评至少 2 家不同厂商（含至少 1 家 v1.1 轮未参与新厂商），P0 清零，P1 改完或写明理由，逐条裁决。

## 一、三家不同厂商独立回复

| 厂商 | 模型 | v1.1 轮参与 | 结果 | 用时秒 | 回复字符 | 行数 | prompt tokens | completion tokens | 四问结论一句 | 判定 | P0 | P1 | P2 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---:|
| DeepSeek | deepseek-v4-pro | 是 | ok | 161.1 | 7,349 | 61 | 25,569 | 22,095 | 应用统计方法定位成立，A 至 D 逐项落地，算术复核无误，范围与格式达标 | Minor revision | No P0 remains | 0 | 5 |
| 智谱 | zai-org/GLM-5.3（经 SiliconFlow） | 是 | ok | 290.6 | 10,202 | 80 | 26,361 | 53,922 | 真实统计问题驱动的审计协议，A 至 D 全部落地，独立复算几乎全过，c_hat 精度需补一句定义 | Minor revision | No P0 remains | 2 | 9 |
| 字节跳动 | ByteDance-Seed/Seed-OSS-36B-Instruct（经 SiliconFlow） | 否（新厂商） | ok | 99.1 | 6,596 | 79 | 30,782 | 3,923 | 形式完整的六算子测量审计框架，A 至 D 一致落地，数字与格式全部通过，结论与证据相称 | Accept | No P0 remains | 0 | 3 |

- 三家全部 ok=true、finish_reason=stop，全部明确写出 “No P0 remains”，P0 合计 0。v1.2 复评达到“至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商”的标准，门 B v1.2 复评 P0 清零。
- 判定分布：Accept 1 家（字节跳动 Seed），Minor revision 2 家（DeepSeek、智谱 GLM），无 Major revision 与 Reject。
- 原始回复与提示词、文本、元数据已存：`gateB_kr_v1_2_JAS_{deepseek,glm,seed}_raw.json` 与 `_text.txt` 与 `_prompt.txt`，汇总 `gateB_kr_v1_2_JAS_meta.json`。提示词组稿 `论文流水线/_src/round027_korea/stage3/retreat_r07/build_gateB_kr_v1_2_JAS_prompt.py`，调用 `run_gateB_kr_v1_2_JAS_all.py`，汇总 `collect_gateB_kr_v1_2_JAS_meta.py`。

## 二、四问汇总

- Q1 贡献一句话：三家一致认定贡献为形式化的六算子测量审计框架（R/D/C/B/M/L，含显式统计量、恒等式、舍入区间、允许舍入界、判定规则与适用条件），以韩国 1998 至 2025 年 1514 系列及配套产品为真实应用，证据由表 1 至表 4、各小节与补充表 S1 至 S6 支撑。DeepSeek 与 GLM 指出其更接近官方统计数据质量方法学而非新统计推断，Seed 明确认可其方法学贡献。
- Q2 比最笨合理基准强多少：三家一致认为明显强于口头差异清单与朴素读数。具体包括 2003 年死亡前年比 10.9% 对 3.69% 的区间分离 7.126 个百分点为允许舍入界的 75.9 倍，2024 至 2025 年率降的分子与分母分解（+3.05% 与 -5.86% 与 -2.99%），27 个起点窗口 -27.78% 至 +35.42%，ILOSTAT 19/27 年一致与 LFS 覆盖 36.67% 至 78.79% 的外部基准，以及 8102 与 1514 的指标比 2.578。
- Q3 结论是否超证据：三家一致认为无实质超证据。无因果化措辞，D 明确为会计恒等式，趋势区间已标 non-inferential，156,660 缺口明确不等同平台工人人数，2018 跳升保持未解释，2003 断点保持未解决，迁移表述为有条件适用。DeepSeek 建议 L163 的 explains 改 accounts for（列 P2）。GLM 明确写无过度推断与普遍化，Seed 明确写结论相称。
- Q4 目标刊是否送审与接收：DeepSeek 与 GLM 认为 JAS 可能送审，框架形式化程度达到应用统计方法论文水平，风险是部分审稿人可能视为常规数据质量检查，稿件已用适用条件与三条 JAS 方法学文献回应，篇幅、结构、文献与匿名均合规。Seed 判定 Accept，认为六算子框架开发充分、真实应用与限制诚实、范围与格式全部满足。三家均核对摘要 182 词、关键词 6、20 条文献含 3 条 JAS 自引、4 表 3 图、匿名与 AI 披露，格式合规。

## 三、v1.2 修订 A 至 D 核验

- A（admissible rounding bound 与舍入口径）：三家均确认 L43 写出 B_t = h/2 + max(|c_hat_t - inf(I_t)|, |sup(I_t) - c_hat_t|)、2003 年死亡单元 0.0939、52 个一致计数单元上限 0.1178，L81 写出 133 个印刷可复算单元与两个 2002 空白复算值 -5.20% 与 -22.45%，L107 写出 g = 156,660/22,754,436 = 0.6885% 与 1/(1-g) = 1.0069325，L123 参考人数顺序为 2024 年 21,420,560 与 2025 年 22,754,436，L163 与表 1 R 行同步 0.0939。三家同时指出 L43 未写明 c_hat_t 的舍入精度：精确 c_hat = 3.6852% 时 B_t = 0.0891、倍数约 80.0，只有 c_hat 取两位小数 3.69% 时 B_t = 0.0939、倍数 75.9。核对 U1 源码：`rec = yoy_recomputed_from_levels`（阶段 2 面板中存为 3.69），`bound = 0.05 + max(|rec - lo|, |hi - rec|)`，U1-R-03 断言 recomputed == 3.69，故 0.0939 确实按两位小数复算值计算，属定义句未写明口径，列 P1-1 接受并在 v1.3 补写，不改任何数值与结论。
- B（迁移性措辞）：三家均确认 L161 与 L173 改为 under the stated conditions，全文 transferable 与 transfer 0 命中，无已演示迁移的强表述。
- C（方法学定位）：三家均确认摘要与 L11 改为 formalise a measurement-audit framework 与 six-operator measurement-audit protocol，novel 与 statistical measurement-audit method 0 命中。
- D（区间标签）：三家均确认 L65、表 4 标题 L295 与表 4 注 L305 写明 descriptive trend bounds 与 non-inferential，全部区间数值未改。
- 已接受 P2 项：三家均逐项确认 approximately the printed 10.9%（L85）、break pending official explanation（L157）、The 2003 death change remains unresolved.（L169）、表 1 not Cohen's kappa（L246）、表 3 注平台工人表述（L293）、(ILOSTAT, 2026) 与 unrounded values（L125）、from unrounded endpoints（L305）、扩展 AI 声明（L191）、1 节 common operator set（L17）均在位。

## 四、P1 逐条裁决

| 编号 | 来源 | 问题 | 裁决 | 处理与理由 |
|---|---|---|---|---|
| P1-1 | GLM P1-1，DeepSeek P2-1 | L43 的 B_t 定义未写明 c_hat_t 舍入精度，精确值 3.6852% 得 0.0891 与 80.0 倍，两位小数 3.69% 得 0.0939 与 75.9 倍 | 接受，列 v1.3 必改 | 核对 U1 源码确认 0.0939 按两位小数复算值 3.69 计算。v1.3 在 L43 补一句 c_hat_t the change recomputed from levels and rounded to two decimals，不改任何数值、区间、结论与字数结构。两种口径下 7.126 均远超允许界（0.0891 或 0.0939），2003 年异常结论不变 |
| P1-2 | GLM P1-2 | 有条件迁移表述未在第二套系列上演示，建议补一个跨系列示例或算子与数据要求对照表 | 不采纳为 P1，保留为未来工作建议 | v1.1 轮已裁决 P1 B 为按措辞校准处理，即删除已演示迁移的强表述而不新增第二套应用。稿件明确写 can be applied under the stated conditions，未声称已演示迁移。2.4 节已逐条写出各算子数据要求与适用条件，表 1 已列统计量、判定规则与结果。新增第二套系列应用将超出 JAS 20 页额度与本文审计对象范围 |

## 五、P2 逐条裁决

| 编号 | 来源 | 问题 | 裁决 | 处理与理由 |
|---|---|---|---|---|
| 1 | DeepSeek P2-2 | L69 写 R5 容差 0.04 至 0.50，L81 写 from 0.05 to 0.50 | 接受，列 v1.3 措辞澄清 | 按 U3 冻结结果，阈值 0.04 时超差 11 个单元，0.05 至 0.50 仅剩 2003 年死亡前年比 1 个单元，v1.3 写清 R5 在 0.05 至 0.50 只标该同一单元，0.04 时另有 10 个单元超 0.04 容差 |
| 2 | DeepSeek P2-3，Seed P2-3 | L109 称 2025 年报脚注，L293 称平台工人说明仅见于 2025 与 2026 季报，来源表述需统一并精简重复 | 接受，列 v1.3 | v1.3 核对冻结源文件后统一脚注归属表述，并精简表 3 注重复句，不影响 156,660 缺口不等同平台工人人数的结论 |
| 3 | DeepSeek P2-4 | L163 explains 建议改 accounts for | 接受，列 v1.3 | 改为 accounts for，避免因果动词读法，数值与句意不变 |
| 4 | DeepSeek P2-5 | 摘要 0.69% 与 156,660 表述重复 | 不采纳 | 该句为 U4 预写摘要结论句，百分比与人数并列说明缺口，摘要 182 词在 200 词上限内，属风格偏好非缺陷 |
| 5 | Seed P2-1 | L85 approximately the printed 10.9% 建议改约等号 | 不采纳 | 该表述为 v1.1 轮接受的 P2 方案，正文用语比符号更清楚，无证据冲突 |
| 6 | Seed P2-2 | L157 break 指代不明，建议改 2003 death cell | 接受，列 v1.3 | 改为 the 2003 death cell pending official explanation，语义更明确 |
| 7 | Seed P2-4 | L81 建议加逗号 | 不采纳 | 可读性偏好，不改变含义 |
| 8 | GLM P2-1 | L81 the 2002 accident fatality rate and deaths 应为 rate change and death change | 接受，列 v1.3 | 2002 两行水平值已印出，空白为前年比，改后准确 |
| 9 | GLM P2-2 | L163 42.11 百分点未写 unrounded | 接受，列 v1.3 | 补 unrounded 限定，与 L125 一致 |
| 10 | GLM P2-3 | -22.45% 需 2001 年水平约 1.47，正文不可见 | 部分接受 | 已核冻结面板 2001 年事故死亡率 1.47，1.14 除 1.47 减 1 等于 -22.45%。v1.3 在表 2 注补出该水平并标明来源，便于核对复算值 |
| 11 | GLM P2-4 | 11.06% 与印刷 10.9% 差 0.16 百分点，建议写出残差 | 不采纳 | 正文已给 2,701 除 2,432 得 11.06% 与 approximately the printed 10.9%，残差可由所给数直接读出，补写增加字数且不改变三种解释仍开放的判断 |
| 12 | GLM P2-5 | L81 maximum 2.647 around 0.39 per 10,000 未指明单元 | 接受，列 v1.3 | 按 U1 结果在 v1.3 注明对应单元（率序列最大允许界所在单元），不改数值 |
| 13 | GLM P2-6 | L85 2003 under-300 句建议改写为 under-300 levels 0.92% to 1.02% give +10.87%, printed 10.9% | 接受，列 v1.3 | 改写更直接，数值不变 |
| 14 | GLM P2-7 | L27 R1 至 R9 pre-specified 与 R5 至 R9 extend an earlier version 需区分 | 接受，列 v1.3 | 改为 R5 至 R9 在本审计计划预先锁定并扩展早期版本，消除两种口径并列的歧义 |
| 15 | GLM P2-8 | L125 0.65 加 5.40 得 6.05 对 6.04 | 不采纳为错误 | 未取整分量为 0.645 与 5.395 相加得 6.04，L125 已带 unrounded values 限定。v1.3 可微调措辞为 from unrounded components，不改数值 |
| 16 | GLM P2-9 | 提交前公开仓库 L183 需在门 C 查身份泄漏 | 接受，列为门 C 检查项 | 不属稿件正文缺陷，v1.3 后门 C 与公开仓库匿名回读时逐项扫描身份词与作者名 |

## 六、复核方计算误差与误读记录

- Seed 写 2025 LFS 就业 29,174,000 与 22,754,436 相除约 78.79%，实际 22,754,436 除 29,174,000 等于 77.99%，按 78.79% 反推分母约 28.88 百万。主稿 78.79% 与 U2 冻结数据一致，属复核方举例数字之误，不计稿件问题。
- Seed 把摘要位置写为 L1，实际摘要在 L5，标题在 L1，属定位小误。
- DeepSeek 与 GLM 关于 c_hat 精度的算术均核对正确：精确 3.6852% 得 B_t = 0.0891，7.126 除 0.0891 等于 79.98 约 80.0，两位小数 3.69% 得 0.0939，7.126 除 0.0939 等于 75.88 印作 75.9。
- GLM 把 78.79 减 36.67 得 42.12 与主稿 42.11 对比，已核为未取整值差异，L125 已有 unrounded values 限定，L163 缺限定已列 P2 第 9 项并接受补写。

## 七、门 B v1.2 结论与下一步

- 三家不同厂商全部有效回复，3/3 明确 No P0 remains，P0 合计 0，含 1 家 v1.1 轮未参与的新厂商 ByteDance Seed-OSS-36B-Instruct，门 B v1.2 复评达到 P0 清零标准。
- P1 合并为两条：P1-1（c_hat 舍入精度定义句）接受，列 v1.3 必改，属文字澄清，不改任何数字、区间、口径、假设、结论强度、4 表 3 图 20 条文献与 319 行结构。P1-2（补第二套系列演示）不采纳为 P1，理由已写明并保留为未来工作建议。
- P2 合并为 16 项：接受 10 项（第 1、2、3、6、8、9、10、12、13、14 项，其中第 10 项部分接受），不采纳 5 项（第 4、5、7、11、15 项按风格或非错误处理，第 15 项可微调措辞不改数值），第 16 项转为门 C 检查项。
- 门 B 复评结论：v1.2 稿 P0 清零。按质量标准第十三节第 4 条 P1 改完或写明理由，v1.3 小修落实 P1-1 与接受的 P2 措辞，重建数字对账与 STROBE 与门 A 并复核后闭合门 B，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、Title Page 与 Cover Letter 与投稿包与投稿系统填报信息表，最后按 SAGE ScholarOne 提交。
- 审核期间未改 `Manuscript_en_v1_2_JAS.md`（哈希 1daebc32… 与提示词冻结哈希一致），未改 v1.1 稿与 v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。

## 八、证据清单

- 提示词与回复：`阶段3-B-韩国工作事故统计测量审计/gateB_kr_v1_2_JAS_prompt_{deepseek,glm,seed}.txt`、`gateB_kr_v1_2_JAS_{deepseek,glm,seed}_{raw.json,text.txt}`、`gateB_kr_v1_2_JAS_meta.json`。
- 脚本：`论文流水线/_src/round027_korea/stage3/retreat_r07/build_gateB_kr_v1_2_JAS_prompt.py`、`run_gateB_kr_v1_2_JAS_all.py`、`collect_gateB_kr_v1_2_JAS_meta.py`，调用器 `论文流水线/_src/round027_czech/stage3/run_gateB_vendor_cz.py`（密钥运行时从本机凭据读取，未写盘未输出）。
- 稿件：`Manuscript_en_v1_2_JAS.md` 审核前后 SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`，未变。
