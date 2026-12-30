# -*- coding: utf-8 -*-
import pathlib

pool = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md")
prog = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md")
detail = (
    "按 U9 数字对账根因把 U3 的 nw_se 由 sqrt(s/sxx) 改为 sqrt(S/sxx²)，与 statsmodels HAC 对照一致，"
    "五序列 HAC 滞后 3 区间 RATE [-2.12, -0.30]、LT300 [-2.62, -1.08]、FATAL [-6.57, -5.18]、"
    "DEATHS [-1.50, -0.10]、DISEASE [4.50, 9.54] 全部排除零，宽比 1.39 至 1.60 倍。"
    "重跑 U3 61 项、U4 55 项、U5 101 项、U6 45 项、U8 108 项断言全部 0 失败。"
    "主稿 Manuscript_en_v1_JAS.md 行内修订 3.7 节两句、表 4 五行、表 4 表注、4.4 节第三条读数规则与 4.5 节局限句，"
    "更新为 319 行、65,033 字节、SHA-256 40fafacb…，正文 7,261 词、摘要 199 词（未变），表 2 与表 3 与全部非 HAC 数字零改动。"
    "重建 STROBE_checklist_en_v1_JAS.md（15,524 字节、2825c345…）与 Supplementary_Tables_S1_S6_Korea_JAS.md（27,987 字节、d41db9fe…），"
    "更新 创新性评估.md（22,626 字节、4e13af36…）、upgrade_U7 与 upgrade_U8 说明、论证链自检.md 与 AI使用记录.md。"
    "check_en_v1_JAS.py 242 项与 check_numbers_en_v1_JAS.py 474 项全部 0 失败，写 upgrade_U10_fix_hac_JAS.md，"
    "writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate 全部 PASS 或 PASS_WITH_WARN 无阻断、"
    "check_correspondence_email PASS、paper_quality_gate PASS 100/100。"
    "未改数据、原始来源、阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
    "未投稿未上锁，R-07 保持未完成，下一步重渲染门 A 校样逐页目检与 20 页上限核对，"
    "再做门 B 至少 3 家不同厂商复评 P0 清零与门 C 与公开仓库同步匿名回读。"
)
pool_line = (
    "- 2026-12-31 03:36 新版手册已读（2026-12-30），已完成第③步 U10 JAS 英文升级稿 v1 的 Newey-West HAC 修正与级联重验："
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U10（Journal of Applied Statistics 标准）：" + detail
)
prog_line = (
    "- 2026-12-31 03:36 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 "
    "论文逻辑与AI使用自检_20261230.md。首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
    "推进下一未完成项 R-07 第③步 U10（Journal of Applied Statistics 标准）：" + detail
)
L = pool.read_text(encoding="utf-8").splitlines()
idx = [i for i, l in enumerate(L) if l.startswith("  - 2026-12-31 03:29 新版手册已读（2026-12-30），已完成第③步 U9")]
assert len(idx) == 1, idx
L.insert(idx[0] + 1, pool_line)
pool.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
M = prog.read_text(encoding="utf-8").splitlines()
assert not any(x.startswith("- 2026-12-31 03:36") for x in M)
M.append(prog_line)
prog.write_text("\n".join(M) + "\n", encoding="utf-8", newline="\n")
print("inserted pool at line", idx[0] + 2, "progress lines", len(M))
