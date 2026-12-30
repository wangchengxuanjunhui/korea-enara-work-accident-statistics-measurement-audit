# -*- coding: utf-8 -*-
"""Append R-07 step 3 U1 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
MARKER = "U1 JAS 测量审计方法框架形式化"

POOL_BULLET = (
    "  - 2026-12-31 02:36 新版手册已读（2026-12-30），已完成第③步 U1 按 JAS 标准形式化测量审计方法框架并复算基准："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U1_framework_JAS.py、upgrade_U1_framework_JAS.json（76 项断言 0 失败）与 upgrade_U1_framework_JAS.md（18,139 字节、SHA-256 f50a8a4c…），"
    "把 A1 至 A7 提炼为六算子 R/D/C/B/M/L（舍入区间一致性、率变化乘性与对数分解、分块闭合与分母偏差恒等式、断点方向一致性、同分母指标分歧、发布时点滞后），"
    "133 个可复算前年比中 132 个区间相交，唯一异常为 2003 年死亡前年比印刷 10.9% 对复算 3.69%，分离 7.126 个百分点（允许舍入界 0.094 个百分点），"
    "率序列 80 个区间相交但允许界中位 1.47 个百分点（印刷两位小数率识别区间宽 2.94 个百分点），"
    "2024 至 2025 年分解 a_V +3.0531%、a_N -5.8620%、净 -2.9879%（乘性与对数恒等式残差小于 1e-12，分母对数份额 s_N 1.9914），"
    "分项分母缺口 156,660 对应偏差因子 1.0069325，2014 与 2018 方向一致性 -1 与 2015 为 +1，"
    "指标 8102 对 1514 比值 2.577982 等于 1+1,376/872，指标页叙述落后 Q3 附件 1 个季度。"
    "按 2026-12-30 新版手册首次建立并维护 阶段3-B-韩国工作事故统计测量审计/论证链自检.md（18,507 字节、SHA-256 635b5497…）与 AI使用记录.md（10,860 字节、SHA-256 94ce3d77…），"
    "两件含新版手册接入核对与责任栏。文档门禁：upgrade_U1_framework_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 49.4 low，防御性 0，AI 腔 0），"
    "论证链自检.md 三过（writing-gate AI 率 49.2 low），AI使用记录.md 三过（writing-gate AI 率 51.2 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U2 外部独立官方基准对照。"
)
PROG_LINE = (
    "- 2026-12-31 02:36 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U1："
    "按 JAS 标准把 A1 至 A7 审计程序提炼为六算子 R/D/C/B/M/L 测量审计框架并复算基准，写 阶段3-B-韩国工作事故统计测量审计/upgrade_U1_framework_JAS.py、.json 与 .md（76 项断言 0 失败，MD 18,139 字节、SHA-256 f50a8a4c…，JSON 10,811 字节、SHA-256 c472845a…）。"
    "结果：133 个可复算前年比中 132 个与舍入区间相交，唯一异常为 2003 年死亡前年比印刷 10.9% 对复算 3.69%，分离度 7.1257 个百分点（允许舍入界 0.0939 个百分点），"
    "计数序列 52/53 一致且最大允许界 0.1178 个百分点，率序列 80/80 区间相交但允许界中位 1.4707 个百分点、最大 2.6474 个百分点，印刷率 0.67 与 0.65 仅给 [-4.4444%, -1.5038%] 识别区间而计数精确变化 -2.9879%；"
    "2024 至 2025 年 rho_V 1.030531、rho_N 1.062271、rho_r 0.970121，a_V +3.0531%、a_N -5.8620%、净 -2.9879%，L_V +3.0075%、L_N -6.0409%、份额 s_V -0.9914 与 s_N +1.9914，反事实率 0.686863%，乘性与对数恒等式残差小于 1e-12；"
    "2025 年行业与规模分项参保合计均 22,597,776 对总括 22,754,436，缺口 156,660（0.6885%），分项分母率 0.6511% 与变化 -2.3153%，偏差因子 1/(1-g)=1.0069325，绝对位移 +0.6725 个百分点；"
    "2014 年率 -10.17% 与 2018 年印刷 +12.50% 复算 +10.80% 的方向一致性 -1，2015 年率 -5.66% 为 +1；"
    "指标 8102 全口径 0.9879 对 1514 事故 0.3832 每万人，精确比 2.577982 等于 1+1,376/872，印刷比 2.605 在舍入区间 [2.5584, 2.6533] 内；"
    "指标页更新 2026-12-08 仍报 Q2 值（0.32%、1,049 人、20,419 例），Q3 附件 2026-12-09 发布（0.50%、118,028 人、1,564 人、584 人、31,496 例），叙述落后 1 个季度且页更新早于附件 1 天；"
    "预写 JAS v1 英文方法节草稿约 650 词。按 2026-12-30 新版手册首次建立 阶段3-B-韩国工作事故统计测量审计/论证链自检.md（18,507 字节、SHA-256 635b5497…）与 AI使用记录.md（10,860 字节、SHA-256 94ce3d77…）。"
    "文档门禁：upgrade_U1_framework_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 49.4 low，防御性 0，AI 腔 0），论证链自检.md 与 AI使用记录.md 均 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 49.2 low 与 51.2 low）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）、v0.1 至 v0.5 稿、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 U2 外部独立官方基准对照。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    in_r07 = False
    for i, ln in enumerate(lines):
        if ln.startswith("- [ ] R-07"):
            in_r07 = True
            continue
        if in_r07 and ln.startswith("  - 2026-12-31 02:27"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 02:27 line not found")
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
