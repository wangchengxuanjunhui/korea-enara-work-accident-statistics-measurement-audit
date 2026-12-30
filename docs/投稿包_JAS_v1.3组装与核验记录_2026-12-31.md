# JAS v1.3 投稿包组装与核验记录（R-07，2026-12-31）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

> 日期：2026-12-31 05:30 ｜ 对象：退稿处理车道 R-07（阶段3-B-韩国工作事故统计测量审计，Manuscript_en_v1_3_JAS.md）｜ 目标刊：Journal of Applied Statistics（JAS，Taylor & Francis / Routledge，ISSN 0266-4763，eISSN 1360-0532，SCIE，JCR Q3，中科院 2025 数学 4 区，订阅路线 0 APC）｜ 文章类型：Research Article ｜ 审稿方式：single-anonymized（匿名主稿与单独 Title Page）。
> 投稿包目录：`论文流水线/阶段3-B-韩国工作事故统计测量审计/投稿包_JAS_v1.3/`
> 构建脚本：`_src/round027_korea/stage3/retreat_r07/build_submission_package_JAS_v1_3.py`（20,430 字节，SHA-256 `31bc6adb…`），核验脚本：`verify_submission_package_JAS_v1_3.py`（14,167 字节，`06511bd8…`），版面目检渲染脚本：`render_pkg_pages_JAS_v1_3.py`（1,525 字节，`a693bd57…`）。
> 元数据：`_src/round027_korea/stage3/retreat_r07/build_submission_package_JAS_v1_3_meta.json`（7,921 字节，SHA-256 `6d145fb4…`），核验结果：`verify_submission_package_JAS_v1_3_result.json`（18,953 字节，`4373b7e5…`，183 项检查 0 失败）。
> 新版手册已读（2026-12-30）：第一件事完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、上传清单（UPLOAD_MANIFEST.json，8 项，字节与 SHA-256 已复算一致）

| 顺序 | 项目 | 文件 | 类型 | 字节 | SHA-256 前 16 位 |
|---|---|---|---:|---:|---|
| 1 | Cover Letter | `Cover_Letter_JAS_v1.3_2026-12-31.docx` | DOCX | 40,017 | `3db722381698cf1c` |
| 2 | Title Page | `Title_Page_JAS_v1.3_2026-12-31.docx` | DOCX | 37,983 | `605ba74872aaf7bb` |
| 3 | Manuscript（匿名，连续行号，31 页） | `Manuscript_en_v1_3_JAS.docx` | DOCX | 1,693,288 | `d2a7ac3156845ca7` |
| 4 | Supplementary Tables S1-S6 | `Supplementary_Tables_S1_S6_Korea_JAS_v1_3.docx` | DOCX | 61,635 | `4eb24c7e6fc25850` |
| 5 | STROBE checklist（34 子项，Reported 33，N/A 1） | `STROBE_checklist_en_v1_3_JAS.docx` | DOCX | 43,881 | `9c773bbc00357aab` |
| 6 | Figure 1 | `Figures/Figure1.tif` | TIFF 600 dpi RGB | 1,183,368 | `06c5b3ad57816e20` |
| 7 | Figure 2 | `Figures/Figure2.tif` | TIFF 600 dpi RGB | 1,138,268 | `cf4a7e56b8d26500` |
| 8 | Figure 3 | `Figures/Figure3.tif` | TIFF 600 dpi RGB | 1,198,510 | `a38449ae347bb0d7` |

- `UPLOAD_MANIFEST.json` 4,290 字节，SHA-256 `de5a00d48099d83dddfd5dff09ce6a790f1dac87da6bf7666ba8ee159183fc3d`，含期刊 ISSN 0266-4763 与 eISSN 1360-0532、文章类型 Research Article、single-anonymized、日期 2026-12-31、源稿哈希与 8 项文件哈希。
- 8 项上传件合计 5,396,950 字节。投稿包目录 12 文件合计 7,300,716 字节（含 `UPLOAD_MANIFEST.json` 与 Figures 目录 3 件 PNG 备份）。
- Figures 目录另有 Figure1 至 Figure3 PNG 备份 3 件，非上传清单项。
- Title Page 与 Cover Letter 与阶段 3 目录源 DOCX 逐字节一致（SHA-256 分别 `605ba748…` 与 `3db72238…`）。

