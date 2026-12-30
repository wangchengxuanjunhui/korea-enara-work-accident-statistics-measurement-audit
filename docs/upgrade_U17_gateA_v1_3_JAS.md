# U17：JAS v1.3 门 A 逐页校样与逐页目检（2026-12-31）

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象

- 目标稿：`Manuscript_en_v1_3_JAS.md`（319 行、54,934 字节、SHA-256 `6640bd3210ce6e3b12eec51114144cc0bbfae488edaa38e2ecced0748eded55c`，正文 5,562 词，摘要 182 词，4 表 3 图，20 条文献）。
- 冻结基线：v1.2 稿（54,620 字节、`1daebc32…`）、v1.1 稿（54,407 字节、`aea4b9f6…`）、v1 稿（65,033 字节、`40fafacb…`）、v0.6 稿（36,528 字节、`97e8f5f1…`）、U1 至 U16 产物、图件与公开仓库均未改。

## 二、校样产物

- `GateA_proof_Manuscript_en_v1_3_JAS.docx`（1,693,289 字节、SHA-256 `f297849301aabbe73d2febb0910d94e34906e48a69ec470719dbf52c11183037`）与 `GateA_proof_Manuscript_en_v1_3_JAS.pdf`（819,278 字节、SHA-256 `b86687fad837eed9ac3f44714865413491ce990e678e6357679b630bc7689701`），31 页，Word 词数 7,864。
- 构建脚本 `_src/round027_korea/stage3/retreat_r07/build_gate_a_proof_korea_v1_3_JAS.py`，渲染脚本 `render_gate_a_pages_korea_v1_3_JAS.py`，核验脚本 `verify_gate_a_proof_korea_v1_3_JAS.py` 与结果 `verify_gate_a_proof_korea_v1_3_JAS_result.json`（116 项断言 0 失败 PASS），元数据 `gate_a_proof_korea_v1_3_meta.json`，三脚本由 v1.2 对应脚本按 `make_v1_3_gate_a_scripts.py` 派生。

## 三、结构与 20 页门槛

- 共 31 页。题名至 5. Conclusions 为 p1 至 p20（Conclusions 起于 p20 行 457，Declarations 起于 p20 行 472），References 为 p21 至 p24（行 495 起），Tables 为 p25 至 p28，Figure legends 为 p29 至 p31。20 页门槛按双倍行距 12 pt 校样口径达标，分段页与 v1.2 一致。
- 行号连续 2 至 617，共 616 个（v1.2 为 2 至 614 共 613 个），页脚 `Page X of 31` 每页恰 1 次，4 表 216 个非空单元格与 Markdown 逐格一致，3 幅 600 dpi 图各与图注同页，无文本越界与近空白页。
- v1.3 的 11 行修订全部在版面上逐页核对到位：正文第 27、43、81、85、109、125、153、157、163 行，Table 2 表注第 264 行与 Table 3 表注第 293 行。旧版 9 处措辞 0 命中，内部流水线代号 0 命中。

## 四、门禁与边界

- 门 A v1.3 逐页目检 PASS（110 dpi 渲染 31 张单页并拼 16 张两页版图，全部 `read_image` 看完）。
- 本说明与 `门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md` 均过 writing_check、gate_text、writing-gate，日志存 `_src/round027_korea/stage3/retreat_r07/logs/`。
- 未改 `Manuscript_en_v1_3_JAS.md`（`6640bd32…` 未变）与 U1 至 U16 产物、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 `PROGRESS.md`。未投稿未上锁，R-07 保持未完成。
- 下一步：门 C 机械检查、writing-gate、paper_quality_gate 与公开仓库同步匿名回读，随后准备 JAS 双匿名投稿材料并做终检。
