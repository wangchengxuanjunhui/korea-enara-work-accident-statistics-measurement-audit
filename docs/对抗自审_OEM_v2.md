# 对抗自审记录（Gate B v2 复评）· 韩国 e-나라지표 1514 工作事故统计 1998–2025 测量审计

> 日期：2026-12-29 ｜ 候选：round-027 候选 2（P1，韩国 e-나라지표 1514 산업재해 현황 1998–2025 测量审计）｜ 目标刊：Occupational and Environmental Medicine（OEM，Original research）｜ 复评对象：`Manuscript_draft_v0.3.md`（43,933 字节，SHA-256 `357a29347e56e509d005bc185dd49d2bd1e1c432b2080388d312abc8feef65e3`，273 行）与 `STROBE_checklist_en_v3_Korea.md`（12,045 字节，SHA-256 `33840159c5c8856fc49eb1aa07b4d0335da670d1fb6c41d0dbeaf55a9ba9982a`）｜ 结束状态：四家独立复评，全部 P0 none 且 P0_REMAINS no，v1 唯一 P0 由原提出方 GLM 明确确认清零，新厂商 ByteDance Seed 独立复核亦判无 P0，P0 清零达成，v2 全部 P1/P2 已在 v0.4 处理

## 一、门 B v2 复评设计

- 新建 `_src/round027_korea/stage3/build_gateB_prompt_kr_v2.py`，以 v0.3 与 STROBE v3 生成四份独立 prompt，含 v1 修订要点、OEM 收录与分区与周期与 APC 信息、Aims & Scope 原文、Original research 硬项、更新后的研究摘要与门禁证据、复评角色分工与四问。四份 prompt 分别 81,705、82,182、81,653、81,188 字符，身份串断言 0 命中，元数据 `gateB_kr_v2_prompts_meta.json`。调用脚本沿用 `run_gateB_vendor_kr.py`，并行启动器 `run_gateB_kr_v2_all.py`。
- 四家不同厂商独立作答：DeepSeek deepseek-v4-pro（对抗复评，v1 原审）、Zhipu GLM-5.3 经 SiliconFlow（复核复评，v1 提出 P0 的原审）、ByteDance Seed-OSS-36B-Instruct 经 SiliconFlow（未参加 v1 的新厂商，独立对抗）、Moonshot Kimi-K2.6 经 SiliconFlow（独立对抗复评，v1 原审）。全部 ok=true 且 finish_reason=stop，原始回复、文本与元数据存阶段 3 目录（`gateB_kr_v2_meta.json`）。

| 键 | 厂商与角色 | 模型 | 耗时秒 | 文本字符 | 文本 SHA-256 前 16 位 | prompt SHA-256 前 16 位 |
|---|---|---|---:|---:|---|---|
| deepseek | DeepSeek，对抗复评 | deepseek-v4-pro | 257.3 | 5,590 | c78cebad06ee3de9 | c5fe34d3c6ac0a31 |
| glm | 智谱，复核复评 | zai-org/GLM-5.3（SiliconFlow） | 588.4 | 12,429 | 399b6fa8656b45f2 | d767e5bcfaa28ddf |
| seed | ByteDance，新厂商独立对抗 | ByteDance-Seed/Seed-OSS-36B-Instruct（SiliconFlow） | 100.1 | 5,156 | e3f4b75544bb999f | 10cc6f049cb9d6af |
| kimi | Moonshot，独立对抗复评 | Pro/moonshotai/Kimi-K2.6（SiliconFlow） | 700.6 | 3,754 | b0fd0ac16a8cdeef | 8b1f177961e83040 |

## 二、四家独立复评结论汇总

| 厂商 | 总体建议 | P0 | P0_REMAINS | P1 条数 | P2 条数 | 适配判断 |
|---|---|---|---:|---:|---:|---|
| deepseek | Minor revision | none | no | 0 | 5 | clear fit |
| glm | Minor revision | none | no | 1 | 9 | clear fit |
| seed（新厂商） | Minor revision | none | no | 1 | 3 | clear fit |
| kimi | Accept | none | no | 0 | 1 | clear fit |

