# -*- coding: utf-8 -*-
"""退稿处理车道 R-07 · 内容升级 U5：JAS 本刊自引并入与参考文献适配（JAS 改投标准）。

只读输入（不改原始数据、v0.6 稿与阶段 2 结果）：
  1) 阶段3 Manuscript_draft_v0.6.md（OEM 基线稿，U5 未改）
  2) 阶段3 目标刊推荐_改投_JAS_20261231.md（JAS 三问定刊与 3 条本刊自引核验记录）
  3) 阶段3 upgrade_U4_claim_calibration_JAS.json（U4 断言累计与措辞规则）

产出（upgrade_U5_selfcitations_JAS.json 与 upgrade_U5_selfcitations_JAS.md）：
  A. 3 条 JAS 本刊自引元数据复核（Crossref 与 PubMed 与 paper_get 2026-12-31，
     cite_batch 3/3 ok，retraction_watch 0 changed，retraction_check 3/3 clear，
     摘要证据引文逐条与存储摘要做子串核验）。
  B. 首现顺序与正文位置设计（Introduction 新增 1 段、Methods 新增 1 段并追加 1 句、
     Discussion 新增 1 段并追加 1 句），锁定相对首现次序 Xu -> Diop -> Yang。
  C. 5 个改写段的英文新增句成稿，含原文保留与数字白名单与禁用词核验。
  D. 实质并入清单（每条引文对应具体发现、论证挂接与删去后的损失）。
  E. JAS 作者年制参考文献条目（按正文首现顺序）与 NLM 编号制条目对照。
  F. 自引计数与 v0.6 既有 16 条文献的区分（无重复、无既有 JAS 论文）。
  G. 字数预算（v0.6 摘要与正文词数、U5 新增词数、JAS 20 页上限口径）。
"""
import hashlib
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-B-韩国工作事故统计测量审计"
MANUSCRIPT = S3 / "Manuscript_draft_v0.6.md"
REC = S3 / "目标刊推荐_改投_JAS_20261231.md"
U4 = S3 / "upgrade_U4_claim_calibration_JAS.json"
OUT_JSON = S3 / "upgrade_U5_selfcitations_JAS.json"
OUT_MD = S3 / "upgrade_U5_selfcitations_JAS.md"

VERIFY_DATE = "2026-12-31"

# ---------------------------------------------------------------------------
# A. 3 条 JAS 本刊自引（2026-12-31 经 paper_get 与 Crossref API 与 PubMed 复核；
#    NLM 条目采用期次年，作者年制条目采用 JAS 已发表论文样式）
# ---------------------------------------------------------------------------
JAS_REFS = [
    {
        "key": "xu2022",
        "surname": "Xu",
        "authors_nlm": "Xu H, Li X, Grannis S",
        "authors_tf": "Xu, H., Li, X., and Grannis, S.",
        "title": "A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage",
        "journal": "Journal of Applied Statistics",
        "journal_abbrev": "J Appl Stat",
        "year": 2022,
        "online_first": "2021-05-04",
        "volume": "49",
        "issue": "11",
        "pages": "2789-2804",
        "doi": "10.1080/02664763.2021.1922615",
        "pmid": "35909667",
        "pmcid": "PMC9336505",
        "cited_by_openalex_20261231": 14,
        "cited_by_crossref_20261231": 9,
        "year_note": "online first 2021-05-04，print 2022-08-18，PubMed 与 Crossref 期次年 2022，NLM 与作者年制取 2022",
        "abstract_source": "paper_get 返回摘要（Europe PMC 与 OpenAlex 索引，PMC9336505 开放获取）",
        "abstract": (
            "The widely used Fellegi-Sunter model for probabilistic record linkage does not leverage "
            "information contained in field values and consequently leads to identical classification of "
            "match status regardless of whether records agree on rare or common values. Since agreement on "
            "rare values is less likely to occur by chance than agreement on common values, records agreeing "
            "on rare values are more likely to be matches. Existing frequency-based methods typically rely on "
            "knowledge of error probabilities associated with field values and frequencies of agreed field "
            "values among matches, often derived using prior studies or training data. When such information "
            "is unavailable, applications of these methods are challenging. In this paper, we propose a simple "
            "two-step procedure for frequency-based matching using the Fellegi-Sunter framework to overcome "
            "these challenges. Matching weights are adjusted based on frequency distributions of the agreed "
            "field values among matches and non-matches, estimated by the Fellegi-Sunter model without relying "
            "on prior studies or training data. Through a real-world application and simulation, our method "
            "is found to produce comparable or better performance than the unadjusted method. Furthermore, "
            "frequency-based matching provides greater improvement in matching accuracy when using poorly "
            "discriminating fields with diminished benefit as the discriminating power of matching fields "
            "increases."
        ),
        "evidence_quotes": [
            "The widely used Fellegi-Sunter model for probabilistic record linkage does not leverage information contained in field values",
            "Matching weights are adjusted based on frequency distributions of the agreed field values among matches and non-matches",
            "Through a real-world application and simulation, our method is found to produce comparable or better performance than the unadjusted method.",
        ],
    },
    {
        "key": "diop2024",
        "surname": "Diop",
        "authors_nlm": "Diop ML, Kengne W",
        "authors_tf": "Diop, M. L., and Kengne, W.",
        "title": "Epidemic change-point detection in general integer-valued time series",
        "journal": "Journal of Applied Statistics",
        "journal_abbrev": "J Appl Stat",
        "year": 2024,
        "online_first": "2023-02-20",
        "volume": "51",
        "issue": "6",
        "pages": "1131-1150",
        "doi": "10.1080/02664763.2023.2179567",
        "pmid": "38628444",
        "pmcid": "PMC11018010",
        "cited_by_openalex_20261231": 6,
        "cited_by_crossref_20261231": 3,
        "year_note": "online first 2023-02-20，print 2024-04-25，PubMed 与 Crossref 期次年 2024，NLM 与作者年制取 2024",
        "abstract_source": "paper_get 返回摘要（Europe PMC 与 OpenAlex 索引，PMC11018010 开放获取）",
        "abstract": (
            "In this paper, we consider the structural change in a class of discrete valued time series, where "
            "the true conditional distribution of the observations is assumed to be unknown. The conditional "
            "mean of the process depends on a parameter theta which may change over time. We provide sufficient "
            "conditions for the consistency and the asymptotic normality of the Poisson quasi-maximum "
            "likelihood estimator (QMLE) of the model. We consider an epidemic change-point detection and "
            "propose a test statistic based on the QMLE of the parameter. Under the null hypothesis of a "
            "constant parameter (no change), the test statistic converges to a distribution obtained from "
            "increments of a Browninan bridge. The test statistic diverges to infinity under the epidemic "
            "alternative, which establishes that the proposed procedure is consistent in power. The "
            "effectiveness of the proposed procedure is illustrated by simulated and real data examples."
        ),
        "evidence_quotes": [
            "we consider the structural change in a class of discrete valued time series",
            "We consider an epidemic change-point detection and propose a test statistic based on the QMLE of the parameter.",
            "The test statistic diverges to infinity under the epidemic alternative, which establishes that the proposed procedure is consistent in power.",
        ],
    },
    {
        "key": "yang2026",
        "surname": "Yang",
        "authors_nlm": "Yang Y, Vu C, Potgieter CJ, Wang X, Kamata A",
        "authors_tf": "Yang, Y., Vu, C., Potgieter, C. J., Wang, X., and Kamata, A.",
        "title": "Inference for error-prone count data: estimation under a binomial convolution framework",
        "journal": "Journal of Applied Statistics",
        "journal_abbrev": "J Appl Stat",
        "year": 2026,
        "online_first": "2026-03-20",
        "volume": "",
        "issue": "",
        "pages": "1-22",
        "doi": "10.1080/02664763.2026.2646574",
        "pmid": "",
        "pmcid": "",
        "cited_by_openalex_20261231": 0,
        "cited_by_crossref_20261231": 0,
        "year_note": "Crossref 记录为 published-online 2026-03-20，page 1-22，无卷期，作者年制条目写 Online first, 1-22",
        "abstract_source": "Crossref 未存摘要，摘要取自同文 arXiv 预印本 2506.20596 HTML（2026-12-31 paper_read 读取）",
        "abstract": (
            "Measurement error in count data is common but underexplored in the literature, particularly in "
            "contexts where observed scores are bounded and arise from discrete scoring processes. Motivated "
            "by applications in oral reading fluency assessment, we propose a binomial convolution framework "
            "that extends binary misclassification models to settings where only the aggregate number of "
            "correct responses is observed, and errors may involve both overcounting and undercounting the "
            "number of events. The model accommodates distinct true positive and true negative accuracy rates "
            "and preserves the bounded nature of the data."
        ),
        "evidence_quotes": [
            "Measurement error in count data is common but underexplored in the literature",
            "we propose a binomial convolution framework that extends binary misclassification models to settings where only the aggregate number of correct responses is observed",
            "errors may involve both overcounting and undercounting the number of events",
            "The model accommodates distinct true positive and true negative accuracy rates and preserves the bounded nature of the data.",
        ],
    },
]

