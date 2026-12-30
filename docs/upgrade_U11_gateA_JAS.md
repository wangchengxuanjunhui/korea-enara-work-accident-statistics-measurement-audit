# U11 JAS 英文升级稿 v1 门 A 校样与逐页目检（2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 目标刊：Journal of Applied Statistics（JAS，Taylor & Francis 与 Routledge，Research Article，SCIE，订阅路线 0 APC）。
- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_JAS.md`，319 行、65,033 字节、SHA-256 `40fafacb1fc0e6ae0c57d9036795d772fb53080774c94581263357ec24f0ecea`，未改。
- 图件：`figures/Figure1_Korea_annual_series_breaks.png`、`Figure2_Korea_rate_decline_denominator_closure.png`、`Figure3_Korea_external_products_rule_steps.png`，三图 600 dpi，构建前后哈希未变。
- 门 A 校样：`GateA_proof_Manuscript_en_v1_JAS.docx`（1,696,147 字节、SHA-256 `a824d356…`）与 `GateA_proof_Manuscript_en_v1_JAS.pdf`（839,120 字节、SHA-256 `2e0c51cc…`）。

## 二、完成内容

- 构建脚本 `_src/round027_korea/stage3/retreat_r07/build_gate_a_proof_korea_v1_JAS.py` 从源稿装配校样，A4 与 2.54 cm 边距、Times New Roman 12 pt、正文与参考文献双倍行距、三线表单倍行距 9 pt、左缘连续行号、页脚 Page X of Y、三幅图各占一页并与图注同页。源稿只读，构建与转换前后 SHA-256 一致。
- 首版 36 页中 Table 2 排在 p30 而表注孤立到 p31。构建脚本对 Table 2 标题设 `page_break_before` 后重建，Table 2 与表注同落 p31，仍为 36 页。行号连续 2 至 733 共 732 个，页脚每页恰 1 次，4 表 216 个非空单元格与 Markdown 逐格一致，3 幅图位于 p34 至 p36。
- 渲染脚本 `render_gate_a_pages_korea_v1_JAS.py` 以 110 dpi 输出 36 张单页并拼 18 张两页版图，18 张全部 read_image 逐页看完，修正 Table 2 断页后复看 p29 至 p34 对应 3 张版图。版式结论 PASS，无溢出、无空白页、无表格丢列、无图注错页。
- 独立核验脚本 `verify_gate_a_proof_korea_v1_JAS.py` 79 项断言 0 失败 PASS（结果 `verify_gate_a_proof_korea_v1_JAS_result.json`），覆盖源稿与三图哈希、输出哈希与字节、页数、行号连续、页脚、表格逐格与表注同页、段落检索、28 个结构锚点、匿名 token、DOCX 内部属性与图片、无近空白页、无越界与 20 页测量。
- 记录：`门A_逐页目检记录_en_v1_JAS_2026-12-31.md`，并同步更新 `论证链自检.md` 与 `AI使用记录.md`。

## 三、20 页上限核对

- JAS 官方 About 页 2026-12-30 快照写明 All papers must be prepared using the Journal's templates，Original research and review articles should not typically be more than 20 manuscript pages。本机 2026-12-31 直连 T&F 页面 403，未取得 JAS 官方模板文件。
- 按本门 A 校样口径（双倍行距、12 pt、连续行号）计，题名至 5. Conclusions 为 p1 至 p25 共 25 页，Declarations 起于 p25，References 为 p26 至 p29，Tables 为 p30 至 p33，Figure legends 为 p34 至 p36。
- 结论：双倍行距稿面正文 25 页，超过 20 页门槛，按此口径记为未达标。按 JAS 官方模板口径的页数未能核验。20 页门槛列 v1.1 整改与阶段 6 终检必办，不与门 A 版式 PASS 混同。

## 四、v1.1 必改项（门 A 发现，供门 C 与 v1.1）

- 源稿 L75（校样 p12 行 257）写 robustness checks (U1 to U3 scripts, 203 assertions, no failure)，U1 至 U3 为内部流水线代号，属内部过程痕迹。v1.1 改为不含内部代号的表述，并在 v1.1 重跑 check_en、数字对账与 STROBE 锚点。
- v1.1 同时压缩正文至 20 页门槛内，或取得 JAS 官方模板后按模板页数复核并留记录。

## 五、未改动与下一步

- 未改 `Manuscript_en_v1_JAS.md`（`40fafacb…` 未变）、v0.6 稿、原始数据与阶段 2 结果、STROBE v1、补充表 S1 至 S6、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`，未投稿未上锁，R-07 保持未完成。
- 下一步：v1.1 修订（压缩正文至 20 页门槛内并清理 L75 内部代号残留），随后重跑 check_en、数字对账、STROBE v1.1 与门 A v1.1 逐页校样，再做门 B 至少 3 家不同厂商复评 P0 清零、门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