- P0 清零确认：四家全部明确 P0 none 与 P0_REMAINS no。原提出 P0 的 GLM 复核逐项确认 v1 最大单年增幅虚假最高级已在 Results 与 Discussion 两处完全删除，且未出现 first、most、unprecedented 等替代最高级，同时重算 60 余项数字（全部窗口变化、2003 年三角反推、2024 至 2025 完整分解、规模复算、闭合、8102 对照、2014 与 2015 与 2018 台阶、采矿业、制造业加建筑业死亡 1,107 人占 49.24%）全部复现，摘要与结果与表与讨论一致。DeepSeek 确认 v1 P1-1 至 P1-4 已修，Kimi 确认 v1 P1-1 与 P1-2 与 P2 已修，新厂商 Seed 独立判断无 P0 与无致命算术错误。满足质量标准中复评至少 2 家且含至少 1 家与原审不同厂商并确认 P0 清零的要求。
- 四问要点：四家一致认为贡献是一份可复现的跨源测量审计，量化了 2025 年率降的分母驱动机制、156,660 人分项分母缺口、2003 年死亡前年比不可复现单元、2018 年与通勤事故排除方向相反的跳升、指标 8102 对 1514 的 2.6 倍差异，明显优于最笨合理基准，结论强度未超证据，全部判 clear fit。

## 三、v2 的 P1 逐条裁决与 v0.4 处理

| 编号 | 来源 | 意见 | 裁决 | 理由与 v0.4 处理 |
|---|---|---|---|---|
| B1 | GLM v2 P1-1 | 新颖性声明所依赖的文献检索仅在 Limitations 简述，缺日期、检索式与筛选标准，且未说明未查韩语数据库 | 成立 | v0.4 Methods 增一句写明检索日期 2026-12-29、覆盖 OpenAlex、Crossref、PubMed 与 Europe PMC、题录与摘要筛选，Limitations 改为明确列出 Scopus、Web of Science、Embase、CNKI 与韩语数据库未检索，Data availability 增写检索式与筛选日志随仓库公开 |
| B2 | Seed v2 P1 | 2003 年 10.9% 不可复现，应说明不用于序列性分析 | 成立 | v0.4 Discussion 在 hard break 句加 `do not use it for short-term changes`，原有 use published levels across the splice 与 do not interpolate 保留 |

## 四、v2 的 P2 逐条处理

| 编号 | 来源 | 意见 | 处理 |
|---|---|---|---|
| C1 | Kimi v2 P2 | Table 3 注 `employed denominator` 应为 `insured` | 成立，v0.4 改 `The 2024 insured denominator for the size recomputation` |
| C2 | GLM v2 P2-1 | `concentrated in larger establishments` 需限定语，300 人以上率降主要是参保人数增 12.21% 与受害者降 1.27% | 成立，v0.4 Results 改指向 Table 3 note，Table 3 注写明 insured employment rose 12.21% while victims fell 1.27% |
| C3 | GLM v2 P2-2 | 采矿业总参保 8,931 人未在正文出现 | 成立，v0.4 Results 句尾加 `total mining 8,931 insured` |
| C4 | GLM v2 P2-3 | 2017 至 2024 年 +39.58% 在 A2 计算但 Results 未报 | 成立，v0.4 Table 2 注写明 `The 2017-2024 injury rate change was +39.58%` |
| C5 | GLM v2 P2-4、DeepSeek v2 P2-2 | 2002 年两个空单元复算值未写进正文 | 成立，v0.4 Table 2 注写明 -5.20%（死亡）与 -22.45%（事故死亡率）复算值并注明印为空白 |
| C6 | GLM v2 P2-5 | `printed ratio is 2.6` 来源有歧义，未点名五个一致值 | 成立，v0.4 Results 改 `The ratio of the printed values is 2.6 and of the recomputed values is 2.58`，Table 2 注点名五个 2025 年值 |
| C7 | GLM v2 P2-6 | 指标页称死亡基准断点自 2002 起，但表列死亡行为 2003 年切换，应正面写出该元数据矛盾 | 成立，v0.4 Table 2 注加一句写明指标页日期与表列切换年的差异 |
| C8 | GLM v2 P2-7 | 2018 年应加 2002 至 2003 年 +16.88% 背景并说明未作正式断点检验 | 成立，v0.4 Table 4 注加 `No formal break test was performed` 与 2018 年 +12.50% 小于 2002 至 2003 年 +16.88% |
| C9 | GLM v2 P2-8 | Table 3 注措辞与 2013 基准来源文档应澄清 | 成立，v0.4 改 `The 2024 insured denominator`，Limitations 改 `the 2013-2014 comparison came from the 2014 report` |
| C10 | GLM v2 P2-9 | 提交前收尾：正文余量仅 10 词、语言精修不得加长或改数字、转 Word 与 600 dpi 图、核对 refs 10 至 14 URL、门 A 与门 C、仓库回读、Title Page 与 Cover Letter | 计划内，列入下一步 |
| C11 | DeepSeek v2 P2-1 | `without auditing breakpoints` 超出只读题录摘要的证据 | 成立，v0.4 改 `without breakpoint audits in the abstracts reviewed` |
| C12 | DeepSeek v2 P2-3 | `documents no other coverage change` 为绝对缺席断言 | 成立，v0.4 改 `does not state another coverage change` |
| C13 | DeepSeek v2 P2-4 | 2010 年报 `2,200 deaths and 0.97 per 10,000` 指标歧义 | 成立，v0.4 改 `2,200 deaths and an accident fatality rate of 0.97 per 10,000` |
| C14 | DeepSeek v2 P2-5 | `attributes the rise` 带轻微因果措辞 | 成立，v0.4 改 `states that increases occurred across injury types, establishment sizes and regional labour offices, without a causal explanation` |
| C15 | Seed v2 P2-1 | 未点名文献数据库 | 成立，v0.4 Methods 明确 OpenAlex、Crossref、PubMed 与 Europe PMC |
| C16 | Seed v2 P2-2 | 156,660 缺口也可能来自其他未分配参保群体 | 成立，v0.4 Table 3 注加 `may reflect platform workers or other unallocated insured groups` |
| C17 | Seed v2 P2-3 | STROBE 第 6b 项注细胞层枚举应更明确 | 已满足，STROBE v3 与 v4 的 6b 注已逐一列出 280 格、278 数值、2 空、10 行业行、6 规模行、24 季度值与 14 历史文件且无一排除，无需再改 |

