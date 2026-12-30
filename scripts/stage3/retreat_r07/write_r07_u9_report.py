# -*- coding: utf-8 -*-
"""Write the U9 numbers reconciliation report from check_numbers_en_v1_JAS_result.json."""
import json
import pathlib

BASE = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
R07 = BASE / "_src" / "round027_korea" / "stage3" / "retreat_r07"
J = json.loads((R07 / "check_numbers_en_v1_JAS_result.json").read_text(encoding="utf-8"))
OUT = S3 / "数字对账_en_v1_JAS_2026-12-31.md"

GROUP_TITLES = [
    ("I", "输入冻结与哈希"),
    ("S", "结构与基线"),
    ("P", "面板载入"),
    ("R", "3.1 R 算子与 2003 异常"),
    ("H", "2002 与 2003 历史年报算术"),
    ("L", "3.2 长期形态、窗口与分段趋势"),
    ("D", "3.3 2024 至 2025 分解、舍入界与盈亏平衡"),
    ("C", "3.4 闭合、缺口分摊与行业构成"),
    ("B", "3.5 断点方向与 R9 区间"),
    ("E", "3.6 外部官方基准"),
    ("U", "3.7 与表 4 趋势不确定性"),
    ("M", "3.8 指标 8102 与季度附件"),
    ("T", "摘要、含义与结论复述一致"),
    ("W", "表 2 与表 3 逐格"),
]


def group_of(cid):
    return cid.split("-")[0]


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ")


checks = J["checks"]
by_group = {g: [c for c in checks if group_of(c["id"]) == g] for g, _ in GROUP_TITLES}
fails = [c for c in checks if not c["ok"]]
hac = J["hac_diagnostic"]
correct = hac["correct_hac_lag3_pct"]
u3v = hac["u3_hac_lag3_pct"]