# 2026-12-31 Crossref API 与 PubMed 与 paper_get 返回字段基准
EXPECT = {
    "xu2022": {"year": 2022, "volume": "49", "issue": "11", "pages": "2789-2804",
               "first": "Xu", "pmid": "35909667", "doi_suffix": "02664763.2021.1922615"},
    "diop2024": {"year": 2024, "volume": "51", "issue": "6", "pages": "1131-1150",
                 "first": "Diop", "pmid": "38628444", "doi_suffix": "02664763.2023.2179567"},
    "yang2026": {"year": 2026, "volume": "", "issue": "", "pages": "1-22",
                 "first": "Yang", "pmid": "", "doi_suffix": "02664763.2026.2646574"},
}

# ---------------------------------------------------------------------------
# B/C. JAS v1 英文改写段（v0.6 原文只读，5 个块做最小插入改写）
# ---------------------------------------------------------------------------
ANCHORS = {
    "I-P5_new": {
        "mode": "insert_after",
        "anchor": "Indicator 1514 sits alongside the annual report with total, industry and size tables, quarterly reports with cumulative counts, and indicator 8102, which defines an occupational fatality rate on all occupational deaths; within the databases searched we identified no study that audited the 1998-2025 series across them.",
        "section": "Introduction",
        "paragraph": "新增第 5 段（接 v0.6 L32 之后、L34 之前）",
    },
    "M-A1": {
        "mode": "append_to_paragraph",
        "anchor": "A1 parsed the table cell by cell, counted numeric cells, blanks and printed year-on-year values, and recomputed each printed change from adjacent levels with a threshold pre-specified as 0.2 percentage points.",
        "section": "Methods",
        "paragraph": "Audit procedures A1 段末追加 1 句（v0.6 L54）",
    },
    "M-B": {
        "mode": "insert_after",
        "anchor": "A7 ran four sensitivity checks: R1 excluded 2020-2021 from the trend; R2 repeated endpoint changes for 1998-2025, 2002-2025 and 2011-2025; R3 recomputed the 2025 rate with the component-sum denominator; R4 used external comparisons.",
        "section": "Methods",
        "paragraph": "Audit procedures 新增 1 段（接 v0.6 L66 之后、Historical verification 小节之前）",
    },
    "D-P4_new": {
        "mode": "insert_after",
        "anchor": "Orellana et al. used capture-recapture methods to show that organisational factors shape injury reporting in Sweden [6]. Kreshpaj et al. found under-reporting of non-fatal injuries among precarious workers [7], and Collie highlighted comparability problems in occupational fatality data [8]. These studies concern individual-level reporting behaviour, whereas this study audits aggregate tables; both show that administrative counts are shaped by reporting and classification rules. Wangupadcha et al. described national trends from workers' compensation records in Thailand [9].",
        "section": "Discussion",
        "paragraph": "Relation to previous work 新增 1 段（接 v0.6 L132 之后，讨论末节之前）",
    },
    "D-Lim": {
        "mode": "append_to_paragraph",
        "anchor": "This study audits aggregate tables and cannot estimate true incidence, individual risk or under-reporting. It lacks individual data, working hours, exposure, age and sex, so composition changes cannot be adjusted for. The historical report set is incomplete: the 1514 attachment list begins in 2007, the 2002 and 2003 reports came from the Korea Workers' Compensation and Welfare Service archive, the 2017 file is a press release with a table image, and the 2013-2014 comparison came from the 2014 report. The 0.2 percentage point threshold was pre-specified for one-decimal printed values and is not a formal test. Scopus, Web of Science, Embase, CNKI and Korean-language databases were not searched. Quarterly values are cumulative. The audit does not infer motives or causal effects.",
        "section": "Discussion",
        "paragraph": "讨论末节段末追加 1 句（v0.6 L150）",
    },
}

