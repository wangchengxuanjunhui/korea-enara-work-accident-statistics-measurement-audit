# -*- coding: utf-8 -*-
import pathlib

pool = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md")
prog = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md")
detail = (
    "JAS 英文升级稿 v1 门 A 校样与逐页目检（Journal of Applied Statistics 标准）："
    "写 GateA_proof_Manuscript_en_v1_JAS.docx 与 .pdf（1,696,147 字节与 839,120 字节，"
    "SHA-256 a824d356… 与 2e0c51cc…，36 页，A4 与 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距与连续行号"
    "与页脚 Page X of Y，行号连续 2 至 733 共 732 个，4 表 216 非空单元格与 Markdown 逐格一致，"
    "3 幅 600 dpi 图位于 p34 至 p36 并与图注同页）。首版 Table 2 表注孤立到 p31，"
    "构建脚本对 Table 2 标题设 page_break_before 后重建，表与表注同落 p31。"
    "写构建与渲染与核验脚本 build_gate_a_proof_korea_v1_JAS.py、render_gate_a_pages_korea_v1_JAS.py、"
    "verify_gate_a_proof_korea_v1_JAS.py 与结果 verify_gate_a_proof_korea_v1_JAS_result.json（79 项断言 0 失败 PASS），"
    "写 门A_逐页目检记录_en_v1_JAS_2026-12-31.md 与 upgrade_U11_gateA_JAS.md，"
    "两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS，"
    "同步更新 论证链自检.md 与 AI使用记录.md。110 dpi 渲染 36 张单页并拼 18 张两页版图全部 read_image 逐页看完，"
    "修正后复看 p29 至 p34 对应 3 张版图，版式结论 PASS。"
    "20 页上限核对：JAS 官网要求使用期刊模板且 Original research 与 review articles 通常不超过 20 manuscript pages，"
    "本机未取得官方模板，按双倍行距 12 pt 校样口径题名至 5. Conclusions 为 p1 至 p25 共 25 页，"
    "超过 20 页门槛，References p26 至 p29、Tables p30 至 p33、Figure legends p34 至 p36，"
    "20 页门槛列 v1.1 整改与阶段 6 终检必办。另发现源稿 L75（校样 p12 行 257）含 "
    "robustness checks (U1 to U3 scripts, 203 assertions, no failure) 内部流水线代号，列 v1.1 必改。"
    "未改 Manuscript_en_v1_JAS.md（40fafacb… 未变）、v0.6、原始数据与阶段 2 结果、STROBE v1、"
    "补充表 S1 至 S6、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成。下一步 v1.1 压缩正文至 20 页门槛内并清理 L75 内部代号，"
    "重跑 check_en、数字对账、STROBE v1.1 与门 A v1.1 逐页校样，"
    "随后门 B 至少 3 家不同厂商复评 P0 清零、门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。"
)
pool_line = (
    "- 2026-12-31 03:48 新版手册已读（2026-12-30），已完成第③步 U11 JAS 英文升级稿 v1 门 A 校样与逐页目检："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U11（Journal of Applied Statistics 标准）：" + detail
)
prog_line = (
    "- 2026-12-31 03:48 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U11（Journal of Applied Statistics 标准）：" + detail
)
L = pool.read_text(encoding="utf-8").splitlines()
idx = [i for i, l in enumerate(L) if l.startswith("  - 2026-12-31 03:36 新版手册已读（2026-12-30），已完成第③步 U10")]
assert len(idx) == 1, idx
L.insert(idx[0] + 1, pool_line)
pool.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
M = prog.read_text(encoding="utf-8").splitlines()
assert not any(x.startswith("- 2026-12-31 03:48") for x in M)
M.append(prog_line)
prog.write_text("\n".join(M) + "\n", encoding="utf-8", newline="\n")
print("inserted pool at line", idx[0] + 2, "progress lines", len(M))
