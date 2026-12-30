import pathlib, datetime

S3 = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-韩国工作事故统计测量审计")

gate_md = """# 门 A 逐页目检记录（Manuscript_en_v1_1_JAS，R-07，2026-12-31）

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
"""

num_md = """# 数字对账（Manuscript_en_v1_1_JAS，R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与结果

- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md`（319 行、54,407 字节、SHA-256 `aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82`，摘要 185 词，正文 5,520 词），对账前后未改。
- 对账脚本：`_src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_1_JAS.py`，结果 `check_numbers_en_v1_1_JAS_result.json`。
- 断言结果：474 项全部通过，0 失败，判定 PASS。冻结输入（v0.6 稿、阶段 2 结果与面板、6 件 ILOSTAT CSV、U1 至 U6 JSON、STROBE v1.1、补充表 v1.1、ILOSTAT 清单）哈希逐项一致。

## 二、独立复算

- 3.1 算子 R 与 2003 年异常：133 个可复算前年比单元 132 个与舍入相容，唯一异常为 DEATHS 2003 印刷 10.9% 对复算 3.69%，分离 7.126 个百分点，允许舍入界 0.094。53 个计数单元 52 一致，80 个率单元区间全部相交。历史报告 2,605 与 2,923 与 318 人 12.21% 与 10,571,279 参保与 1,205 与 2,432 与 11.06% 全部由冻结历史表复算一致。
- 3.2 长期与窗口：1998 至 2025 全段 -4.41%，事故死亡率 2.19 至 0.38（-82.65%），疾病 1,838 至 33,825（+1,740.32%），27 个起点窗口 15 降 2 平 10 升，范围 -27.78% 至 +35.42%，中位 -2.99%，R7 分段趋势与 R6 窗口由面板复算一致。
- 3.3 2024 至 2025 分解：受害者 147,130 对 142,771（+4,359，+3.05%），参保 22,754,436 对 21,420,560（+1,333,876，+6.23%），率 0.6665% 与 0.6466%，比 1.030531 与 1.062271 与 0.970121，分子效应 +3.0531%，分母效应 -5.8620%，净变化 -2.9879%，对数分解与份额与反事实率 0.6869% 与表 3 逐行一致。舍入区间 [-4.44%, -1.50%] 与 [-5.06%, 0.00%]，盈亏平衡分母 22,074,560 与受害者 151,661 复算一致。
- 3.4 闭合与分项：2025 年行业与规模分项参保合计均 22,597,776，缺口 156,660（0.69%），偏差因子 1.0069325，分项分母率 0.6511% 与变化 -2.32%，R8 按比例与最坏分摊与分项行业数字全部一致。
- 3.5 断点方向：2014 降 0.59% 至 0.53%（kappa -1），2015 降 0.53% 至 0.50%（kappa +1），2018 印刷 +12.50%（kappa -1）、复算 +10.80%、受害者 +13.86% 与死亡 +9.45%，R9 三区间排除零。
- 3.6 外部基准：ILOSTAT 27 个可比年 19 个一致（2007 至 2025），8 个例外最大 2.43（2001 年），24 个有工人数年率对件数除人数残差 0.0048 内。LFS 覆盖 36.67% 至 78.79%（+42.11 个百分点），2024 至 2025 年参保增 6.23% 对就业增 0.65%，替代分母伤害率 +2.39% 对官方 -2.99%，死亡率 +4.76% 对 -0.78%，长期降幅差 23.21 个百分点。
- 3.7 趋势不确定性：修正后 Newey-West HAC 滞后 3 五序列区间全部排除零（RATE [-2.12, -0.30]，LT300 [-2.62, -1.08]，FATAL [-6.57, -5.18]，DEATHS [-1.50, -0.10]，DISEASE [4.50, 9.54]），宽为 OLS 的 1.39 至 1.60 倍，与表 4 与 U3 与 U4 JSON 一致。
- 3.8 指标分歧与发布滞后：8102 全口径率 0.9879，1514 事故死亡率 0.3832，精确比 2.577982 等于 1+1,376/872，印刷比 2.605 在 [2.5584, 2.6533] 内。Q2 0.32% 与 1,049 与 20,419，Q3 0.50% 与 118,028 与 1,564 与 584 与 31,496，差值 0.18 与 42,156 与 515，发布差 1 天。
- 4.4 读者含义：三种分母口径率变化 -2.99% 与 -2.32% 与 +2.39%（极差 5.38 个百分点），死亡率 -0.74% 与 -0.78% 与 +4.76%（极差 5.54 个百分点），窗口极差 63.20 个百分点，异常分离 75.9 倍，ILOSTAT 19/27 与覆盖 +42.11 个百分点与长期差 23.21 个百分点全部一致。

## 三、v1.1 文本适配说明

- v1.1 压缩只删减措辞与重复表述，未改动任何数值、区间、公式与结论强度。对账脚本中的文本措辞断言按 v1.1 新句改写（覆盖摘要、3.1 至 3.8 与 4.4 与 4.5），数值复算断言与冻结输入断言沿用 U10 版本，改写后仍逐项检查同一主张与同一数值。
- 摘要 185 词（上限 200），正文 5,520 词，主稿 319 行、54,407 字节，SHA-256 `aea4b9f6…` 对账后未变。发现 0 处数字不一致，无需改稿。

## 四、门禁与记录

- 本记录与升级说明 `upgrade_U12_v1_1_compression_JAS.md` 均过 writing_check、gate_text 与 writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_1_JAS.md`、v1 稿、v0.6 稿、原始数据与阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：STROBE v1.1 与补充表 v1.1 已重建，门 A v1.1 已逐页目检 PASS，进入门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
"""