lines = []
lines.append("# 数字对账 · Manuscript_en_v1_JAS.md（R-07 第③步 U9，Journal of Applied Statistics 版，2026-12-31）")
lines.append("")
lines.append("> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。本记录是 2026-12-30 新版手册强制维护项，对 R-07 第③步 JAS 英文升级稿 v1 的逐项数字对账。")
lines.append("")
lines.append("- 稿件：`阶段3-B-韩国工作事故统计测量审计/Manuscript_en_v1_JAS.md`（65,108 字节，319 行，SHA-256 `87c6925be3c6f06219415c7354febf52d00d14ff13cfb870aeaa88874747b5b7`）。")
lines.append("- 对账脚本：`_src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_JAS.py`。结果 JSON：`_src/round027_korea/stage3/retreat_r07/check_numbers_en_v1_JAS_result.json`。")
lines.append("- 真源：`阶段2-B-韩国工作事故统计测量审计/stage2_kr_results.json`（14,426 字节，SHA-256 `1516cc86d57a…`）、7 件冻结面板 CSV、`upgrade_U1` 至 `upgrade_U6` JSON 与 6 件 ILOSTAT 冻结文件（清单 `_src/round027_korea/stage3/retreat_r07/ilostat/ilostat_r07_manifest.json`，2,962 字节，SHA-256 `48fc443e7453…`）。")
lines.append(f"- 检查项：{J['assertions']['total']} 项，PASS {J['assertions']['passed']}，FAIL {J['assertions']['failed']}，结论 **{J['status']}**。16 项失败全部来自同一根因（Newey-West HAC 标准误实现），其余 458 项全部通过。")
lines.append("")
lines.append("## 一、检查范围与口径")
lines.append("")
lines.append("1. 输入冻结：v1 稿 65,108 字节 319 行与 SHA-256 未变，v0.6 稿 36,528 字节 `97e8f5f1…` 未变，阶段 2 结果与 7 件面板与 U1 至 U6 JSON 与 STROBE v1 与补充表 S1 至 S6 的字节数与 SHA-256 全部与冻结值一致。")
lines.append("2. 结构与硬项：标题、199 词摘要、4 表 3 图、20 条文献、单一作者声明、匿名无身份 token、无过度声称词、无流程残留与中文标点，均复检。")
lines.append("3. 3.1 R 算子：从年度面板 280 行独立重算 133 个可复算前年比单元、53 个计数单元与 80 个率单元的舍入区间、分离度、允许界与 R5 阈值网格，2002 与 2003 年历史年报数字按算术复核。")
lines.append("4. 3.2 长期形态：1998 与 2025 端点、死亡与疾病序列、R6 全部 27 个起点窗口、R7 分段年化趋势从面板独立重算，并与 U3 JSON 比对。")
lines.append("5. 3.3 分解与舍入：从年度总括行计数重算 2024 至 2025 年率、乘性与对数分解、反事实率、舍入区间、盈亏平衡分母与受害者数、分项分母率与规模层率，并核对表 3 全部 22 行。")
lines.append("6. 3.4 闭合：10 个行业与 6 个规模分项的参保、受害者与死亡合计逐项求和，缺口 156,660 与偏差因子 1.0069325、按比例分摊与极端归单类的降幅全部重算。")
lines.append("7. 3.5 断点与 3.6 外部基准：2014 与 2015 与 2018 三步从面板与历史表重算，R9 区间从印刷率重算。ILOSTAT 致死率与件数与参保人数、LFS 就业从 6 件冻结 CSV 重新解析，27 年比对、24 年率复算、24 年覆盖率与替代分母率与率比恒等式全部重算。")
lines.append("8. 3.7 与表 4 趋势不确定性：从年度面板独立重算五序列 OLS 斜率与 t 区间、留一年刀切范围、残差移动块 bootstrap（块长 4，B=10,000，种子 20261231）复现 U3，并独立按 Newey-West Bartlett 公式重算 HAC 滞后 1 至 4 区间。")
lines.append("9. 3.8 指标 8102 与季度：从 8102 面板与季度面板重算全口径率 0.9879、指标比 2.577982 与舍入区间 [2.5584, 2.6533]，核对 Q2 与 Q3 数值与差值及滞后日期。")
lines.append("10. 摘要、含义与结论：摘要全部数字在正文出现且摘要结论句逐字等于 U4 预写句，4.4 五条读数规则与 4.5 局限与第 5 节结论的数字逐项对回结果，表 2 九行与表 3 全部单元格逐格核对。")
lines.append("")
lines.append("## 二、阻断性发现：Newey-West HAC 标准误量纲错误")
lines.append("")
lines.append("U3 脚本 `upgrade_U3_uncertainty_robustness_JAS.py` 的 `nw_se` 返回 `sqrt(s / sxx)`，其中 `s` 已除以 n，即 `s = (1/n) * [Σh² + 2ΣwΣh_t h_{t-l}]`，`h = resid * (x - xbar)`。OLS 斜率方差的 Newey-West 估计应为 `S / sxx²`，其中 `S = Σh² + 2ΣwΣh_t h_{t-l}`。U3 的写法相当于把方差乘以 `n / sxx` 的倒数关系，标准误被放大 `sqrt(sxx / n)` 倍。对 28 年 x（1998 至 2025），`sxx = Σ(x-xbar)² = 1827`，`sqrt(1827 / 28) = 8.0777` 倍。复算使用 numpy 与 SciPy，并与 statsmodels 的 `OLS.fit(cov_type='HAC', cov_kwds={'maxlags':3})` 对照，后者给出与正确公式一致的标准误 0.0047098（RATE 序列）。")
lines.append("")
lines.append("| 序列 | 年化变化（%） | OLS 95% 区间（百分点） | 正确 HAC 滞后 3 区间（百分点） | U3 记录 HAC 区间（百分点） | 正确宽比 | U3 记录宽比 | 正确区间排除零 |")
lines.append("|---|---:|---|---|---|---:|---:|---|")
order = [("RATE", "Overall injury rate", "[-1.83, -0.59]", "1.47", "11.85"),
         ("LT300_RATE", "Rate, <300 workers", "[-2.39, -1.31]", "1.44", "11.62"),
         ("FATAL_RATE_10K", "Accident fatality rate", "[-6.31, -5.44]", "1.60", "12.94"),
         ("DEATHS", "Deaths", "[-1.30, -0.30]", "1.39", "11.26"),
         ("DISEASE", "Disease cases", "[5.24, 8.77]", "1.42", "11.57")]
ann_map = {"RATE": "-1.21", "LT300_RATE": "-1.85", "FATAL_RATE_10K": "-5.88", "DEATHS": "-0.80", "DISEASE": "6.99"}
ratios = hac["correct_ratios"]
for (code, label, ols, r_ok, r_u3), rat in zip(order, ratios):
    c = correct[code]
    u = u3v[code]
    lines.append(f"| {label} | {ann_map[code]} | {ols} | [{c[0]:.2f}, {c[1]:.2f}] | [{u[0]:.2f}, {u[1]:.2f}] | {rat:.2f} | {r_u3} | {'是' if c[0] * c[1] > 0 else '否'} |")
