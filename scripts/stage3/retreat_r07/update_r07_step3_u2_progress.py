# -*- coding: utf-8 -*-
"""Append R-07 step 3 U2 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
MARKER = "2026-12-31 02:42"
STAMP = "2026-12-31 02:42"

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U2 外部独立官方基准对照：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "2026-12-31 经 ILOSTAT 公开 API 获取并冻结 6 个韩国过滤文件（ref_area=KOR，无需密钥，清单 ilostat_r07_manifest.json 2,962 字节、SHA-256 48fc443e…，存 _src/round027_korea/stage3/retreat_r07/ilostat/，取数脚本 fetch_external_ilostat_r07.py），用 ADM-IR 致死序列（参考人群参保人员）与 LFS 经济活动人口调查就业人数（15 岁及以上）做两个外部官方基准。"
    "基准一：ILOSTAT 致死率对 1514 事故死亡率乘 10，1999 至 2025 年 27 个可比年中 2007 至 2025 年 19 年全部在 0.05 每十万舍入容差内一致，1999 至 2006 年 8 年全部超出（最大绝对差 2.43 每十万，2001 年，最小 0.62，1999 年），2024 与 2025 年 ILOSTAT 3.86 与 3.83，件数 827 与 872 与年报一致，参考人群 21,420.560 与 22,754.436 千人等于总括参保 21,420,560 与 22,754,436，24 个有人数年份率对件数除人数复算最大残差 0.004729 不超过 0.005，非致死两个指标仅有韩国 1977 至 1993 年数据、1998 至 2025 年 0 观测。"
    "基准二：参保覆盖 1999 年 36.67%、2017 年 69.08%、2024 年 74.65%、2025 年 78.79%，1999 至 2025 年升 42.11 个百分点，参保增 205.79% 对 LFS 就业增 42.33%，2017 至 2025 年升 9.71 个百分点，2024 至 2025 年升 4.14 个百分点，参保增 6.23% 对 LFS 就业增 0.65%，乘性恒等式 1.062271 等于 1.006474 乘 1.055438，对数分解覆盖贡献 5.40 个百分点，按 2024 年覆盖推算 2025 年参保 21,559.241 千人，实际 22,754.436 千人，超出 1,195.195 千人（5.54%）。"
    "替代分母：LFS 就业分母下伤害率 2024 与 2025 年 0.4975% 与 0.5094%，变化 +2.39% 对官方精确 -2.99%，事故死亡率 2.8820 与 3.0193 每十万，变化 +4.76% 对 ILOSTAT 印刷 -0.78%，方向反转，差 5.38 与 5.54 个百分点，1999 至 2025 年事故死亡率官方降 79.82% 对 LFS 分母降 56.61%，差 23.21 个百分点，2017 至 2025 年 -26.20% 对 -15.85%，差 10.36 个百分点，2021 至 2025 年 -10.30% 对 -0.08%，24 个配对年官方复算率除 LFS 分母率精确等于就业除参保（残差小于 1e-12，2025 年 1.269247）。"
    "写 upgrade_U2_external_benchmark_JAS.py 与 .json（27,000 字节、SHA-256 aad029d8…，66 项断言 0 失败）与 .md（16,003 字节、SHA-256 91edcfce…，含 JAS v1 英文方法与结果草稿）。"
    "文档三门禁：upgrade_U2_external_benchmark_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 52.4 low，防御性 0，AI 腔 0），论证链自检.md（21,677 字节、SHA-256 6204d897…）与 AI使用记录.md（13,242 字节、SHA-256 0143b779…）同步更新并三过（writing-gate AI 率 49.2 与 51.1 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U3 不确定性与至少三项稳健性敏感性分析。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U2 外部独立官方基准对照："
    "ILOSTAT 公开 API 2026-12-31 获取并冻结 6 个韩国过滤文件（ref_area=KOR，清单 ilostat_r07_manifest.json 2,962 字节、SHA-256 48fc443e…，取数脚本 fetch_external_ilostat_r07.py），"
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U2_external_benchmark_JAS.py、.json 与 .md（66 项断言 0 失败，MD 16,003 字节、SHA-256 91edcfce…，JSON 27,000 字节、SHA-256 aad029d8…）。"
    "基准一：ILOSTAT ADM-IR 致死率（参考人群参保人员）对 1514 事故死亡率乘 10，1999 至 2025 年 27 个可比年中 2007 至 2025 年 19 年全部在 0.05 每十万舍入容差内一致，1999 至 2006 年 8 年全部超出（最大绝对差 2.43，2001 年），2024 与 2025 年 ILOSTAT 3.86 与 3.83、件数 827 与 872 与年报一致、参考人群 21,420.560 与 22,754.436 千人等于总括参保，24 个有人数年份率复算最大残差 0.004729，非致死指标仅有韩国 1977 至 1993 年数据。"
    "基准二：LFS 经济活动人口调查就业人数作独立分母，参保覆盖 1999 年 36.67%、2017 年 69.08%、2024 年 74.65%、2025 年 78.79%，2024 至 2025 年升 4.14 个百分点，参保增 6.23% 对 LFS 就业增 0.65%，乘性恒等式 1.062271 等于 1.006474 乘 1.055438，对数分解覆盖贡献 5.40 个百分点，按 2024 年覆盖推算 2025 年参保 21,559.241 千人，实际 22,754.436 千人，超出 1,195.195 千人（5.54%）。"
    "替代分母下伤害率 0.4975% 与 0.5094%，变化 +2.39% 对官方 -2.99%，事故死亡率 2.8820 与 3.0193 每十万，变化 +4.76% 对 ILOSTAT 印刷 -0.78%，方向反转，差 5.38 与 5.54 个百分点，1999 至 2025 年事故死亡率官方降 79.82% 对 LFS 分母降 56.61%，差 23.21 个百分点，2017 至 2025 年 -26.20% 对 -15.85%，2021 至 2025 年 -10.30% 对 -0.08%，24 个配对年官方复算率除 LFS 分母率精确等于就业除参保（残差小于 1e-12，2025 年 1.269247）。"
    "文档门禁：upgrade_U2_external_benchmark_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 52.4 low，防御性 0，AI 腔 0），论证链自检.md（21,677 字节、SHA-256 6204d897…）与 AI使用记录.md（13,242 字节、SHA-256 0143b779…）同步更新并三过（writing-gate AI 率 49.2 与 51.1 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 U3 不确定性与至少三项稳健性敏感性分析。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    in_r07 = False
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("- [ ] R-07"):
            in_r07 = True
            continue
        if in_r07 and ln.startswith("  - 2026-12-31 02:36"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 02:36 line not found")
    lines.insert(idx + 1, POOL_BULLET)
    POOL.write_text("\n".join(lines) + ("\n" if pool_text.endswith("\n") else ""), encoding="utf-8", newline="\n")
    print("POOL inserted after line", idx + 1)
else:
    print("POOL already has marker")
if MARKER not in prog_text:
    lines = prog_text.splitlines()
    lines.append(PROG_LINE)
    PROG.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("PROG appended")
else:
    print("PROG already has marker")
print("pool marker", MARKER in POOL.read_text(encoding="utf-8"), "prog marker", MARKER in PROG.read_text(encoding="utf-8"))