### 不成立的提法（逐条记录）

- GLM v2 建议在正文报告全部历史年度文件逐年表或重跑 R1 至 R4 之外另加检验，本稿已有 238 项对账与 Table S1 全 28 年序列，未新增超出描述性定位的正式检验，按描述性设计不采纳。
- GLM v2 提到「未直接检验 PNG 内 −4.10%」，图件核验记录 94 项 0 失败与 2014 年报原文均支持，不成立。

## 五、v0.4 修订与复核

- 新建 `_src/round027_korea/stage3/build_manuscript_v04_kr.py`，以 22 处定点替换从 v0.3 生成 `Manuscript_draft_v0.4.md`（44,744 字节，273 行，SHA-256 `408c6e5d46dc24b6c95cdd4073e040ad19e984398a5810497459df5b0d226309`，摘要 247 词，主文 4,490 词，16 条参考文献首现顺序 1 至 16，本刊自引 3 条 refs 6 至 8 占 18.75%，4 表加 Table S1，3 图）。v0.3 哈希构建前后未变。
- 重建 `STROBE_checklist_en_v4_Korea.md`（12,045 字节，SHA-256 `3d3205ee592f5d38164d8a67cfee08d796db15192e3594cf6f9eb2aed59125b9`，273 行锚点不变，34 子项 33 Reported 与 1 N/A（6b））。
- 新建 `reconcile_stage3_v04_numbers_kr.py` 并运行，268 项显式检查 0 失败，输出 `stage3_v04_numbers_reconciliation.json` 与 `Numbers_traceability_stage3_v04_Korea.md`。检查覆盖 v0.4 全部新增句、删除句、300 人以上参保 +12.21% 与受害者 −1.27% 复算、采矿业 1,520 加 7,411 等于 8,931、2017 至 2024 年 +39.58%、比值 0.99 除以 0.38 与 0.9879 除以 0.3832 等。
- 三项文档门禁 `stage3_v04_doc_gates_kr.json` all_pass true：主稿 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 47.3 low），STROBE v4 与图注、Table S1、数字对账文档全过（AI 率 60.2、16.2、27.1、36.1，均 low）。主稿 AI 率 47.3 仍高于 40 提交前目标，列为下一步语言精修项，修改只动表达不改数字与长度。
- `paper_quality_gate.py` 在本记录落盘后复跑，预期总分 100/100 且结论 PASS 不变。

## 六、未改动范围与下一步

未改 v0.1 至 v0.3 主稿与 STROBE v1 至 v3、对账 v01 至 v03、创新性评估、目标刊推荐、阶段 3 各记录、阶段 1 与阶段 2 全部冻结源与面板、`results_stage2.json`、其他候选目录与投稿包、公开仓库、投稿锁、投稿台账、看板、PENDING.md、期刊登记表与退稿处理车道文件。未投稿，未上锁，未推飞书。

下一步：以 v0.4 为定稿做提交前语言精修把主稿 AI 率压到 40 以下（不改数字、引用、主张强度与 scope，主文不超过 4,500 词），随后重跑 reconcile 与文档门禁、门 A 逐页校样与门 C、建公开仓库并匿名回读一致、补 Title Page 与 Cover Letter 与提交前检查记录与投稿包，按 OEM ScholarOne 填报提交。每轮单次复测 Springer Nature 六入口与 OEM ScholarOne 入口。