lines.append("")
lines.append("复算结论与当前记录的文件冲突共 16 项检查，分四类：")
lines.append("")
lines.append("1. U3 三个文件（脚本、JSON、MD）：五序列 `hac_lag3_ci95_pct` 与 `hac_grid` 全部偏宽，`Q3-HAC` 断言把四序列含零写死，MD 第六节与结论与读者含义段写四序列含零。")
lines.append("2. U4 三个文件：读者含义 I3 的 `hac3_excludes_zero_count` 记录 1（正确为 5），`hac_over_ols` 宽比记录 11.26 至 12.94（正确为 1.39 至 1.60），I3 表五行 HAC 区间与读法句照录 U3，CLAIM-7 与五条读数规则 C4 的描述文字需同步。")
lines.append("3. JAS v1 主稿 `Manuscript_en_v1_JAS.md` 7 处：3.7 节第二至三句、表 4 五行 HAC 列与表注倍数句、4.4 节第三条读数规则、4.5 节局限中 HAC 四序列含零句。正确写法为五序列 HAC 滞后 3 区间均排除零，宽比为 OLS 的 1.39 至 1.60 倍。")
lines.append("4. 配套与记录文件：`Supplementary_Tables_S1_S6_Korea_JAS.md` S6 面板 B 五行 HAC 滞后 1 至 4 与表注，`upgrade_U6_innovation_JAS.md` 与 `创新性评估.md` 中 HAC 仅事故死亡率排除零与 11.26 至 12.94 倍句，`论证链自检.md`、`AI使用记录.md` 中 U3 与 U4 与 U8 的 HAC 表述，`upgrade_U7_assembly_v1_JAS.md` 与 `upgrade_U8_strobe_supp_v1_JAS.md` 相关句。STROBE v1 第 12a 与第 19 条只写 HAC 方法名与局限类别，不含 HAC 数值，修正为同行内替换后 319 行行号不变，锚点仍须重跑校验。")
lines.append("")
lines.append("不受影响且已复现一致的量：OLS 斜率与 t 区间、留一年刀切范围与最大偏离 0.65 个百分点、残差块 bootstrap 区间（五序列逐位复现）、全部三套区间的其它数值、R1 至 R9 与 U1 至 U4 的其余所有数字。")
lines.append("")
lines.append("## 三、分组检查结果")
lines.append("")
lines.append("| 组 | 范围 | 检查数 | PASS | FAIL |")
lines.append("|---|---|---:|---:|---:|")
for g, title in GROUP_TITLES:
    cs = by_group[g]
    lines.append(f"| {g} | {title} | {len(cs)} | {sum(1 for c in cs if c['ok'])} | {sum(1 for c in cs if not c['ok'])} |")
lines.append(f"| 合计 | 全部 | {len(checks)} | {J['assertions']['passed']} | {J['assertions']['failed']} |")
lines.append("")
lines.append("### 失败项（16 项）")
lines.append("")
lines.append("| 编号 | 检查内容 | 结果 | 复算细节 |")
lines.append("|---|---|---|---|")
for c in fails:
    lines.append(f"| {c['id']} | {esc(c['desc'])} | FAIL | {esc(c['detail'])} |")
