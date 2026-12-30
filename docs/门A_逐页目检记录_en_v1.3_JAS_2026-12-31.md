# 门 A 逐页目检记录（Manuscript_en_v1_3_JAS，R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_3_JAS.md`（319 行、54,934 字节、SHA-256 `6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c`，正文 5,562 词，摘要 182 词，关键词 6，文献 20，4 表 3 图）。v1.2 稿（54,620 字节、SHA-256 `1daebc32…`）、v1.1 稿（54,407 字节、`aea4b9f6…`）、v1 稿（65,033 字节、`40fafacb…`）与 v0.6 稿（36,528 字节、`97e8f5f1…`）未改。
- 门 A 校样：`GateA_proof_Manuscript_en_v1_3_JAS.docx`（1,693,289 字节、SHA-256 `f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037`）与 `GateA_proof_Manuscript_en_v1_3_JAS.pdf`（819,278 字节、SHA-256 `b86687fad837eed9ac3f44714865413491ce990e678e6357679b630bc7689701`），31 页。构建脚本 `_src/round027_korea/stage3/retreat_r07/build_gate_a_proof_korea_v1_3_JAS.py`，元数据 `gate_a_proof_korea_v1_3_meta.json`（Word 词数 7,864，Word 页数与 PDF 页数同为 31）。
- 图件：`figures/` 三幅 600 dpi PNG 沿用阶段 3 既有产物，构建前后哈希未变。

## 二、校样版式与结构

- 版式：A4，四边 2.54 cm，Times New Roman 12 pt，正文、参考文献与 Note 双倍行距，三线表格单倍行距 9 pt，左缘连续行号，页脚 Page X of Y，图注 9.5 pt，图宽 14.0 cm，每幅图与图注同页。
- 页数与分段：共 31 页。题名至 5. Conclusions 为 p1 至 p20（正文含摘要，Conclusions 起于 p20 行 457，Declarations 同页起于行 472），References 起于 p21 行 495 至 p24，Tables 为 p25 至 p28，Figure legends 为 p29 至 p31。v1.2 同为 31 页且分段页不变，正文净增 40 词后行号由 613 个增至 616 个。
- 表格：4 个表对象（Table 1 至 Table 4）共 216 个非空单元格，与 Markdown 表格逐格一致，全部 9 pt。Table 1 在 p25，Table 2 与表注同在 p26，Table 3 与表注同在 p27，Table 4 与表注同在 p28，无表注孤立页与表格跨页丢列。
- 图件：3 幅嵌入图各占 p29、p30、p31，与 Figure 1 至 Figure 3 图注同页，图内 Panel 字母、坐标轴、图例与数值标注可辨，无裁切与压字。
- 行号与页脚：行号连续 2 至 617，共 616 个。页脚 `Page X of 31` 每页恰 1 次。无文本越界，无空白页与近空白页。

## 三、v1.3 修订落点与 20 页门槛

- v1.3 相对 v1.2 只在 11 行修订（第 27、43、81、85、109、125、153、157、163、264、293 行），落实门 B v1.2 复评采信的 P1-1 与接受的 P2 项。正文落点：L27 的 R1 至 R4 与 R5 至 R9 预指定说明在 p3 与 p4 交界，L43 的 rounded to two decimals 在 p5，L81 的 R5 容差 0.04 另 10 个单元超差与 death change 与 accident fatality rate change 在 p9，L85 的 2003 under-300 水平 0.92% 至 1.02% 复算 +10.87% 在 p10，L109 的 2025 annual report footnote 在 p13，L125 的 log decomposition from unrounded components 在 p14，L153 与 L157 的 2025 annual report footnote 与 2003 death cell pending official explanation 在 p17 与 p18，L163 的 unrounded values 与 accounts for 23.21 percentage point difference 在 p18 与 p19。表格落点：L264 的 Table 2 表注补 2001 年事故死亡率 1.47 per 10,000 在 p26，L293 的 Table 3 表注写 2025 annual report footnote 未量化平台工人数在 p27。
- 20 页门槛：按本门 A 双倍行距 12 pt 校样口径，题名至 5. Conclusions 为 p1 至 p20 共 20 页，符合不超过 20 页的门槛。官方模板文件本机仍未取得，模板口径页数留待阶段 6 终检如实记录。
- 内部代号：v1 校样 L75 的 `U1 to U3 scripts, 203 assertions` 在 v1.3 仍为 `the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure`，内部流水线代号 0 命中。

