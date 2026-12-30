# 门 C 机械检查、writing-gate 与质量门禁记录 · Journal of Applied Statistics 改投版 v1.3（2026-12-31）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

- 稿件：`Manuscript_en_v1_3_JAS.md`（319 行，LF 字符 54,611，磁盘字节 54,934，SHA-256 6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c）
- 配套材料：`Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md`、`STROBE_checklist_en_v1_3_JAS.md`、`GateA_proof_Manuscript_en_v1_3_JAS.docx` 与 `.pdf`、`数字对账_en_v1.3_JAS_2026-12-31.md`、`门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md`、`对抗自审_JAS_v1.2_20261231.md`、`创新性评估.md`、`目标刊推荐_改投_JAS_20261231.md`、`退稿处理记录_R-07_20261231.md`、`论证链自检.md` 与 `AI使用记录.md`，共 12 件
- 工具：`gate_text.py`、`writing-gate.py`、`writing_check.py`、`paper_quality_gate.py`
- 运行脚本：`_src/round027_korea/stage3/retreat_r07/run_gateC_v1_3_JAS.py`
- 校验脚本：`_src/round027_korea/stage3/retreat_r07/check_gateC_en_v1_3_JAS.py`
- 校验结果：`_src/round027_korea/stage3/retreat_r07/check_gateC_en_v1_3_JAS_result.json`
- 汇总：`_src/round027_korea/stage3/retreat_r07/gateC_v1_3_JAS_summary.json`

## 一、四项检查结果

| 工具 | 输出 | 结果 |
|---|---|---|
| gate_text（12 件） | `_src/round027_korea/stage3/retreat_r07/logs/gate_text_gateC_v1.3_*.txt` | 12 件均 FAIL 0 与 WARN 0，结论可交付 |
| writing-gate（12 件） | `_src/round027_korea/stage3/retreat_r07/logs/writing_gate_gateC_v1.3_*.txt` | 9 件 PASS 且无阻断项无警告项，3 件 PASS_WITH_WARN 且无阻断项，12 件均无阻断项 |
| writing_check（11 件 Markdown） | `_src/round027_korea/stage3/retreat_r07/logs/writing_check_gateC_v1.3_*.txt` | 11 件全部通过，破折号 0，分号 0，省略号 0，AI 腔词无 |
| paper_quality_gate | `Quality_gate_report.md` 与 `_src/round027_korea/stage3/retreat_r07/logs/paper_quality_gate_v1.3.txt` | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，2026-12-31 04:52 生成 |

### 1.1 writing-gate 明细

| 文件 | 字数 | AI 率 | 防御性命中 | AI 腔命中 | 判定 |
|---|---:|---:|---:|---:|---|
| `Manuscript_en_v1_3_JAS.md` | 54,611 | 25.6（low） | 1 | 0 | PASS |
| `Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md` | 27,989 | 65.3（medium） | 0 | 0 | PASS_WITH_WARN（AI 率警告） |
| `STROBE_checklist_en_v1_3_JAS.md` | 15,530 | 60.7（low） | 8 | 0 | PASS_WITH_WARN（AI 率警告） |
| `GateA_proof_Manuscript_en_v1_3_JAS.docx` | 53,949 | 20.1（low） | 1 | 0 | PASS |
| `数字对账_en_v1.3_JAS_2026-12-31.md` | 4,576 | 51.8（low） | 0 | 0 | PASS |
| `门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md` | 5,066 | 57.2（low） | 1 | 0 | PASS |
| `对抗自审_JAS_v1.2_20261231.md` | 8,563 | 52.3（low） | 2 | 0 | PASS |
| `创新性评估.md` | 11,355 | 45.4（low） | 0 | 0 | PASS |
| `目标刊推荐_改投_JAS_20261231.md` | 27,406 | 54.3（low） | 2 | 0 | PASS |
| `退稿处理记录_R-07_20261231.md` | 4,669 | 53.9（low） | 0 | 0 | PASS |
| `论证链自检.md` | 49,697 | 50.2（low） | 6 | 0 | PASS_WITH_WARN（5 处 limitation_marker 警告） |
| `AI使用记录.md` | 24,473 | 52.9（low） | 1 | 0 | PASS |

- 阻断项：12 件均无阻断项。3 件 PASS_WITH_WARN 的警告均为非阻断提示，分别是补充表 AI 率 65.3（medium）偏高警告、STROBE 清单 AI 率 60.7（low）偏高警告，以及论证链自检 L51、L59、L74、L80、L114 的 5 处 limitation_marker 提示，三件均为补充材料或内部工作记录用途，逐条判断后保留。
- gate_text 12 件均 FAIL 0 与 WARN 0，结论可交付。主稿口径清单提示项为样本量、种子与比例口径两类，已在数字对账 507 项断言中逐项覆盖，见第三节。

### 1.2 writing_check 与 paper_quality_gate 说明

