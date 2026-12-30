# 门 A 逐页目检记录（Manuscript_en_v1_2_JAS，R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_2_JAS.md`（319 行、54,620 字节、SHA-256 `1daebc3226123a0328345063e50258715ffa76cf6f8f36acec59c4d00b7ab3b6`，正文 5,522 词，摘要 182 词，关键词 6，文献 20，4 表 3 图）。v1.1 稿（54,407 字节、SHA-256 `aea4b9f6…`）、v1 稿（65,033 字节、`40fafacb…`）与 v0.6 稿（36,528 字节、`97e8f5f1…`）未改。
- 门 A 校样：`GateA_proof_Manuscript_en_v1_2_JAS.docx`（1,693,210 字节、SHA-256 `8d8f81bce4225b51b8ea5ee91d9411614829876034b07af45b843fc145c64b85`）与 `GateA_proof_Manuscript_en_v1_2_JAS.pdf`（818,879 字节、SHA-256 `264410fc3d94bcd3787aaac4bbece804ed040992e79dd783d70bd251e577500c`），31 页。构建脚本 `_src/round027_korea/stage3/retreat_r07/build_gate_a_proof_korea_v1_2_JAS.py`，元数据 `gate_a_proof_korea_v1_2_meta.json`。
- 图件：`figures/` 三幅 600 dpi PNG 沿用阶段 3 既有产物，构建前后哈希未变。

## 二、校样版式与结构

- 版式：A4，四边 2.54 cm，Times New Roman 12 pt，正文、参考文献与 Note 双倍行距，三线表格单倍行距 9 pt，左缘连续行号，页脚 Page X of Y，图注 9.5 pt，图宽 14.0 cm，每幅图与图注同页。
- 页数与分段：共 31 页。题名至 5. Conclusions 为 p1 至 p20（正文含摘要，Conclusions 末行 469，Declarations 同页起于行 470），References 为 p21 至 p24，Tables 为 p25 至 p28，Figure legends 为 p29 至 p31。
- 表格：4 个表对象（Table 1 至 Table 4）共 216 个非空单元格，与 Markdown 表格逐格一致，全部 9 pt。Table 1 在 p25，Table 2 与表注同在 p26，Table 3 与表注同在 p27，Table 4 与表注同在 p28，无表注孤立页与表格跨页丢列。
- 图件：3 幅嵌入图各占 p29、p30、p31，与 Figure 1 至 Figure 3 图注同页，图内 Panel 字母、坐标轴、图例与数值标注可辨，无裁切与压字。
- 行号与页脚：行号连续 2 至 614，共 613 个。页脚 `Page X of 31` 每页恰 1 次。无文本越界，无空白页与近空白页。

## 三、v1.2 修订落点与 20 页门槛

- v1.2 落实门 B v1.1 采信的 P1 A 至 D 与接受的 P2 项：P1 A 在 2.4 节写出 admissible rounding bound 定义与 2003 死亡单元 0.0939、52 个一致计数单元上限 0.1178，3.1 节区分 133 printed recomputable cells 与两个 2002 空白复算值并删去 maximum 0.05，3.4 节补 g = 156,660/22,754,436 = 0.6885% 与 1/(1-g) = 1.0069325，3.6 节参考人数改为 2024 年 21,420,560 与 2025 年 22,754,436，4.4 节第四规则与 Table 1 R 行同步 0.0939。P1 B 删除已演示迁移强表述，4.4 节改为在所述适用条件下可适用于其他行政序列，5. Conclusions 末句同步，全文 transferable 与 transfer 0 命中。P1 C 统一为 formalised measurement-audit framework 与 six-operator measurement-audit protocol，novel 0 命中。P1 D 在 2.6 节与 Table 4 标题与注写明 descriptive trend bounds 与 non-inferential，全部区间数值未改。
- 20 页门槛：按本门 A 双倍行距 12 pt 校样口径，题名至 5. Conclusions 为 p1 至 p20 共 20 页，符合不超过 20 页的门槛。官方模板文件本机仍未取得，模板口径页数留待阶段 6 终检如实记录。
- 内部代号：v1 校样 L75 的 `U1 to U3 scripts, 203 assertions` 在 v1.1 与 v1.2 均为 `the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure`，内部流水线代号 0 命中。

