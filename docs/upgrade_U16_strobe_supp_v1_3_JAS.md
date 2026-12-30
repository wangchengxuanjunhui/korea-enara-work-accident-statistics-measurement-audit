# U16：JAS v1.3 STROBE 清单与补充表 S1 至 S6 重建（2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象

- 目标稿：`Manuscript_en_v1_3_JAS.md`（319 行、54,934 字节、SHA-256 `6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c`，正文 5,562 词，摘要 182 词）。
- 冻结基线：v1.2 稿、v1.1 稿、v1 稿、v0.6 稿、U1 至 U15 产物、图件与公开仓库均未改。

## 二、STROBE v1.3 清单

- 输出 `STROBE_checklist_en_v1_3_JAS.md`（15,530 字节、SHA-256 `89669989aab31d5552a74664aee46675d6f4ace39b59aeadce7f9bc6a6d436cc`），构建脚本 `_src/round027_korea/stage3/retreat_r07/build_u16_strobe_supp_v1_3_JAS.py`，结果 `build_u16_strobe_supp_v1_3_result.json`（115 项断言 0 失败 PASS）。
- 34 个 STROBE 子项逐项锚定 v1.3 行号，状态 Reported 33、N/A 1（6b）、Partial 0，适用覆盖 33/33（100%）、全部 33/34（97.1%）。
- 相对 v1.2 的更新：全表改引 `Manuscript_en_v1_3_JAS.md` 与当前 SHA-256，1b 保持 182 words，列头与说明同步 v1.3。v1.3 的 11 行修订未改变 STROBE 锚点结构，行号仍与 v1.3 一致。
- 新增 v1.3 专项断言：R5 容差 0.04 另 10 个单元超差、2025 annual report footnote、log decomposition from unrounded components、2003 death cell 四句新措辞在位，v1.2 三处旧措辞清零，全部行号引用不超过 319 行。

## 三、补充表 S1 至 S6 v1.3

- 输出 `Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md`（27,989 字节、SHA-256 `ffc33f37ea135e9c75e1fed7fb6f87161f0dd3346925322a5a715ff1677ab95b`），S1 至 S6 全部数值自冻结的 U1 至 U3 JSON 与源 CSV 复算一致，表格数值零改动，仅伴随稿指针改为 v1.3（319 行、54,934 字节、SHA-256 `6640bd32…`）。
- 关键值复核通过：22,597,776 对 22,754,436 差 156,660（0.6885%）、1/(1-g) = 1.0069325、-2.99% 与 +2.39% 差 5.38 个百分点、+4.76% 差 5.54 个百分点、隐含 2025 年参保人数 22,074,560、盈亏平衡死亡数 151,661.47、HAC 宽比 1.39 至 1.60、R5 容差网格 0.05 至 0.50 单一离群单元。

## 四、门禁与边界

- 两份新文档过 writing_check（破折号 0 分号 0 省略号 0）、gate_text（FAIL 0 与 WARN 0）、writing-gate（PASS_WITH_WARN，AI 率 60.7 与 65.3，无阻断项，防御性命中 8 与 0，AI 腔 0），日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_3_JAS.md`（`6640bd32…` 未变）与 U1 至 U15 产物、原始数据与阶段 2 结果、STROBE v1.2、补充表 v1.2、门 A v1.2 校样、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 A v1.3 校样与逐页目检并确认题名至 Conclusions 仍不超过 20 页，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