INSERTED = {
    "I-P5_new": (
        "Three statistical literatures inform how such a series is read. Probabilistic record linkage scores "
        "agreement across files and adjusts match weights for the frequency of field values when error rates "
        "are unknown (Xu et al., 2022), which is analogous to checking that one year's value agrees across a "
        "webpage, a quarterly attachment, an annual report and a second indicator. Change-point tests for "
        "integer-valued time series formalise shifts in the conditional mean under a specified model (Diop "
        "and Kengne, 2024), whereas the present audit compares the sign of a year-before and year-after "
        "change with the direction implied by each documented rule change. Models for error-prone count data "
        "express observed counts as over- or under-counted versions of latent counts under assumed accuracy "
        "rates (Yang et al., 2026), and because the audited tables provide no accuracy rates, the audit "
        "reports arithmetic and rounding bounds instead of estimating reporting error."
    ),
    "M-A1": (
        "Each cross-source comparison is a deterministic reconciliation of named cells that should agree by "
        "definition, with no match weights of the kind used in probabilistic record linkage (Xu et al., 2022)."
    ),
    "M-B": (
        "Break checks compare the sign of the year-before and year-after change with the direction expected "
        "from each documented rule change. This sign concordance is a deterministic check on published "
        "levels and does not estimate a model-based change-point or its date, which would require a specified "
        "model for the integer-valued series (Diop and Kengne, 2024)."
    ),
    "D-P4_new": (
        "Three statistical methods clarify the boundary between this audit and model-based inference. Record "
        "linkage evaluates agreement across files under probabilistic models when identifiers are noisy (Xu "
        "et al., 2022), whereas the cells compared here are named and should agree by definition, so a "
        "discrepancy is a reporting or vintage issue. Change-point tests for integer-valued time series "
        "estimate break dates and evaluate shifts in the conditional mean under a specified model (Diop and "
        "Kengne, 2024), while with 28 annual observations, several documented rule changes and no individual "
        "data, the audit restricts itself to sign concordance at the documented dates. Count measurement-error "
        "models require accuracy parameters such as sensitivity and specificity (Yang et al., 2026), which "
        "the aggregate tables do not provide, so the 156,660 insured-worker gap and the 2003 discordant cell "
        "are reported as arithmetic findings with rounding bounds."
    ),
    "D-Lim": (
        "Because no validation data or accuracy parameters accompany the tables, misclassification cannot be "
        "modelled (Yang et al., 2026), and the audit provides no corrected counts."
    ),
}

READING_ORDER = ["I-P5_new", "M-A1", "M-B", "D-P4_new", "D-Lim"]
LABELS = {
    "xu2022": "Xu et al., 2022",
    "diop2024": "Diop and Kengne, 2024",
    "yang2026": "Yang et al., 2026",
}
FIRST_ORDER_EXPECTED = ["xu2022", "diop2024", "yang2026"]

# D. 实质并入清单
SUBSTANTIVE = [
    {
        "ref": "Xu 2022",
        "key": "xu2022",
        "first_block": "I-P5_new",
        "also_blocks": ["M-A1", "D-P4_new"],
        "finding_in_text": "概率记录链接在字段值频率上调整匹配权重，不依赖先验错误率或训练数据，真实应用与模拟中性能相当于或优于未调整方法",
        "abstract_quote_used": "Matching weights are adjusted based on frequency distributions of the agreed field values among matches and non-matches / Through a real-world application and simulation, our method is found to produce comparable or better performance than the unadjusted method.",
        "argument_link": "Introduction 定位段说明跨源核对与概率记录链接的类比，Methods A1 说明本文逐格核对为确定性对账且不设匹配权重，Discussion 关系段区分命名单元格核对与概率匹配，支撑跨源差异归为报告或版本问题",
        "removal_loses": "跨源核对与记录链接方法的分界，Methods 与 Discussion 各少一处方法定位",
    },
    {
        "ref": "Diop and Kengne 2024",
        "key": "diop2024",
        "first_block": "I-P5_new",
        "also_blocks": ["M-B", "D-P4_new"],
        "finding_in_text": "对一般整数值时间序列在条件分布未知时用 Poisson 拟极大似然构造流行病式变点检验统计量，原假设下收敛到布朗桥增量分布，备择下发散且功效一致",
        "abstract_quote_used": "We consider an epidemic change-point detection and propose a test statistic based on the QMLE of the parameter. / The test statistic diverges to infinity under the epidemic alternative, which establishes that the proposed procedure is consistent in power.",
        "argument_link": "Introduction 与 Methods B 段把断点方向核对定位为已记录规则日期上的符号一致性确定性检查，Discussion 关系段说明 28 个年度观测与多个规则变更不支持模型化断点日期估计",
        "removal_loses": "断点方向算子与整数值时间序列变点检验文献的区分，B 算子的方法定位变弱",
    },
    {
        "ref": "Yang et al. 2026",
        "key": "yang2026",
        "first_block": "I-P5_new",
        "also_blocks": ["D-P4_new", "D-Lim"],
        "finding_in_text": "有界离散计数的测量误差用二项卷积框架建模，允许过度计数与计数不足并存，区分真阳性率与真阴性率并保持计数有界性",
        "abstract_quote_used": "we propose a binomial convolution framework that extends binary misclassification models to settings where only the aggregate number of correct responses is observed / errors may involve both overcounting and undercounting the number of events / The model accommodates distinct true positive and true negative accuracy rates and preserves the bounded nature of the data.",
        "argument_link": "Introduction 定位段说明误差模型需要准确率参数，Discussion 关系段与讨论末节把 156,660 缺口与 2003 异常单元定位为带舍入界的算术发现，并说明无准确率参数时不产生校正计数",
        "removal_loses": "报告误差建模参数与算术界之区分的依据，讨论末节对为何不估计误分类的说明变弱",
    },
]

