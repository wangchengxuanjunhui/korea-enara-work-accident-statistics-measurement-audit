# -*- coding: utf-8 -*-
import pathlib

pool = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md")
prog = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md")
detail = (
    "JAS 英文升级稿 v1.1 压缩正文至 20 页门槛内并清理 L75 内部流水线代号（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_1_JAS.md（319 行、54,407 字节、54,084 字符，"
    "SHA-256 aea4b9f6dc2a56d564a9e88664d9cb1a848156c8d451d9262032f4b98b5f0a82），"
    "正文由 7,261 词压至 5,520 词（净减 1,741 词，23.98%），摘要由 199 词压至 185 词，关键词 6、4 表 3 图 20 条文献、"
    "U4 预写 Conclusions 与 Implications 与摘要结论句、U5 五块 JAS 自引段、五条因果边界措辞全部逐字保留，"
    "2.8 节改写为 the six operators, uncertainty intervals and robustness checks, with 203 verification assertions and no failure，"
    "内部代号 U1 to U3 scripts 与 203 assertions 清零。build_en_v1_1_JAS.py 61 项断言 0 失败，"
    "输出 build_en_v1_1_JAS_meta.json。check_en_v1_1_JAS.py 244 项断言 0 失败（摘要 185、正文 5,520、20 文献、4 表 3 图）。"
    "数字对账 check_numbers_en_v1_1_JAS.py 474 项断言 0 失败（数值与冻结输入断言沿用 U10 版本，"
    "文本措辞断言按 v1.1 新句改写），写 数字对账_en_v1.1_JAS_2026-12-31.md。"
    "STROBE v1.1 与补充表 S1 至 S6 v1.1 由 build_u12_strobe_supp_v1_1_JAS.py 108 项断言 0 失败重建，"
    "STROBE_checklist_en_v1_1_JAS.md 15,528 字节 SHA-256 ec799bb8…（34 子项 33 Reported 与 1 N/A（6b），"
    "适用覆盖 33/33=100%、33/34=97.1%），Supplementary_Tables_S1_S6_Korea_JAS_v1_1.md 27,989 字节 SHA-256 fda8434e…。"
    "门 A v1.1 校样 GateA_proof_Manuscript_en_v1_1_JAS.docx 与 .pdf（1,693,064 字节与 818,368 字节，"
    "SHA-256 39d08faa… 与 31c1fa73…，31 页，行号连续 2 至 614 共 613 个，4 表 216 非空单元格，"
    "3 幅 600 dpi 图位于 p29 至 p31 并与图注同页），题名至 5. Conclusions 为 p1 至 p20 共 20 页，"
    "Declarations 同页起于行 471，References p21 至 p24，Tables p25 至 p28，Figure legends p29 至 p31，"
    "达到 JAS 20 manuscript pages 双倍行距稿面门槛（官方模板未取得，模板口径页数留阶段 6 终检如实记录）。"
    "verify_gate_a_proof_korea_v1_1_JAS.py 81 项断言 0 失败 PASS，31 张 110 dpi 单页拼 16 张两页版图全部 read_image 逐页看完，"
    "版式结论 PASS，L75 内部代号 0 命中。写 门A_逐页目检记录_en_v1.1_JAS_2026-12-31.md 与 upgrade_U12_v1_1_compression_JAS.md，"
    "三件新文档与更新后的 论证链自检.md 与 AI使用记录.md 均 writing_check 通过、gate_text FAIL 0 与 WARN 0，"
    "三件新文档 writing-gate PASS，AI使用记录 writing-gate PASS，论证链自检 writing-gate PASS_WITH_WARN 5 项警告非阻断。"
    "未改 v1 稿（40fafacb… 未变）、v0.6 稿、原始数据与阶段 2 结果、STROBE v1、补充表 v1、图件源数据、公开仓库、"
    "投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
    "下一步门 B v1.1 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
)
pool_line = (
    "- 2026-12-31 04:00 新版手册已读（2026-12-30），已完成第③步 U12 JAS 英文升级稿 v1.1 压缩正文至 20 页门槛内并清理 L75 内部代号："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U12（Journal of Applied Statistics 标准）：" + detail
)
prog_line = (
    "- 2026-12-31 04:00 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U12（Journal of Applied Statistics 标准）：" + detail
)
L = pool.read_text(encoding="utf-8").splitlines()
idx = [i for i, l in enumerate(L) if l.startswith("- 2026-12-31 03:48 新版手册已读（2026-12-30），已完成第③步 U11")]
assert len(idx) == 1, idx
L.insert(idx[0] + 1, pool_line)
pool.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
M = prog.read_text(encoding="utf-8").splitlines()
assert not any(x.startswith("- 2026-12-31 04:00") for x in M)
M.append(prog_line)
prog.write_text("\n".join(M) + "\n", encoding="utf-8", newline="\n")
print("inserted pool at line", idx[0] + 2, "progress lines", len(M))