lines.append("")
lines.append("### 通过项要点")
lines.append("")
lines.append("- 输入冻结：22 件输入文件字节数与 SHA-256 全部未变，阶段 2 主复核 533 项与历史复核 160 项为 0 失败，U1 至 U4 断言数 76、66、61、55 全部通过。")
lines.append("- R 算子：133 个可复算单元中 132 个舍入相容，唯一异常为 DEATHS 2003，印刷 10.9% 对复算 3.69%，区间 [3.646%, 3.724%] 与 [10.85%, 10.95%] 分离 7.126 个百分点，允许界 0.094 个百分点，为允许界 75.9 倍。R5 阈值 0.04 给出 11 个失配，0.05 至 0.50 给出 1 个，区间相交规则同报该单元。")
lines.append("- 3.2 与 R6 与 R7：1998 至 2025 端点与 27 个起点窗口与分段年化趋势从面板独立重算与 U3 JSON 逐项一致，27 窗 15 降 2 平 10 升，范围 -27.78% 至 +35.42%，2018 年后 7 起点 4 升 1 平 2 降。")
lines.append("- 3.3 分解：2024 至 2025 年率由 0.6665% 降至 0.6466%，分子效应 +3.0531%，分母效应 -5.8620%，净变化 -2.9879%，对数分解与份额与反事实率 0.6869% 与盈亏平衡 22,074,560 与 151,661 全部重算一致，表 3 22 行逐格一致。")
lines.append("- 3.4 闭合：行业与规模两套分项参保合计均为 22,597,776，缺口 156,660 与 0.6885%，偏差因子 1.0069325，按比例分摊因子 0.993115，极端归单类最大降幅其他服务业 1.16%、制造业 3.66%、建筑业 6.26%，采矿业与渔业超过 90%，300 人及以上降幅 -15.11% 至 -12.02% 对 300 人以下 -1.14% 至 -0.30%。")
lines.append("- 3.5 与 3.6：三步方向一致性 2014 年 -1、2015 年 +1、2018 年 -1，2018 年复算 +10.80% 与分母效应 -2.69%，R9 三个区间均排除零。ILOSTAT 27 年中 19 年一致，8 年偏离 0.62 至 2.43，2024 与 2025 年 3.86 与 3.83 对 3.861 与 3.832，LFS 覆盖 36.67% 至 78.79%（升 42.11 个百分点），替代分母下伤害率 +2.39% 对官方 -2.99%，事故死亡率 +4.76% 对 -0.78%，率比恒等式残差小于 1e-12。")
lines.append("- 3.8：8102 全口径率 0.9879，1514 事故率 0.3832，精确比 2.577982 等于 1 + 1,376/872，印刷比 2.605 落在舍入区间 [2.5584, 2.6533]，Q2 与 Q3 数值与差值 0.18 个百分点、42,156、515 与日期滞后 1 天与 1 季度全部一致。")
lines.append("- 复述一致：摘要 199 词与结论逐字采用 U4 预写段，4.4 五条读数规则数字（5.38 与 5.54 与 63.20 个百分点与 75.9 倍与 19/27 与 42.11 与 23.21）全部对回结果，表 2 九行与年度面板一致。")
lines.append("")
lines.append("## 四、结论与下一步")
lines.append("")
lines.append(f"1. U9 数字对账完成，判定 **{J['status']}**：{J['assertions']['total']} 项中 {J['assertions']['passed']} 项通过，{J['assertions']['failed']} 项失败，根因只有一处，为 U3 的 Newey-West HAC 标准误量纲错误。其余 458 项覆盖 U1 至 U4 与 ILOSTAT 与 LFS 与 R5 至 R9 的数值全部通过。")
lines.append("2. 按 2026-12-28 至 2026-12-30 用户令与 `质量标准.md` 第九节零容忍，本稿在修正前不得进入门 A 校样与门 B 复评，不得投稿。")
lines.append("3. 下一步 U10 修正 U3 `nw_se` 为 `sqrt(S / sxx**2)`，保留 1.96 的 HAC 区间口径并在 U3 文档写明，重跑 U3 脚本生成新 JSON 与 MD。随后级联更新 U4（I3 计数与宽比与表与读法句）、U6 与创新性评估、JAS v1 主稿 7 处与表 4、补充表 S6、STROBE v1、论证链自检与 AI使用记录，更新 U7 与 U8 校验脚本的冻结哈希与断言后重跑，再重跑本对账脚本须 474 项全过。")
lines.append("4. U9 对账只新增对账脚本、结果 JSON 与本记录，未改稿件、U1 至 U8 冻结产物、STROBE、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成并停在 U10 修正。")
lines.append("")
lines.append("## 附录：全部检查项")
lines.append("")
for g, title in GROUP_TITLES:
    cs = by_group[g]
    lines.append(f"### {g}. {title}（{len(cs)} 项，PASS {sum(1 for c in cs if c['ok'])}，FAIL {sum(1 for c in cs if not c['ok'])}）")
    lines.append("")
    lines.append("| 编号 | 检查内容 | 结果 | 细节 |")
    lines.append("|---|---|---|---|")
    for c in cs:
        det = esc(c["detail"])
        if len(det) > 160:
            det = det[:157] + "..."
        lines.append(f"| {c['id']} | {esc(c['desc'])} | {'PASS' if c['ok'] else 'FAIL'} | {det} |")
    lines.append("")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("wrote", OUT.name, OUT.stat().st_size, "bytes", len(lines), "lines")
