# U14：JAS v1.2 STROBE 清单、补充表 S1 至 S6 与门 A 校样重建（2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象

- 目标稿：`Manuscript_en_v1_2_JAS.md`（319 行、54,620 字节、SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`，正文 5,522 词，摘要 182 词）。
- 冻结基线：v1.1 稿（54,407 字节、`aea4b9f6…`）、v1 稿（65,033 字节、`40fafacb…`）、v0.6 稿（36,528 字节、`97e8f5f1…`）、U1 至 U6 JSON、创新性评估与目标刊推荐均未改。

## 二、STROBE v1.2 清单

- 输出 `STROBE_checklist_en_v1_2_JAS.md`（15,530 字节、SHA-256 `c0f4d0c9d96ac37d5ffb59563492a2d401f3b61fccaa504b67abc0db221d7cb0`），构建脚本 `_src/round027_korea/stage3/retreat_r07/build_u14_strobe_supp_v1_2_JAS.py`，结果 `build_u14_strobe_supp_v1_2_result.json`（112 项断言 0 失败 PASS）。
- 34 个 STROBE 子项逐项锚定 v1.2 行号，状态 Reported 33、N/A 1（6b）、Partial 0，适用覆盖 33/33（100%）、全部 33/34（97.1%）。
- 相对 v1.1 的两处纠正与更新：1b 条由旧稿遗留的 199 words 改正为 v1.2 的 182 words（v1.1 稿实际为 185 words，属旧遗留错误），全表改引 `Manuscript_en_v1_2_JAS.md` 与当前 SHA-256，列头与说明同步 v1.2。
- 结构计数复核：摘要 182 词不超过 200 词上限、关键词 6、文献 20、表 4、图注 3，行号锚点全部命中，新增 4 项 v1.2 专项断言（框架措辞与 admissible bound 0.0939 与 0.1178、182 words 与 199 words 清零、transferable 与 novel 0 命中、文件指针与旧指针清零）。

## 三、补充表 S1 至 S6 v1.2

- 输出 `Supplementary_Tables_S1_S6_Korea_JAS_v1_2.md`（27,989 字节、SHA-256 `415ead9ae746e955c50536d5113ede8e9afb44b29a5217fe58370f8a6e629c97`），S1 至 S6 全部数值自冻结的 U1 至 U3 JSON 与源 CSV 复算一致（S1 28 年 11 列、S4 面板 A 与 B 全部窗口、S5 面板 A 至 D、S6 面板 A 至 G 关键值），S1 至 S6 表格数值零改动，仅伴随稿指针改为 v1.2（319 行、54,620 字节、SHA-256 `1daebc32…`）。
- 关键值复核通过：22,597,776 对 22,754,436 差 156,660（0.6885%）、1/(1-g) = 1.0069325、-2.99% 与 +2.39% 差 5.38 个百分点、+4.76% 差 5.54 个百分点、隐含 2025 年参保人数 22,074,560、盈亏平衡死亡数 151,661.47、HAC 宽比 1.39 至 1.60、R5 容差网格 0.05 至 0.50 单一离群单元。

## 四、门 A v1.2 校样、核验与逐页目检

- 校样：`GateA_proof_Manuscript_en_v1_2_JAS.docx`（1,693,210 字节、SHA-256 `8d8f81bc…`）与 `.pdf`（818,879 字节、`264410fc…`），31 页，构建脚本 `build_gate_a_proof_korea_v1_2_JAS.py`，元数据 `gate_a_proof_korea_v1_2_meta.json`。
- 独立核验：`verify_gate_a_proof_korea_v1_2_JAS.py` 95 项断言 0 失败 PASS，结果 `verify_gate_a_proof_korea_v1_2_JAS_result.json`。行号连续 2 至 614 共 613 个，页脚 Page X of 31 每页 1 次，4 表 216 非空单元格与 Markdown 逐格一致，3 幅图在 p29 至 p31 与图注同页，无文本越界，无近空白页。
- 20 页门槛：题名至 5. Conclusions 为 p1 至 p20 共 20 页，Declarations 同页起于行 470，References p21 至 p24，Tables p25 至 p28，Figure legends p29 至 p31，符合双倍行距稿面口径的不超过 20 页门槛，官方模板未取得留阶段 6 终检记录。
- 逐页目检：`render_gate_a_pages_korea_v1_2_JAS.py` 110 dpi 渲染 31 张并拼 16 张两页版图，全部 read_image 逐页看完，结论 PASS，详见 `门A_逐页目检记录_en_v1.2_JAS_2026-12-31.md`。

## 五、门禁与边界

- 新文档与主稿均过 writing_check（破折号 0 分号 0）、gate_text（FAIL 0 与 WARN 0）、writing-gate（无阻断项）、check_correspondence_email PASS、paper_quality_gate PASS 100/100，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_2_JAS.md`（`1daebc32…` 未变）与其他稿件、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 B v1.2 至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