## 二、构建规格

1. **主稿 DOCX**：由冻结源稿 `Manuscript_en_v1_3_JAS.md`（319 行，54,934 字节，SHA-256 `6640bd32…`）经门 A v1.3 同一构建器 `build_gate_a_proof_korea_v1_3_JAS.py` 重建，A4 与四边 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距，连续行号 2 至 617 共 616 个，页脚 Page X of Y，31 页，Word 词数 7,864，4 个表对象 216 个非空单元格，3 幅 600 dpi 图位于 Figure legends 节并与图注同页。核心属性作者与最后修改者为空，标题与主题改为匿名投稿标题。重建后段落与表格文本与 `GateA_proof_Manuscript_en_v1_3_JAS.docx` 逐字一致（核验项 `ms_equals_gateA_proof_text` 与 `ms_equals_gateA_proof_tables` 通过）。
2. **Supplementary Tables S1-S6 DOCX**：由 `Supplementary_Tables_S1_S6_Korea_JAS_v1_3.md`（330 行，27,989 字节，SHA-256 `ffc33f37…`）横向排版，9 页，18 个表对象，1,263 个非空单元格，首个表对象 29 行 11 列，S1 至 S6 标题齐全，58 个内容块，页脚 Page X of Y。核心属性作者为空。
3. **STROBE checklist DOCX**：由 `STROBE_checklist_en_v1_3_JAS.md`（44 行，15,530 字节，SHA-256 `89669989…`）横向排版，3 页，1 个表对象 35 行 5 列（34 个子项），175 个非空单元格，Reported 33、N/A 1（6b）、适用覆盖 33/33 = 100%、33/34 = 97.1%，摘要 182 words 在位。核心属性作者为空。
4. **图件**：Figure1 至 Figure3 为 600 dpi RGB TIFF，尺寸 4016×6240（Figure 1）与 4016×5520（Figure 2 与 Figure 3），与 `figures/` 源图 SHA-256 一致，另备同名 PNG 3 件。
5. **源稿冻结**：构建前后 6 个源文件（主稿、STROBE、补充表、Title Page、Cover Letter、门 A 校样）与 6 件图源哈希未变。

## 三、独立核验（183 项检查，0 失败）