- writing_check 对 11 件 Markdown 全部通过（破折号 0，分号 0，省略号 0，AI 腔词无）。`GateA_proof_Manuscript_en_v1_3_JAS.docx` 为二进制校样，writing_check 不适用，其文字与主稿 Markdown 一致，已由 `verify_gate_a_proof_korea_v1_3_JAS.py` 116 项断言核验。
- `paper_quality_gate.py` 读取阶段 3 目录的 `创新性评估.md`（实质自评 38/40，达到改投目标不低于 36/40 与脚本阈值 ≥34），报告创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，2026-12-31 04:52 重写 `Quality_gate_report.md`。

## 二、结构与内容核验

- 319 行，LF 字符 54,611，磁盘字节 54,934。SHA-256 `6640bd32…` 与数字对账、STROBE v1.3、门 A v1.3、门 B v1.2 记录一致。
- 非结构单段摘要 182 词，不超过 JAS 200 词上限且无结构式标题。关键词 6 个，不超过 6 个上限。
- 正文 5,562 词，分 5 节与 25 个二级小节。题名至 Conclusions 5,775 词，20 页双倍行距门槛由门 A v1.3 校样 31 页中题名至 Conclusions p1 至 p20 核验达标。
- 20 条作者年制文献全部被引，含 Journal of Applied Statistics 本刊自引 3 条（Xu 2022、Diop and Kengne 2024、Yang 2026，达到不少于 3 条要求），无 OEM 自引残留。
- 表 4 幅（Table 1 至 Table 4）与图注 3 条（Figure 1 至 Figure 3）。Supplementary Table S1 至 S6 全部被引。
- 声明区齐全，含单一作者 Authors' contributions 与 Use of artificial intelligence 披露，匿名主稿不写作者姓名，身份 token 0 命中，无中文字符，无旧刊名称残留，causal 计数 5 均为边界否定句。
- 分节结构：摘要、关键词、正文 1 至 5 节、Declarations、References、Tables、Figure legends，顺序正确。

## 三、口径核对

- gate_text 口径清单提示项（样本量与口径）已在 `数字对账_en_v1.3_JAS_2026-12-31.md` 507 项断言中逐项覆盖：133 个印刷可复算单元 132 一致与 2003 年死亡前年比唯一异常 7.126 个百分点对允许界 0.0939、2024 至 2025 年分子分母分解 +3.0531% 与 -5.8620% 与净 -2.9879%、分项缺口 156,660 与因子 1.0069325、三步断点 kappa、ILOSTAT 19/27 一致与 LFS 覆盖 36.67% 升至 78.79%、不确定性区间与 R5 至 R9 稳健性、表 2 与表 3 逐格与摘要与结论一致。
- 数字对账 507 项断言 0 失败 PASS（`check_numbers_en_v1_3_JAS_result.json`）。
- STROBE v1.3 清单 34 子项 Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者），适用子项覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%，达到 95% 门槛。
- 门 A v1.3 校样 116 项断言 0 失败 PASS，31 页 110 dpi 逐页目检 PASS，题名至 Conclusions p1 至 p20 达标 20 页门槛，官方模板口径页数留阶段 6 终检如实记录。
- 门 B v1.2 复评 3 家不同厂商（DeepSeek deepseek-v4-pro、智谱 GLM-5.3、字节跳动 Seed-OSS-36B-Instruct 新厂商）均 No P0 remains，P0 清零，v1.3 已落实采信的 P1-1 与接受的 P2 措辞。
- `check_en_v1_3_JAS.py` 337 项断言 0 失败，`build_u16_strobe_supp_v1_3_JAS.py` 115 项断言 0 失败。
- 结构核验由 check 脚本逐项断言：摘要 182 词、关键词 6、正文 5,562 词、20 条文献全部被引、3 条 JAS 自引、4 表 3 图、S1 至 S6 全被引、身份 token 0 命中。

## 四、版本边界与单据

- 前序版本冻结：`Manuscript_en_v1_3_JAS.md`（6640bd32…，未改）、`Manuscript_en_v1_2_JAS.md`（1daebc32…）、`Manuscript_en_v1_1_JAS.md`（aea4b9f6…）、`Manuscript_en_v1_JAS.md`（40fafacb…）、`Manuscript_draft_v0.6.md`（97e8f5f1…）、STROBE v1 至 v1.3、数字对账 v1 至 v1.3、门 A v1 至 v1.3 校样与记录、门 B v1.1 与 v1.2 记录、Supplementary Tables S1 至 S6、创新性评估、目标刊推荐、退稿处理记录的哈希全部未变。
- 本记录未改稿件与任何冻结文件，paper_quality_gate 只更新 `Quality_gate_report.md`。
- 新版手册两项阶段 3 文件在位并已同步门 C 状态：`论证链自检.md` 与 `AI使用记录.md`。
- 未改原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。

## 五、结论

门 C 机械检查 12 件 FAIL 0 与 WARN 0，writing-gate 12 件均无阻断项（9 件 PASS，3 件 PASS_WITH_WARN），writing_check 11 件通过，paper_quality_gate PASS 100/100。v1.3 稿件无需改动。下一步公开仓库同步 v1.3 材料并做匿名回读一致核验，随后制作阶段 6 投稿材料（Title Page、Cover Letter、投稿包与检查记录，按 2026-12-30 用户令（四）单一作者 the sole author 兼通讯作者）与终检。