## 四、逐页目检

- 方式：`render_gate_a_pages_korea_v1_3_JAS.py` 以 110 dpi 渲染 p001 至 p031 共 31 张 PNG，并拼为 16 张两页版图 `gate_a_pages_korea_v1_3_JAS/spreads/spread_*.png`，16 张全部 `read_image` 逐页看完。
- 正文（p1 至 p20）：p1 题名两行居中、摘要 182 词、关键词与 1. Introduction 起排正常，行号 2 至 47。p2 至 p9 为引言与方法，2.4 节六算子公式、2.5 节外部基准、2.6 节不确定性量化、2.7 节稳健性与 2.8 节历史核验排版正常，无公式溢出。p10 至 p15 为结果各节，3.1 节舍入一致性、3.2 节长期趋势、3.3 节 2025 年率变化、3.4 节分母闭合、3.5 节定义断点、3.6 节外部基准、3.7 节趋势不确定性与 3.8 节指标 8102 对照数字与区间折行未截断。p16 至 p19 为讨论，4.1 节至 4.5 节与五条读数规则排版完整，p19 行 456 止于局限末句。p20 行 457 至 480 为 Conclusions 与 Declarations 起始，p21 续完声明并接 References。
- References（p21 至 p24）：20 条文献悬挂缩进统一，长 URL 与 DOI 折行不越界。
- 表格（p25 至 p28）：p25 为 Tables 标题与 Table 1，六算子长单元格折行未截断。p26 为 Table 2 与表注同页，六列数值右对齐，表注含 2001 年 1.47 per 10,000 说明。p27 为 Table 3 与表注同页，22 行四列无截断，表注含 2025 annual report footnote 句。p28 为 Table 4 与表注同页。
- 图页（p29 至 p31）：p29 为 Figure legends 标题、Figure 1 与完整图注同页。p30 为 Figure 2 与图注同页。p31 为 Figure 3 与图注同页。三幅图均无裁切、遮挡或文字越界。
- 结论：门 A v1.3 版式逐页目检 PASS，31 页全部看完，20 页门槛按双倍行距稿面口径达标，无阻断项。

## 五、校验与记录文件

- 独立核验：`verify_gate_a_proof_korea_v1_3_JAS.py` 116 项断言 0 失败 PASS（结果 `verify_gate_a_proof_korea_v1_3_JAS_result.json`），覆盖源稿与三图哈希未变、输出字节与哈希、31 页、Word 与 PDF 页数一致、行号连续 2 至 617（616 个）、页脚每页恰 1 次、4 表逐格一致与 216 非空单元格、表题表注同页、全部段落可在 PDF 检索、结构锚点、4 个表题与 3 个图题、v1.2 内容锚点与 v1.3 新增 14 项内容锚点（rounded to two decimals、R1 to R4 与 R5 to R9 预指定、at 0.04 ten further cells exceed the 0.04 tolerance、death change 与 accident fatality rate change、2024 年事故死亡率前年比单元、2003 under-300 复算 +10.87%、The 2025 annual report footnote states、log decomposition from unrounded components、the 2003 death cell as pending official explanation、accounts for 23.21 percentage point difference、footnote does not quantify 与 2001 年 1.47 复算说明）、9 项 v1.2 旧措辞 0 命中、作者与旧刊 token 全部 0 命中、transferable 与 novel 与 U1 to U3 0 命中、DOCX 作者空与无批注无修订、3 幅嵌入图、页脚 PAGE 与 NUMPAGES 域、无近空白页、无文本越界、20 页测量（正文 p1 至 p20 达标）与内部代号清零。
- 校样元数据 `gate_a_proof_korea_v1_3_meta.json`（31 页，Word 词数 7,864，行号 2 至 617 连续）。本记录与升级说明 `upgrade_U17_gateA_v1_3_JAS.md` 均过 writing_check、gate_text 与 writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_3_JAS.md`（`6640bd32…` 未变）、v1.2 稿、v1.1 稿、v1 稿与 v0.6 稿、STROBE v1.3、补充表 v1.3、原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库同步匿名回读，随后准备 JAS 双匿名投稿材料（Title Page、Cover Letter、投稿包与填报信息表）并做终检。