- **清单与文件**：8 项文件存在，字节与 SHA-256 与清单一致，日期 2026-12-31，ISSN 与 eISSN 正确，清单源稿哈希与标注的 single-anonymized 一致，3 件 PNG 备份存在。
- **源稿未变**：主稿硬盘哈希 `6640bd32…`，STROBE `89669989…`，补充表 `ffc33f37…`，Title Page 与 Cover Letter 副本哈希一致，门 A 校样 `f2978493…` 未变。
- **DOCX 卫生**：5 件均无批注，无修订痕迹，无 altChunk，无未完成标记残留。
- **匿名性**：Manuscript、Supplementary、STROBE 三件全文 XML 扫描 10 个身份词（[redacted-name]、[redacted-coauthor]、[redacted-domain]、[author-id-redacted]、两个 ORCID、[repository-owner]、github.com、School of Safety Engineering、China University of Mining）均 0 命中，核心属性作者与最后修改者为空。Title Page 与 Cover Letter 按设计含作者信息，单一作者 the sole author，无 [redacted-coauthor] 与 sole author 与 second author 表述。
- **主稿内容**：4 个表对象 216 个非空单元格，连续行号设置 `lnNumType` 在位，130 个非空段落，题名与 10 个一级标题与 4 个表题与 3 条图注在位，关键数值串（133、132、10.9%、3.69%、12.21%、7.126、0.0939、156,660、0.6885%、1.0069325、2.577982、19 of 27、36.67%、78.79%、-27.78%、35.42%、21,420,560、22,754,436、e-Nara、1514、8102、STROBE）在位，无源标记残留，文本与门 A v1.3 校样完全一致。
- **PDF 版面**：主稿 Word 导出 PDF 31 页，行号 616 个，文本块边界检查 0 越界。补充表 PDF 9 页，文本块边界检查 0 越界。STROBE PDF 3 页，文本块边界检查 0 越界。
- **补充表内容**：18 个表对象 1,263 个非空单元格，首表 29 行 11 列，S1 至 S6 标题齐全，`Table_S1_full_series_1998_2025.csv`、ILOSTAT、`EMP_TEMP_SEX_AGE_NB_A_KOR.csv`、156,660、2.577982 等关键串在位，无源标记残留。
- **STROBE 内容**：1 个表对象 35 行 5 列，34 个子项（1a 至 22）逐项在位，97.1% 与 33/33 与 182 words 在位。
- **图件**：3 件 TIFF 均 600 dpi RGB，与源图哈希一致，3 件 PNG 备份与源 PNG 哈希一致。
- **元数据交叉核对**：元 JSON 页数 31 与 9 与 3 与 PDF 一致，表数量 4 与 18 与 1 与 DOCX 一致，清单 SHA-256 与元 JSON 一致，源哈希未变标志为真。
- **文档门禁**：本记录 writing_check 通过（破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 与 WARN 0，writing-gate PASS 且无阻断项无警告项（AI 率 low，少量防御性提示非阻断，AI 腔命中 0）。包内三件 DOCX（主稿、补充表、STROBE）gate_text 均 FAIL 0 与 WARN 0。同步更新的 `论证链自检.md` 与 `AI使用记录.md` 两件 writing_check 通过，gate_text 论证链自检 FAIL 0 与 WARN 0，AI使用记录 FAIL 0 与 WARN 1（T6 命中 1 处为既有 U3 记录用词，按用途判为可交付），writing-gate 论证链自检 PASS_WITH_WARN（AI 率 50.3 low，7 处防御性提示与 6 处 limitation 警告均非阻断）与 AI使用记录 PASS（AI 率 52.9 low）。`check_correspondence_email.py` 对阶段 3 目录 PASS（9 个文件明示通讯邮箱 [corresponding-e-mail-redacted]），`paper_quality_gate.py` PASS 100/100（2026-12-31 05:30，创新性 40 与学术性 30 与论文质量 30）。日志存 `_src/round027_korea/stage3/retreat_r07/logs/U21_*`。

## 四、版面目检

1. **STROBE**：110 dpi 渲染 p001 至 p003 拼 1 张版图，全部 read_image 逐页看完。表头在 p2 与 p3 跨页重复，页脚 Page X of 3 每页正常，Note 段完整，无溢出、乱码或截断，结论 PASS。图存 `_src/round027_korea/stage3/retreat_r07/pkg_JAS_v1_3_pages/`。
2. **补充表**：110 dpi 渲染全部 9 页分 3 张版图（p1 至 p4、p5 至 p8、p9），全部 read_image 逐页看完。11 列宽表 S1 在横向版心内，S3 与 S5 表跨页时表头重复，S4 与 S5 与 S6 各 Panel 与表注完整，页脚 Page X of 9 每页正常，无溢出、乱码或截断，结论 PASS。
3. **主稿**：与门 A v1.3 校样同源同构建器，门 A v1.3 已于 2026-12-31 04:52 完成 31 页 16 张两页版图逐页 read_image 目检 PASS（见 `门A_逐页目检记录_en_v1.3_JAS_2026-12-31.md`），本投稿包主稿文档与校样文本完全一致，PDF 文本块边界检查 0 越界。
4. **20 页门槛**：按双倍行距 12 pt 校样口径题名至 5. Conclusions 为 p1 至 p20 达 20 manuscript pages 门槛，JAS 官方模板未取得，模板口径页数留阶段 6 终检如实记录。

## 五、边界与下一步

未改 `Manuscript_en_v1_3_JAS.md`（6640bd32… 未变）与 v1.2 与 v1.1 与 v1 与 v0.6 稿、原始数据与阶段 2 结果、STROBE v1.3、补充表 v1.3、门 A v1.3 校样、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。

下一步写阶段 6 投稿就绪检查记录（Aims & Scope 逐条对应、Author Guidelines 逐条核对表、退稿风险自查 10 项与读者群优先级补问、论证链自检.md 与 AI使用记录.md 归档与 AI 披露核对、20 页门槛官方模板口径如实记录）与投稿系统填报信息表，重跑终检并同步公开仓库匿名回读，随后按 JAS 投稿流程提交，拿到稿号立即上锁、记投稿台账、追加进度并同步看板 T-0086。