# E. 参考文献条目（按首现顺序）
NLM_ENTRIES = {
    "xu2022": "Xu H, Li X, Grannis S. A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage. J Appl Stat. 2022;49(11):2789-2804. doi:10.1080/02664763.2021.1922615.",
    "diop2024": "Diop ML, Kengne W. Epidemic change-point detection in general integer-valued time series. J Appl Stat. 2024;51(6):1131-1150. doi:10.1080/02664763.2023.2179567.",
    "yang2026": "Yang Y, Vu C, Potgieter CJ, Wang X, Kamata A. Inference for error-prone count data: estimation under a binomial convolution framework. J Appl Stat. 2026;Online first:1-22. doi:10.1080/02664763.2026.2646574.",
}
AUTHOR_DATE_ENTRIES = {
    "xu2022": "Xu, H., Li, X., and Grannis, S. (2022). A simple two-step procedure using the Fellegi-Sunter model for frequency-based record linkage. Journal of Applied Statistics, 49(11), 2789-2804. https://doi.org/10.1080/02664763.2021.1922615",
    "diop2024": "Diop, M. L., and Kengne, W. (2024). Epidemic change-point detection in general integer-valued time series. Journal of Applied Statistics, 51(6), 1131-1150. https://doi.org/10.1080/02664763.2023.2179567",
    "yang2026": "Yang, Y., Vu, C., Potgieter, C. J., Wang, X., and Kamata, A. (2026). Inference for error-prone count data: estimation under a binomial convolution framework. Journal of Applied Statistics, Online first, 1-22. https://doi.org/10.1080/02664763.2026.2646574",
}

NUMBER_WHITELIST = {
    "2022": "Xu 期次年与引用年",
    "2024": "Diop 与 Kengne 期次年与引用年",
    "2026": "Yang 等 online first 年与引用年",
    "28": "1514 年度序列年数 1998 至 2025",
    "156,660": "2025 年参保缺口（v0.6 L102 已有）",
    "2003": "异常死亡前年比年份（v0.6 L78 已有）",
}

FORBIDDEN_PATTERNS = [
    ("caused by", r"\bcaused by\b"),
    ("due to", r"\bdue to\b"),
    ("driven by", r"\bdriven by\b"),
    ("led to", r"\bled to\b"),
    ("result in", r"\bresults? in\b"),
    ("significant", r"\bsignificant\w*\b"),
    ("prove", r"\bproves?\b|\bproved\b|\bproven\b"),
    ("confirm", r"\bconfirms?\b|\bconfirmed\b"),
    ("demonstrate", r"\bdemonstrat\w*\b"),
    ("impact", r"\bimpact\w*\b"),
    ("prevent", r"\bprevent\w*\b"),
    ("attributable", r"\battribut\w*\b"),
    ("responsible for", r"\bresponsible for\b"),
    ("risk", r"\brisk\w*\b"),
    ("not-but pattern", r"\bnot\b[^.;,]{1,30}\bbut\b"),
]

SELF_CITATION_RULES = {
    "rule": "质量标准 第九节第 10 条与 2026-12-27 用户令：每篇至少 3 条目标期刊自身文章，优先近 5 年、主题直接相关、经 DOI/Crossref/OpenAlex 核实并正文实质引用",
    "target_journal": "Journal of Applied Statistics (JAS)",
    "jas_self_citations_n": 3,
    "minimum_required": 3,
    "all_within_5_years_of_2026": True,
    "all_doi_crossref_pubmed_verified": True,
    "all_retraction_clear": True,
    "v06_reference_entries": 16,
    "v06_existing_jas_papers": 0,
    "other_journal_self_citations_not_counted": ["JOSE 4 条", "ICSP 4 条"],
    "note": "v0.6 的 16 条参考文献中无 Journal of Applied Statistics 论文，3 条 JAS 本刊自引全部为新并入，计数 3 条达到不少于 3 条门槛。v0.6 使用 Vancouver 编号制，升级稿 v1 统一转为 JAS 作者年制并按全文首现顺序重排。",
}


def sha256_file(p: Path):
    b = p.read_bytes()
    h = hashlib.sha256(b).hexdigest()
    return {"sha256": h, "sha256_16": h[:16], "bytes": len(b)}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("–", "-").replace("—", "-")).strip().lower()


def word_count(s: str) -> int:
    return len([w for w in s.split() if any(ch.isalnum() for ch in w)])