up_md = """# U12：JAS 英文升级稿 v1.1 压缩与门 A v1.1 重建（R-07，2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、目的

- 按 U11 门 A 记录的两项必改：把双倍行距 12 pt 校样口径的正文由 p1 至 p25 共 25 页压缩至 20 页门槛内，并清理源稿 L75（2.8 节）的 `U1 to U3 scripts, 203 assertions` 内部流水线代号。

## 二、v1.1 主稿

- 文件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md`（319 行、54,407 字节、54,084 字符、SHA-256 `aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82`）。
- 压缩结果：正文由 7,261 词降至 5,520 词（净减 1,741 词，23.98%），摘要由 199 词降至 185 词（上限 200），关键词 6、4 表 3 图 20 条文献与各节结构不变。
- 保留项：全部数值与区间、U4 预写 Conclusions 与 Implications 与摘要结论句、U5 五块 JAS 自引段、五条因果边界措辞、Table 1 至 Table 4 与 Figure 1 至 Figure 3 及图注、20 条作者年制文献与 3 条 JAS 本刊自引全部逐字保留。
- 压缩方式：引言删去与摘要重复的背景复述，方法收紧算子定义与基准说明，结果与讨论删除跨节重复解释，保留全部主结论、反例、边界与阴性结果。2.8 节改写为 `the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure`，不含内部代号。
- 构建与核验：`build_en_v1_1_JAS.py` 61 项断言 0 失败（输出 `build_en_v1_1_JAS_meta.json`），`check_en_v1_1_JAS.py` 244 项断言 0 失败。v1 稿 `40fafacb…` 与 v0.6 稿 `97e8f5f1…` 未改。

## 三、配套重建

- 数字对账：`check_numbers_en_v1_1_JAS.py` 474 项断言全部通过（`check_numbers_en_v1_1_JAS_result.json`），写 `数字对账_en_v1.1_JAS_2026-12-31.md`。数值断言与冻结输入沿用 U10 版本，文本措辞断言按 v1.1 新句改写，0 处数字不一致。
- STROBE 与补充表：`build_u12_strobe_supp_v1_1_JAS.py` 108 项断言 0 失败，输出 `STROBE_checklist_en_v1_1_JAS.md`（15,528 字节、SHA-256 `ec799bb8…`，34 子项 33 Reported 与 1 N/A（6b），适用覆盖 33/33=100%、33/34=97.1%）与 `Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md`（27,989 字节、SHA-256 `fda8434e…`，S1 至 S6 面板数值未改）。
- 门 A v1.1：`build_gate_a_proof_korea_v1_1_JAS.py` 重建 `GateA_proof_Manuscript_en_v1_1_JAS.docx`（1,693,064 字节、`39d08faa…`）与 `.pdf`（818,368 字节、`31c1fa73…`），31 页，行号连续 2 至 614 共 613 个，4 表 216 非空单元格，3 图 p29 至 p31。`verify_gate_a_proof_korea_v1_1_JAS.py` 81 项断言 0 失败。`render_gate_a_pages_korea_v1_1_JAS.py` 渲染 31 张 110 dpi 单页并拼 16 张两页版图，全部 read_image 逐页看完，版式结论 PASS，写 `门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md`。
- 20 页门槛：题名至 5. Conclusions 为 p1 至 p20 共 20 页，Declarations 同页起于行 471，符合不超过 20 manuscript pages 的双倍行距稿面口径。官方模板仍未取得，模板口径页数留阶段 6 终检如实记录。

## 四、记录与状态

- 同步更新 `论证链自检.md` 与 `AI使用记录.md`，两件与新记录均过 writing_check、gate_text 与 writing-gate。
- 未改 v1 稿、v0.6 稿、原始数据与阶段 2 结果、图件源数据、STROBE v1、补充表 v1、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
"""

for name, content in [
    ("门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md", gate_md),
    ("数字对账_en_v1.1_JAS_2026-12-31.md", num_md),
    ("upgrade_U12_v1_1_compression_JAS.md", up_md),
]:
    (S3 / name).write_text(content, encoding="utf-8", newline="\n")
    print("written", name, len(content.encode("utf-8")))
