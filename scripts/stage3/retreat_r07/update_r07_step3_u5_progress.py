# -*- coding: utf-8 -*-
"""Append R-07 step 3 U5 progress notes to task pool and lane progress."""
import pathlib

ROOT = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
MARKER = "2026-12-31 03:05"
STAMP = "2026-12-31 03:05"

POOL_BULLET = (
    f"  - {STAMP} 新版手册已读（2026-12-30），已完成第③步 U5 JAS 本刊自引并入与参考文献适配：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U5（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U5_selfcitations_JAS.py（49,232 字节、SHA-256 0c9e4117…）、.json（32,736 字节、SHA-256 8036385c…，101 项断言 0 失败，U1 至 U5 累计 359 项）与 .md（16,586 字节、SHA-256 dc531e2e…），后台脚本 _src/round027_korea/stage3/retreat_r07/。"
    "3 条 JAS 本刊自引经 paper_get 与 Crossref works API 与 PubMed 与 Europe PMC 2026-12-31 复核：Xu H, Li X, Grannis S 2022（J Appl Stat 49(11):2789-2804，DOI 10.1080/02664763.2021.1922615，PMID 35909667，PMC9336505，记录链接频率匹配）、Diop ML, Kengne W 2024（51(6):1131-1150，DOI 10.1080/02664763.2023.2179567，PMID 38628444，PMC11018010，整数值时间序列变点检测）、Yang Y, Vu C, Potgieter CJ, Wang X, Kamata A 2026（Online first:1-22，DOI 10.1080/02664763.2026.2646574，无 PMID，易错计数二项卷积推断），cite_batch 3/3 ok，retraction_watch 3 条 0 changed，retraction_check 3/3 clear，交叉验证 clear 只表示 Crossref 无已登记撤稿或更正通知。摘要证据引文 10 条全部为存储摘要子串（Xu 3、Diop 3、Yang 4），Yang 2026 的 Crossref 无摘要字段，摘要取自同源 arXiv 预印本 2506.20596 HTML。"
    "按 JAS 作者年制在 5 个改写块实质并入：Introduction 新增第 5 段 146 词（接 L32 后 L34 前，三种统计文献定位）、Methods A1 段末追加 1 句 31 词（确定性逐格对账与概率记录链接分界）、Methods 新增 B 段 54 词（断点符号一致性与模型化变点检验分界）、Discussion Relation to previous work 新增段 138 词（三组方法边界）、讨论末节段末追加 1 句 25 词（无准确率参数不产生校正计数），合计新增 394 词。首现顺序按阅读顺序扫描为 Xu et al., 2022 -> Diop and Kengne, 2024 -> Yang et al., 2026，每条至少引用 2 次且在 Introduction 与 Discussion 均出现。自引计数 3 条达到不少于 3 条门槛，v0.6 的 16 条文献中 JAS 论文 0 条且姓重复 0 条，JOSE 4 条与 ICSP 4 条不计入。新增句数字 6 个 token 全在白名单（2022、2024、2026、28、156,660、2003），15 组禁用词与 not-but 对仗正则 0 命中，新增句仅引用 3 条 JAS 自引。v0.6 摘要 254 词、正文 3,469 词（Introduction 至 Conclusions），并入后正文 3,863 词，JAS 正文上限 20 页且无固定词数上限，v1 装配目标约 6,000 至 8,000 词。"
    "文档三门禁：upgrade_U5_selfcitations_JAS.md writing_check 通过（破折号 0 分号 0 省略号 0）、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 47.4 low，防御性命中 0，AI 腔 0），论证链自检.md（38,083 字节、SHA-256 72449138…）与 AI使用记录.md（19,687 字节、SHA-256 5dc74032…）同步更新，两件 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 49.6 与 53.0 low，防御性命中 3 与 0 均非阻断，AI 腔 0）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。下一步 U6 创新性重评（目标不低于 36/40）与 JAS 英文升级稿 v1 装配。"
)
PROG_LINE = (
    f"- {STAMP} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-07 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进下一未完成项 R-07 第③步 U5 JAS 本刊自引并入与参考文献适配（Journal of Applied Statistics 标准）："
    "写 阶段3-B-韩国工作事故统计测量审计/upgrade_U5_selfcitations_JAS.py（49,232 字节、SHA-256 0c9e4117…）、.json（32,736 字节、SHA-256 8036385c…，101 项断言 0 失败，U1 至 U5 累计 359 项）与 .md（16,586 字节、SHA-256 dc531e2e…）。"
    "3 条 JAS 本刊自引 Xu 2022（49(11):2789-2804，PMID 35909667，DOI 10.1080/02664763.2021.1922615）、Diop and Kengne 2024（51(6):1131-1150，PMID 38628444，DOI 10.1080/02664763.2023.2179567）、Yang et al. 2026（Online first:1-22，无 PMID，DOI 10.1080/02664763.2026.2646574）经 paper_get 与 Crossref 与 PubMed 与 Europe PMC 复核，cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，10 条证据引文全部为摘要子串（Xu 3、Diop 3、Yang 4），Yang 2026 摘要取自同源 arXiv 2506.20596 HTML。"
    "5 个改写块（Introduction 新增 146 词、Methods A1 追加 31 词、Methods B 段 54 词、Discussion 关系段 138 词、讨论末节 25 词）合计新增 394 词，首现顺序 Xu -> Diop -> Yang，每条至少 2 次且在 Introduction 与 Discussion 均出现。自引 3 条达到门槛，v0.6 的 16 条文献中 JAS 论文 0 条且无重复，JOSE 与 ICSP 自引不计入。新增句数字 6 个 token 全在白名单，15 组禁用词与 not-but 正则 0 命中，仅引用 3 条 JAS 自引。v0.6 摘要 254 词与正文 3,469 词，并入后正文 3,863 词，JAS 正文上限 20 页且无固定词数上限，v1 装配目标约 6,000 至 8,000 词。"
    "文档三门禁：upgrade_U5_selfcitations_JAS.md writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 47.4 low，防御性命中 0，AI 腔 0），论证链自检.md（38,083 字节、72449138…）与 AI使用记录.md（19,687 字节、5dc74032…）同步更新并三过（writing-gate AI 率 49.6 与 53.0 low，防御性 3 与 0 均非阻断）。"
    "未改 Manuscript_draft_v0.6.md（SHA-256 97e8f5f1… 未变）与其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成，下一步 U6 创新性重评（目标不低于 36/40）与 JAS 英文升级稿 v1 装配。"
)

pool_text = POOL.read_text(encoding="utf-8")
prog_text = PROG.read_text(encoding="utf-8")
if MARKER not in pool_text:
    lines = pool_text.splitlines()
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("  - 2026-12-31 02:55"):
            idx = i
            break
    if idx is None:
        raise SystemExit("R-07 02:55 line not found")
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
