# U12：JAS 英文升级稿 v1.1 压缩与门 A v1.1 重建（R-07，2026-12-31）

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
- STROBE 与补充表：`build_u12_strobe_supp_v1_1_JAS.py` 108 项断言 0 失败，输出 `STROBE_checklist_en_v1_1_JAS.md`（15,530 字节、SHA-256 `a522d2ea…`，34 子项 33 Reported 与 1 N/A（6b），适用覆盖 33/33=100%、33/34=97.1%）与 `Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md`（27,989 字节、SHA-256 `fda8434e…`，S1 至 S6 面板数值未改）。
- 门 A v1.1：`build_gate_a_proof_korea_v1_1_JAS.py` 重建 `GateA_proof_Manuscript_en_v1_1_JAS.docx`（1,693,064 字节、`39d08faa…`）与 `.pdf`（818,368 字节、`31c1fa73…`），31 页，行号连续 2 至 614 共 613 个，4 表 216 非空单元格，3 图 p29 至 p31。`verify_gate_a_proof_korea_v1_1_JAS.py` 81 项断言 0 失败。`render_gate_a_pages_korea_v1_1_JAS.py` 渲染 31 张 110 dpi 单页并拼 16 张两页版图，全部 read_image 逐页看完，版式结论 PASS，写 `门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md`。
- 20 页门槛：题名至 5. Conclusions 为 p1 至 p20 共 20 页，Declarations 同页起于行 471，符合不超过 20 manuscript pages 的双倍行距稿面口径。官方模板仍未取得，模板口径页数留阶段 6 终检如实记录。

## 四、记录与状态

- 同步更新 `论证链自检.md` 与 `AI使用记录.md`，两件与新记录均过 writing_check、gate_text 与 writing-gate。
- 主稿 v1.1 与 STROBE v1.1 与补充表 v1.1 均 writing_check 通过、gate_text FAIL 0 与 WARN 0。writing-gate 主稿 PASS（无阻断无警告），STROBE 与补充表 PASS_WITH_WARN（仅 AI 率 60.7 与 65.3 偏高，警告阈值 60，非阻断）。check_correspondence_email PASS，paper_quality_gate PASS（创新性 40/40、学术性 30/30、论文质量 30/30，总分 100/100）。
- 未改 v1 稿、v0.6 稿、原始数据与阶段 2 结果、图件源数据、STROBE v1、补充表 v1、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。