## 四、逐页目检

- 方式：`render_gate_a_pages_korea_v1_2_JAS.py` 以 110 dpi 渲染 p001 至 p031 共 31 张 PNG，并拼为 16 张两页版图 `gate_a_pages_korea_v1_2_JAS/spreads/spread_*.png`，16 张全部 read_image 逐页看完。
- 正文（p1 至 p20）：p1 题名两行居中、摘要 182 词、关键词与 1. Introduction 起排正常，行号 2 至 47。p2 至 p9 为引言与方法，2.4 节 admissible rounding bound 定义与六算子公式、Table 1 交叉引用排版正常，无公式溢出。p10 至 p15 为结果各节，数字与区间折行未截断。p16 至 p19 为讨论，4.4 节五条读数规则与 4.5 节局限排版完整。p20 行 455 起 5. Conclusions 完整排完，行 470 起 Declarations，页脚正常。
- References（p21 至 p24）：20 条文献悬挂缩进统一，长 URL 与 DOI 折行不越界。
- 表格（p25 至 p28）：p25 为 Tables 标题与 Table 1，六算子长单元格折行未截断。p26 为 Table 2 与表注同页，六列数值右对齐。p27 为 Table 3 与表注同页，22 行四列无截断。p28 为 Table 4 与表注同页，标题已改为 Descriptive trend bounds。
- 图页（p29 至 p31）：p29 为 Figure legends 标题、Figure 1 与完整图注同页。p30 为 Figure 2 与图注同页。p31 为 Figure 3 与图注同页。三幅图均无裁切、遮挡或文字越界。
- 结论：门 A v1.2 版式逐页目检 PASS，31 页全部看完，20 页门槛按双倍行距稿面口径达标，无阻断项。

## 五、校验与记录文件

- 独立核验：`verify_gate_a_proof_korea_v1_2_JAS.py` 95 项断言 0 失败 PASS（结果 `verify_gate_a_proof_korea_v1_2_JAS_result.json`），覆盖源稿与三图哈希未变、输出字节与哈希、31 页、Word 与 PDF 页数一致、行号连续 2 至 614、页脚每页恰 1 次、4 表逐格一致与 216 非空单元格、表题表注同页、全部段落可在 PDF 检索、结构锚点、4 个表题与 3 个图题、v1.2 新增 11 项内容锚点（0.0939、0.1178、admissible rounding bound、descriptive trend bounds、non-inferential、formalises a measurement-audit framework、approximately the printed 10.9%、break pending official explanation、R5 flags the same cell from 0.05 to 0.50、The 2003 death change remains unresolved、not Cohen's kappa）、作者与旧刊 token 全部 0 命中、transferable 与 novel 与 U1 to U3 0 命中、DOCX 作者空与无批注无修订、3 幅嵌入图、页脚 PAGE 与 NUMPAGES 域、无近空白页、无文本越界、20 页测量（正文 p1 至 p20 达标）与内部代号清零。
- 校样元数据 `gate_a_proof_korea_v1_2_meta.json`（31 页，Word 词数 7,815，行号 2 至 614 连续）。本记录与升级说明 `upgrade_U14_strobe_supp_gateA_v1_2_JAS.md` 均过 writing_check、gate_text 与 writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_2_JAS.md`（`1daebc32…` 未变）、v1.1 稿、v1 稿与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.1、补充表 v1.1、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 B v1.2 至少 2 家不同厂商含 1 家 v1.1 轮未参与新厂商（拟 ByteDance Seed-OSS-36B-Instruct）复评确认 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
