# 门 A 逐页目检记录（Manuscript_en_v1_1_JAS，R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md`（319 行、54,407 字节、SHA-256 `aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82`，正文 5,520 词，摘要 185 词）。基线 v1 稿 `Manuscript_en_v1_JAS.md`（65,033 字节、SHA-256 `40fafacb…`）与 v0.6 稿（36,528 字节、SHA-256 `97e8f5f1…`）未改。
- 门 A 校样：`GateA_proof_Manuscript_en_v1_1_JAS.docx`（1,693,064 字节、SHA-256 `39d08faa15c08ec6dd1adf43cbba47cb6bc54f74810860b06cfb306ff2e9becb`）与 `GateA_proof_Manuscript_en_v1_1_JAS.pdf`（818,368 字节、SHA-256 `31c1fa73764620374a0e35a67327308f82ab32962be1420dc2267e29e047ebd0`），31 页。构建脚本 `_src/round027_korea/stage3/retreat_r07/build_gate_a_proof_korea_v1_1_JAS.py`，元数据 `gate_a_proof_korea_v1_1_meta.json`。
- 图件：`figures/` 三幅 600 dpi PNG 沿用阶段 3 既有产物（Figure 1 777,537 字节、`73fd0312…`，Figure 2 534,343 字节、`4919b7a1…`，Figure 3 587,596 字节、`e07815a8…`），构建前后哈希未变。

## 二、校样版式与结构

- 版式：A4，四边 2.54 cm，Times New Roman 12 pt，正文、参考文献与 Note 双倍行距，三线表格单倍行距 9 pt，左缘连续行号，页脚 Page X of Y，图注 9.5 pt，图宽 14.0 cm，每幅图与图注同页。
- 页数与分段：共 31 页。题名至 5. Conclusions 为 p1 至 p20（正文含摘要，Conclusions 末行 470，Declarations 同页起于行 471），References 为 p21 至 p24，Tables 为 p25 至 p28，Figure legends 为 p29 至 p31。
- 表格：4 个表对象（Table 1 至 Table 4）共 216 个非空单元格，与 Markdown 表格逐格一致，全部 9 pt。Table 1 在 p25，Table 2 与表注同在 p26，Table 3 与表注同在 p27，Table 4 与表注同在 p28，无表注孤立页与表格跨页丢列。
- 图件：3 幅嵌入图各占 p29、p30、p31，与 Figure 1 至 Figure 3 图注同页，图内 Panel 字母、坐标轴、图例与数值标注可辨，无裁切与压字。
- 行号与页脚：行号连续 2 至 614，共 613 个。页脚 `Page X of 31` 每页恰 1 次。无文本越界，无空白页与近空白页。

## 三、20 页门槛与 v1.1 整改核对

- v1.1 将正文由 7,261 词压缩至 5,520 词（净减 1,741 词，23.98%），摘要由 199 词压缩至 185 词，全部数字、U4 与 U5 锁定段、20 条文献与 4 表 3 图保留。
- JAS 20 manuscript pages 门槛：按本门 A 双倍行距 12 pt 校样口径，题名至 5. Conclusions 为 p1 至 p20 共 20 页，符合不超过 20 页的门槛。官方模板文件本机仍未取得，模板口径页数留待阶段 6 终检如实记录。
- v1 校样 L75 的 `robustness checks (U1 to U3 scripts, 203 assertions, no failure)` 已在 v1.1 第 2.8 节改写为 `the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure`，内部流水线代号 0 命中，独立核验脚本已加断言。

## 四、逐页目检

- 方式：`render_gate_a_pages_korea_v1_1_JAS.py` 以 110 dpi 渲染 p001 至 p031 共 31 张 PNG，并拼为 16 张两页版图 `gate_a_pages_korea_v1_1_JAS/spreads/spread_*.png`，16 张全部 read_image 逐页看完。
- 正文（p1 至 p20）：p1 题名两行居中、摘要、关键词与 1. Introduction 起排正常，行号 2 至 47。p2 至 p9 为引言与方法，2.4 节六算子公式与 Table 1 交叉引用排版正常，无公式溢出。p9 末行 199 起 2.8 节已无内部脚本代号。p10 至 p15 为结果各节，数字与区间折行未截断。p16 至 p19 为讨论，4.4 节五条读数规则与 4.5 节局限排版完整。p20 行 457 起 5. Conclusions 完整排完，行 471 起 Declarations，页脚正常。
- References（p21 至 p24）：20 条文献悬挂缩进统一，长 URL 与 DOI 折行不越界。
- 表格（p25 至 p28）：p25 为 Tables 标题、Table 1 与表注，六算子长单元格折行未截断。p26 为 Table 2 与表注同页，六列数值右对齐。p27 为 Table 3 与表注同页，22 行四列无截断。p28 为 Table 4 与表注同页。
- 图页（p29 至 p31）：p29 为 Figure legends 标题、Figure 1 与完整图注同页。p30 为 Figure 2 与图注同页。p31 为 Figure 3 与图注同页。三幅图均无裁切、遮挡或文字越界。
- 结论：门 A 版式逐页目检 PASS，31 页全部看完，20 页门槛按双倍行距稿面口径达标，无阻断项。

## 五、校验与记录文件

- 独立核验：`verify_gate_a_proof_korea_v1_1_JAS.py` 81 项断言 0 失败 PASS（结果 `verify_gate_a_proof_korea_v1_1_JAS_result.json`），覆盖源稿与三图哈希未变、输出字节与哈希、31 页、Word 与 PDF 页数一致、行号连续 2 至 614、页脚每页恰 1 次、4 表逐格一致与 216 非空单元格、表题表注同页、全部段落可在 PDF 检索、结构锚点、4 个表题与 3 个图题、作者与旧刊 token 全部 0 命中、DOCX 作者空与无批注无修订、3 幅嵌入图、页脚 PAGE 与 NUMPAGES 域、无近空白页、无文本越界、20 页测量（正文 p1 至 p20 达标）与内部代号清零。
- 校样元数据 `gate_a_proof_korea_v1_1_meta.json`（31 页，Word 词数 7,795，行号 2 至 614 连续）。本记录与升级说明 `upgrade_U12_v1_1_compression_JAS.md` 均过 writing_check、gate_text 与 writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_JAS.md`（`40fafacb…` 未变）、v0.6 稿、原始数据与阶段 2 结果、STROBE v1、补充表 v1、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