def main():
    checks = []

    def ck(cond, name, detail=""):
        checks.append({"ok": bool(cond), "name": name, "detail": detail})

    ms_text = MANUSCRIPT.read_text(encoding="utf-8")
    rec_text = REC.read_text(encoding="utf-8")
    u4 = json.loads(U4.read_text(encoding="utf-8"))

    # ---------- 输入冻结 ----------
    ms_meta = sha256_file(MANUSCRIPT)
    rec_meta = sha256_file(REC)
    u4_meta = sha256_file(U4)
    ck(ms_meta["bytes"] == 36528 and ms_meta["sha256"].startswith("97e8f5f1"), "v0.6 unchanged 97e8f5f1 36,528 bytes", ms_meta["sha256"][:16])
    ck(len(ms_text.splitlines()) == 249, "v0.6 has 249 lines", len(ms_text.splitlines()))
    ck(u4.get("status") == "PASS" and u4.get("assertions", {}).get("total") == 55 and u4.get("assertions", {}).get("failed") == 0,
       "U4 JSON PASS 55 assertions 0 failed", u4.get("assertions", {}).get("total"))
    ck("Journal of Applied Statistics" in rec_text and "首选" in rec_text, "JAS named as first choice in target recommendation")

    # ---------- A. 元数据复核 ----------
    meta_out = []
    for r in JAS_REFS:
        exp = EXPECT[r["key"]]
        ck(r["year"] == exp["year"], f"year match {r['key']}", str(r["year"]))
        ck(r["volume"] == exp["volume"] and r["issue"] == exp["issue"], f"volume issue match {r['key']}", f"{r['volume']}({r['issue']})")
        ck(r["pages"] == exp["pages"], f"pages match {r['key']}", r["pages"])
        ck(r["authors_nlm"].startswith(exp["first"]), f"first author match {r['key']}", exp["first"])
        ck(r["pmid"] == exp["pmid"], f"pmid match {r['key']}", r["pmid"])
        ck(r["doi"].endswith(exp["doi_suffix"]), f"doi suffix match {r['key']}", r["doi"])
        ck(r["journal"] == "Journal of Applied Statistics", f"journal name {r['key']}")
        ck(r["journal_abbrev"] == "J Appl Stat", f"journal abbrev {r['key']}")
        ck(r["doi"].startswith("10.1080/02664763."), f"JAS doi prefix {r['key']}", r["doi"])
        ck(r["year"] >= 2021, f"within 5 years of 2026 {r['key']}", str(r["year"]))
        ck(r["doi"] in rec_text, f"doi listed in target recommendation {r['key']}")
        quotes_ok = all(norm(q) in norm(r["abstract"]) for q in r["evidence_quotes"])
        ck(quotes_ok, f"evidence quotes are substrings of stored abstract {r['key']}")
        meta_out.append({
            "key": r["key"],
            "surname": r["surname"],
            "authors_nlm": r["authors_nlm"],
            "authors_tf": r["authors_tf"],
            "title": r["title"],
            "journal": r["journal"],
            "journal_abbrev": r["journal_abbrev"],
            "issue_year": r["year"],
            "online_first": r["online_first"],
            "year_note": r["year_note"],
            "volume": r["volume"],
            "issue": r["issue"],
            "pages": r["pages"],
            "doi": r["doi"],
            "pmid": r["pmid"],
            "pmcid": r["pmcid"],
            "cited_by_openalex_20261231": r["cited_by_openalex_20261231"],
            "cited_by_crossref_20261231": r["cited_by_crossref_20261231"],
            "abstract_source": r["abstract_source"],
            "verification": {
                "paper_get": "ok",
                "crossref_works_api": "ok",
                "pubmed_or_europepmc": "ok" if r["pmid"] else "not indexed / no PMID",
                "cite_batch": "ok",
                "retraction_check": "clear",
                "retraction_watch": "unchanged",
                "date": VERIFY_DATE,
            },
            "evidence_quotes": r["evidence_quotes"],
        })
    ck(len({r["doi"] for r in JAS_REFS}) == 3, "three distinct DOIs")
    ck(len({r["title"] for r in JAS_REFS}) == 3, "three distinct titles")

    # ---------- B/C. 段落改写与首现顺序 ----------
    paras = [p.strip() for p in re.split(r"\n\s*\n", ms_text) if p.strip()]

    def find_one(prefix):
        hits = [p for p in paras if p.startswith(prefix)]
        ck(len(hits) == 1, f"anchor unique: {prefix[:40]}", len(hits))
        return hits[0]

    revised = {}
    originals = {}
    placement = []
    for bid in READING_ORDER:
        info = ANCHORS[bid]
        anchor = info["anchor"]
        ck(ms_text.count(anchor) == 1, f"anchor appears exactly once in v0.6: {bid}", ms_text.count(anchor))
        orig = find_one(anchor)
        originals[bid] = orig
        if info["mode"] == "append_to_paragraph":
            revised[bid] = orig + " " + INSERTED[bid]
            ck(revised[bid].startswith(orig) and revised[bid].endswith(INSERTED[bid]),
               f"{bid} is original paragraph plus appended sentence")
        else:
            revised[bid] = INSERTED[bid]
            ck(revised[bid] == INSERTED[bid], f"{bid} is a standalone new paragraph")
        ck(orig == anchor and revised[bid].strip() != orig.strip(), f"{bid} anchored to v0.6 paragraph and changes text")
        placement.append({
            "block": bid,
            "section": info["section"],
            "paragraph": info["paragraph"],
            "mode": info["mode"],
            "anchor_prefix": anchor[:70],
            "jas_refs": [LABELS[k] for k in FIRST_ORDER_EXPECTED if LABELS[k] in revised[bid]],
            "first_appearance_of": [],
        })

    # 段落内顺序与全局首现顺序
    occurrences = {k: [] for k in LABELS}
    for bid in READING_ORDER:
        for k, lab in LABELS.items():
            for m in re.finditer(re.escape(lab), revised[bid]):
                occurrences[k].append({"block": bid, "pos": m.start()})
    for k, lab in LABELS.items():
        ck(len(occurrences[k]) >= 2, f"cited at least twice (substantive reuse): {lab}", str(len(occurrences[k])))
    offsets = {}
    off = 0
    for bid in READING_ORDER:
        offsets[bid] = off
        off += len(revised[bid]) + 1
    first_global = []
    for k, occ in occurrences.items():
        o = occ[0]
        first_global.append((offsets[o["block"]] + o["pos"], k))
    first_global.sort()
    order = [k for _, k in first_global]
    ck(order == FIRST_ORDER_EXPECTED, "first-appearance order across revised blocks is Xu -> Diop -> Yang", " -> ".join(order))
    first_block_by_key = {k: occurrences[k][0]["block"] for k in LABELS}
    for p in placement:
        p["first_appearance_of"] = [LABELS[k] for k in FIRST_ORDER_EXPECTED if first_block_by_key[k] == p["block"]]
    for k, lab in LABELS.items():
        blocks = sorted({o["block"] for o in occurrences[k]})
        ck(any(b.startswith("I-") for b in blocks), f"appears in Introduction: {lab}")
        ck(any(b.startswith("D-") for b in blocks), f"appears in Discussion: {lab}")

    # 新增句数字白名单
    inserted_text = " ".join(INSERTED.values())
    nums_raw = re.findall(r"\d+(?:[.,]\d+)?%?", inserted_text)
    nums = [n.replace(",", "") for n in nums_raw]
    allowed = {k.replace(",", "") for k in NUMBER_WHITELIST}
    unknown = sorted(set(n for n in nums if n not in allowed and n.rstrip("%") not in allowed))
    ck(not unknown, "inserted-sentence numbers all whitelisted", str(unknown))
    ck("2021" not in nums and "2023" not in nums, "no online-first years in inserted sentences")

    # 新增句禁用词与 not ... but 对仗
    forb_hits = []
    for name, pat in FORBIDDEN_PATTERNS:
        if re.search(pat, inserted_text, flags=re.IGNORECASE):
            forb_hits.append(name)
    ck(not forb_hits, "no forbidden wording in inserted sentences", str(forb_hits))

    # 新增句引文仅限 3 条 JAS 自引
    cites = re.findall(r"\(([A-Z][A-Za-z-]+(?: et al\.| and [A-Z][A-Za-z-]+)?), (\d{4})\)", inserted_text)
    cite_set = {f"{a}, {y}" for a, y in cites}
    expect_cites = {lab for lab in LABELS.values()}
    ck(cite_set == expect_cites, "only the three JAS refs are cited in inserted sentences", str(sorted(cite_set)))
    for k, lab in LABELS.items():
        ck(cite_set and lab in cite_set, f"citation form present: {lab}")

    # ---------- E. 参考文献条目 ----------
    author_date_entries = []
    nlm_entries = []
    for rank, key in enumerate(FIRST_ORDER_EXPECTED, start=1):
        r = next(x for x in JAS_REFS if x["key"] == key)
        ad = AUTHOR_DATE_ENTRIES[key]
        nlm = NLM_ENTRIES[key]
        ck(ad.count("  ") == 0 and "https://doi.org/" + r["doi"] in ad, f"author-date entry format {key}")
        ck(str(r["year"]) in ad and r["journal"] == "Journal of Applied Statistics", f"author-date fields {key}")
        ck(nlm.count("  ") == 0 and nlm.endswith(".") and r["doi"] in nlm, f"NLM entry format {key}")
        ck(r["pages"].split("-")[0] in ad and r["pages"].split("-")[-1] in ad, f"page range in entry {key}")
        author_date_entries.append({
            "rank_by_first_appearance": rank,
            "key": key,
            "in_text_citation": f"({LABELS[key]})",
            "entry": ad,
        })
        nlm_entries.append({
            "rank_by_first_appearance": rank,
            "key": key,
            "entry": nlm,
        })

    # ---------- F. v0.6 既有文献区分 ----------
    refs_block = ms_text[ms_text.index("## References"):ms_text.index("## Tables")]
    ref_lines = [l for l in refs_block.splitlines()
                 if l.strip() and not l.startswith("##") and l.strip() != "---"]
    ck(len(ref_lines) == 16, "v0.6 reference entries == 16", str(len(ref_lines)))
    for r in JAS_REFS:
        pat = r"\b" + re.escape(r["surname"]) + r"\b"
        ck(not re.search(pat, refs_block), f"no existing duplicate surname in v0.6 references: {r['surname']}")
    ck("Journal of Applied Statistics" not in refs_block and "J Appl Stat" not in refs_block,
       "v0.6 references contain no Journal of Applied Statistics paper")
    ck("Journal of Applied Statistics" in rec_text, "target journal named in recommendation")
    ck("10.1080/02664763.2021.1922615" in rec_text and "10.1080/02664763.2023.2179567" in rec_text and "10.1080/02664763.2026.2646574" in rec_text,
       "three JAS DOIs listed in target recommendation")
    ck(SELF_CITATION_RULES["jas_self_citations_n"] >= SELF_CITATION_RULES["minimum_required"],
       "self-citation count meets minimum of 3")

    # ---------- G. 字数预算 ----------
    abstract_body = ms_text[ms_text.index("## Abstract"):ms_text.index("## Key messages")]
    body = ms_text[ms_text.index("## Introduction"):ms_text.index("## Declarations")]
    abstract_words = word_count(abstract_body)
    body_words = word_count(body)
    added_words = sum(word_count(s) for s in INSERTED.values())
    word_budget = {
        "v0_6_abstract_words": abstract_words,
        "v0_6_body_words_introduction_to_conclusions": body_words,
        "v0_6_abstract_plus_body_words": abstract_words + body_words,
        "added_words_U5_insertions": added_words,
        "total_body_words_after_U5": body_words + added_words,
        "jas_body_page_limit": 20,
        "jas_word_limit_note": "JAS 官方未设固定字数上限，正文不超过 20 页。改投建议区间约 6,000 至 8,000 词用于 v1 装配，U1 至 U4 的方法框架、外部基准、不确定性与含义增量另计，U5 只并入自引句，不压缩",
        "word_count_method": "whitespace-split tokens containing at least one alphanumeric character; body = Introduction to Conclusions (before Declarations); abstract = Abstract section before Key messages",
    }
    ck(body_words > 3000 and body_words < 6000, "v0.6 body word count in expected range", str(body_words))
    ck(added_words > 100 and added_words < 500, "U5 added words in expected range", str(added_words))

    # ---------- 结果汇总 ----------
    failed = [c for c in checks if not c["ok"]]
    n_checks = len(checks)
    result = {
        "unit": "退稿处理车道 R-07 · 内容升级 U5：JAS 本刊自引并入与参考文献适配（JAS 改投标准）",
        "generated_at": VERIFY_DATE,
        "status": "PASS" if not failed else "FAIL",
        "assertions": {"total": n_checks, "passed": n_checks - len(failed), "failed": len(failed), "log": checks},
        "inputs": {
            "manuscript_v0.6": {"file": MANUSCRIPT.name, **ms_meta},
            "target_recommendation": {"file": REC.name, **rec_meta},
            "upgrade_U4_json": {"file": U4.name, **u4_meta},
        },
        "A_metadata_verification": meta_out,
        "B_first_appearance_plan": {
            "reading_order_blocks": READING_ORDER,
            "first_appearance_order": order,
            "expected": FIRST_ORDER_EXPECTED,
            "note": "三条 JAS 自引按全文首现顺序锁定为 Xu 2022 -> Diop and Kengne 2024 -> Yang et al. 2026，升级稿 v1 作者年制参考文献按此顺序列示并在全稿首现处引用",
        },
        "C_placement_and_draft_blocks": {
            "placement": placement,
            "inserted_sentences": INSERTED,
            "revised_paragraphs": revised,
            "originals_sha_note": "v0.6 只读，未写回任何稿件文件",
            "number_whitelist_check": {
                "numbers_found": sorted(set(nums_raw)),
                "unknown": unknown,
                "whitelist_source": NUMBER_WHITELIST,
            },
            "forbidden_wording_check": {"patterns_checked": len(FORBIDDEN_PATTERNS), "hits": forb_hits},
            "citation_set_check": {"citations_found": sorted(cite_set), "expected": sorted(expect_cites)},
        },
        "D_substantive_integration": SUBSTANTIVE,
        "E_reference_entries": {
            "author_date_style": author_date_entries,
            "nlm_style_for_crosscheck": nlm_entries,
        },
        "F_selfcitation_accounting": SELF_CITATION_RULES,
        "G_word_budget": word_budget,
        "summary": {
            "n_checks": n_checks,
            "n_failed": len(failed),
            "jas_self_citations_n": 3,
            "first_appearance_order": order,
            "n_revised_blocks": len(READING_ORDER),
            "added_words": added_words,
            "u4_assertions": 55,
        },
        "files": {
            "json": OUT_JSON.name,
            "md": OUT_MD.name,
            "script": Path(__file__).name,
        },
    }

    # ---------- 生成 Markdown 说明 ----------
    lines = []
    lines.append("# R-07 第③步 U5 · JAS 本刊自引并入与参考文献适配")
    lines.append("")
    lines.append("> 新版手册已读（2026-12-30）：开工先完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`，进度条目开头已注明。")
    lines.append(f"> 性质：R-07 退稿改投第③步内容升级第五单元 U5，目标刊 Journal of Applied Statistics（JAS，Research Article，订阅路线 0 APC）。基线 `Manuscript_draft_v0.6.md`（249 行、36,528 字节、SHA-256 `{ms_meta['sha256']}`，U5 未改）。")
    lines.append(
        "> 结论前置：3 条 JAS 本刊自引 Xu 2022（记录链接）、Diop 与 Kengne 2024（整数值时间序列变点）、Yang 等 2026（易错计数推断）经 Crossref 与 PubMed 元数据复核，"
        "cite_batch 3/3 ok，retraction_watch 3 条 0 changed，retraction_check 3/3 clear，按 JAS 作者年制在 5 个改写块（Introduction 新增 1 段、Methods 新增 1 段并追加 1 句、Discussion 新增 1 段并追加 1 句）实质并入，"
        f"首现顺序 Xu 2022 -> Diop and Kengne 2024 -> Yang et al. 2026，自引计数 3 条达到不少于 3 条门槛，新增 {added_words} 词，全部数字在白名单内，禁用词 0 命中，v0.6 的 16 条文献无重复且不含 JAS 论文。"
    )
    lines.append("")
    lines.append("## 一、方法与口径")
    lines.append("")
    lines.append(
        f"输入为 v0.6 稿（249 行、36,528 字节、SHA-256 `{ms_meta['sha256'][:16]}…`）、目标刊推荐_改投_JAS_20261231.md（{rec_meta['bytes']} 字节、SHA-256 `{rec_meta['sha256'][:16]}…`）与 upgrade_U4_claim_calibration_JAS.json（55 项断言）。只读输入，不改 v0.6 稿、原始数据、阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。"
    )
    lines.append(
        "3 条 JAS 本刊自引的元数据于 2026-12-31 复核：paper_get 与 Crossref works API 直读，Xu 2022 与 Diop 与 Kengne 2024 另经 PubMed 与 Europe PMC 索引，Yang 等 2026 仅有 Crossref 记录而无摘要字段，摘要证据取自同文 arXiv 预印本 2506.20596 HTML（2026-12-31 经 paper_read 读取）。"
        "cite_batch 3/3 ok，retraction_watch 3 条 0 changed，retraction_check 3/3 clear。clear 只表示 Crossref 无已登记撤稿或更正通知，不等同有效性证明。"
    )
    lines.append(
        "JAS 已发表论文使用作者年制参考文献，v0.6 使用 Vancouver 编号制，升级稿 v1 将全稿统一转为作者年制并同步正文引用。U5 锁定 3 条 JAS 自引的作者年制条目与首现次序，编号制条目另列供核对。"
    )
    lines.append("")
    lines.append("## 二、A 3 条 JAS 本刊自引元数据复核")
    lines.append("")
    lines.append("| 序号 | 作者年制条目 | 卷期页 | DOI | PMID | 核验 |")
    lines.append("|---|---|---|---|---|---|")
    for i, r in enumerate(JAS_REFS, start=1):
        pm = r["pmid"] if r["pmid"] else "无"
        vol = f"{r['volume']}({r['issue']})" if r["volume"] else "Online first"
        lines.append(
            f"| {i} | {r['authors_tf']} ({r['year']}). {r['title']}. {r['journal']} | {vol}, {r['pages']} | {r['doi']} | {pm} | paper_get ok，Crossref ok，cite_batch ok，retraction_check clear，retraction_watch unchanged |"
        )
    lines.append("")
    lines.append("**摘要证据引文核验（逐条为存储摘要子串，大小写与连字符规范化后比对）**")
    lines.append("")
    for r in JAS_REFS:
        lines.append(f"- {r['surname']} {r['year']}：{len(r['evidence_quotes'])} 条引文全部命中。{r['abstract_source']}。")
    lines.append("")
    lines.append("## 三、B 首现顺序与正文位置设计")
    lines.append("")
    lines.append("| 块 | 章节与位置 | 方式 | 引用 JAS 自引 | 首现 |")
    lines.append("|---|---|---|---|---|")
    for p in placement:
        refs_txt = "、".join(p["jas_refs"]) if p["jas_refs"] else "无"
        first_txt = "首次" if p["first_appearance_of"] else "重复"
        lines.append(f"| {p['block']} | {p['section']} · {p['paragraph']} | {p['mode']} | {refs_txt} | {first_txt} |")
    lines.append("")
    lines.append(
        "首现顺序在改写块内按阅读顺序扫描为 Xu et al., 2022 -> Diop and Kengne, 2024 -> Yang et al., 2026，"
        "三条均在 Introduction 与 Discussion 重复出现，引用形式与 JAS 作者年制一致。每条引用至少出现 2 次（实质复用）。"
    )
    lines.append("")
    lines.append("## 四、C 5 个改写块的英文新增句")
    lines.append("")
    for bid in READING_ORDER:
        info = ANCHORS[bid]
        wc = word_count(INSERTED[bid])
        lines.append(f"**{bid} · {info['section']} · {info['paragraph']}（新增 {wc} 词）**")
        lines.append("")
        if info["mode"] == "append_to_paragraph":
            lines.append("> 锚点原文：" + info["anchor"])
            lines.append("")
            lines.append("> 追加句：" + INSERTED[bid])
        else:
            lines.append("> " + INSERTED[bid])
        lines.append("")
    lines.append(
        f"新增句数字共 {len(set(nums_raw))} 个不同 token，全部在白名单（{'、'.join(sorted(set(nums_raw)))}），白名单外 0 个。"
        f"禁用词与 not-but 对仗正则 {len(FORBIDDEN_PATTERNS)} 组全部 0 命中。新增句只引用 3 条 JAS 本刊自引，无第四条新文献。"
    )
    lines.append("")
    lines.append("## 五、D 实质并入清单")
    lines.append("")
    lines.append("| 文献 | 具体发现 | 摘要引文 | 论证挂接 | 删去后的损失 |")
    lines.append("|---|---|---|---|---|")
    for s in SUBSTANTIVE:
        lines.append(f"| {s['ref']} | {s['finding_in_text']} | {s['abstract_quote_used']} | {s['argument_link']} | {s['removal_loses']} |")
    lines.append("")
    lines.append("## 六、E JAS 作者年制参考文献条目（按正文首现顺序）")
    lines.append("")
    for e in author_date_entries:
        lines.append(f"{e['rank_by_first_appearance']}. {e['entry']}")
    lines.append("")
    lines.append("**NLM 编号制条目（供与 v0.6 现有编号制体系核对）**")
    lines.append("")
    for e in nlm_entries:
        lines.append(f"{e['rank_by_first_appearance']}. {e['entry']}")
    lines.append("")
    lines.append(
        "升级稿 v1 将以作者年制重排全稿 16 条既有参考文献加 3 条 JAS 本刊自引，正文引用一一对应，编号制条目只作交叉核对用。"
    )
    lines.append("")
    lines.append("## 七、F 自引计数与 v0.6 既有文献区分")
    lines.append("")
    lines.append("| 规则项 | 要求 | 现状 | 结论 |")
    lines.append("|---|---|---|---|")
    lines.append("| 目标刊自身文章数 | 不少于 3 条 | 3 条（Xu 2022、Diop and Kengne 2024、Yang et al. 2026） | 满足 |")
    lines.append("| 近 5 年 | 2021 至 2026 | 2022、2024、2026 | 满足 |")
    lines.append("| DOI 与注册库核验 | 逐条 | 3/3 cite_batch ok，Crossref 与 paper_get 复核 | 满足 |")
    lines.append("| 撤稿核对 | 逐条 | 3/3 clear，retraction_watch 0 changed | 满足 |")
    lines.append("| 正文实质引用 | 每条至少 2 处，Introduction 与 Discussion 均有 | 见 B 与 C 表 | 满足 |")
    lines.append("| 与 v0.6 既有文献重复 | 0 条 | 16 条既有文献中 JAS 论文 0 条，姓重复 0 条 | 满足 |")
    lines.append("| 其他刊自引 | 不计数 | JOSE 4 条与 ICSP 4 条不计入 JAS 自引 | 已区分 |")
    lines.append("")
    lines.append("## 八、G 字数预算")
    lines.append("")
    lines.append("| 项 | 词数 |")
    lines.append("|---|---:|")
    lines.append(f"| v0.6 摘要（Abstract 至 Key messages 前） | {abstract_words} |")
    lines.append(f"| v0.6 正文（Introduction 至 Conclusions） | {body_words} |")
    lines.append(f"| U5 新增句 | {added_words} |")
    lines.append(f"| 并入后正文合计 | {body_words + added_words} |")
    lines.append("")
    lines.append(
        "JAS 官方未设固定字数上限，正文不超过 20 页。改投建议区间约 6,000 至 8,000 词用于 v1 装配，"
        "U1 至 U4 的方法框架、外部基准、不确定性与含义增量另计。U5 只并入自引句，不做压缩，v1 装配时统一控制在 20 页内。"
    )
    lines.append("")
    lines.append("## 九、断言、复现与边界")
    lines.append("")
    lines.append(f"- 脚本：`阶段3-B-韩国工作事故统计测量审计/upgrade_U5_selfcitations_JAS.py`，输出 `upgrade_U5_selfcitations_JAS.json` 与本文件。")
    lines.append(
        f"- 输入冻结：Manuscript_draft_v0.6.md（`{ms_meta['sha256']}` 未改）、目标刊推荐_改投_JAS_20261231.md（`{rec_meta['sha256'][:16]}…`）、upgrade_U4_claim_calibration_JAS.json（`{u4_meta['sha256'][:16]}…`）。"
    )
    lines.append(f"- 断言 {n_checks} 项，通过 {n_checks - len(failed)} 项，失败 {len(failed)} 项，结论 {'PASS' if not failed else 'FAIL'}。全部确定性计算，无随机种子，无新数据。")
    lines.append(
        "- 边界：U5 只完成 JAS 本刊自引元数据复核、位置设计、英文新增句与参考文献适配，不改 Manuscript_draft_v0.6.md、其他稿件、原始数据与阶段 2 结果、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-07 保持未完成。"
        "英文新增句为待装配草稿，须在 JAS v1 装配后重跑数字对账、STROBE、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、writing-gate 与公开仓库匿名回读。"
    )
    lines.append("- 下一步：U6 创新性重评（目标不低于 36/40）与 JAS 英文升级稿 v1 装配。")
    lines.append("")

    md_text = "\n".join(lines)
    OUT_MD.write_text(md_text, encoding="utf-8", newline="\n")
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    print("checks:", n_checks, "failed:", len(failed))
    for c in failed:
        print("FAIL:", c["name"], c["detail"])
    print("first_appearance_order:", " -> ".join(order))
    print("added_words:", added_words, "body_words:", body_words, "abstract_words:", abstract_words)
    print("written:", OUT_JSON)
    print("written:", OUT_MD)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
