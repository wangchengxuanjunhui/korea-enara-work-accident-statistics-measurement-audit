# -*- coding: utf-8 -*-
"""Round-027 Korea stage 1: extract official quotes, attachment list, annual-2025 summary, 2026 Q2/Q3 summaries."""
import os, re, json, html

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, "_cache")


def lines_of(name):
    raw = open(os.path.join(CACHE, name), encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<script[\s\S]*?</script>", " ", raw, flags=re.I)
    body = re.sub(r"<style[\s\S]*?</style>", " ", body, flags=re.I)
    txt = html.unescape(re.sub(r"<[^>]+>", "\n", body))
    return raw, [l.strip() for l in txt.splitlines() if l.strip()]


raw1514, L = lines_of("kr_idx1514.html")
rawstat, LS = lines_of("kr_idx1514_stat_full.html")
raw8102, L8 = lines_of("kr_idx8102.html")

# ---------------- method quotes from indicator page ----------------
def find_block(lines, start_kw, stop_kws, max_lines=60):
    out = []
    for i, l in enumerate(lines):
        if start_kw in l:
            j = i
            while j < len(lines) and j < i + max_lines:
                if j > i and any(k in lines[j] for k in stop_kws):
                    break
                out.append(lines[j])
                j += 1
            return out
    return []

quotes = {"generated_at": "2026-12-29", "source": "kr_idx1514.html / kr_idx1514_stat_full.html / kr_idx8102.html / kr_att_2025_annual.hwp / kr_att_2026Q2.hwpx / kr_att_2026Q3.hwpx", "indicator_1514": {}, "stat_table_notes": {}, "indicator_8102": {}, "annual_2025": {}, "quarterly_2026": {}}

# indicator 1514 blocks
blocks = {
    "지표설명_산업재해통계의_개념": find_block(L, "■ 산업재해통계의 개념", ["■ 산업재해통계의 의의", "지표해석"], 20),
    "지표해석": find_block(L, "■ 산업재해 추이", ["주요 국가의", "■ 변동요인 분석"], 12),
    "변동요인_분석": find_block(L, "■ 변동요인 분석", ["■ 미래 예측", "유의사항"], 12),
    "유의사항": find_block(L, "유의사항", ["관련용어", "지표정보"], 15),
    "관련용어_재해율": find_block(L, "재해율(%) :", ["업무상사고 사망만인율 :"], 8),
    "관련용어_사고사망만인율": find_block(L, "업무상사고 사망만인율 :", ["사망자수(명) :"], 8),
    "관련용어_사망자수": find_block(L, "사망자수(명) :", ["업무상질병자수(명) :"], 12),
    "관련용어_업무상질병자수": find_block(L, "업무상질병자수(명) :", ["재해자수(명) :"], 8),
    "관련용어_재해자수": find_block(L, "재해자수(명) :", ["근로자수(명) :"], 8),
    "관련용어_근로자수": find_block(L, "근로자수(명) :", ["업무상사고 사망자수(명) :"], 3),
    "관련용어_업무상사고_사망자수": find_block(L, "업무상사고 사망자수(명) :", ["지표정보"], 14),
    "지표정보": find_block(L, "지표정보", ["연관지표"], 12),
}
for k, v in blocks.items():
    quotes["indicator_1514"][k] = {"line_count": len(v), "text": "\n".join(v)}

# stat table notes
quotes["stat_table_notes"]["notes"] = "\n".join(LS[335:345])

# indicator 8102
quotes["indicator_8102"]["정의"] = "\n".join(find_block(L8, "정의", ["해설"], 5))
quotes["indicator_8102"]["해설"] = "\n".join(find_block(L8, "해설", ["관련용어"], 8))
quotes["indicator_8102"]["관련용어"] = "\n".join(find_block(L8, "관련용어", ["관련파일"], 6))

# ---------------- attachments list ----------------
att = []
for m in re.finditer(r"<td>(\d+)</td>[\s\S]*?fn_downLoadApndFile\('(\d+)','1514','1'\)\">([^<]+)</a>[\s\S]*?<td>(\d{4}-\d{2}-\d{2})</td>", raw1514):
    att.append({"no": int(m.group(1)), "seq": m.group(2), "title": html.unescape(m.group(3)).strip(), "date": m.group(4)})
att_sorted = sorted(att, key=lambda x: x["no"], reverse=True)
json.dump({"count": len(att_sorted), "items": att_sorted}, open(os.path.join(BASE, "stage1_kr_attachments.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("attachments parsed:", len(att_sorted), "top:", [(a["no"], a["title"], a["date"]) for a in att_sorted[:4]])

# ---------------- 2025 annual text ----------------
ann_txt = open(os.path.join(CACHE, "kr_att_2025_annual_text.txt"), encoding="utf-8").read()

def grab(pattern, text, flags=0):
    m = re.search(pattern, text, flags)
    return m.group(0) if m else None

ann = {}
# total table: pull the block from "Ⅴ 참고 통계표 1. 2025년 산업재해 현황" to "○ 업종별"
i = ann_txt.find("Ⅴ 참고 통계표 1. 2025년 산업재해 현황")
j = ann_txt.find("○ 업종별 (명", i)
total_block = ann_txt[i:j]
ann["total_block"] = total_block
ann["summary_lines"] = [l.strip() for l in total_block.splitlines() if l.strip()][:20]
# numeric anchors
def num(pat, txt=total_block):
    m = re.search(pat, txt)
    return float(m.group(1).replace(",", "")) if m else None
ann["values"] = {
    "재해율_2025": num(r"재해율\(%\)\s+([\d.]+)\s+[\d.]+"),
    "재해율_2024": num(r"재해율\(%\)\s+[\d.]+\s+([\d.]+)"),
    "사고재해율_2025": num(r"사고재해율\s+([\d.]+)\s+[\d.]+"),
    "질병재해율_2025": num(r"질병재해율\s+([\d.]+)\s+[\d.]+"),
    "사망만인율_2025": num(r"사망만인율\(‱\)\s+([\d.]+)\s+[\d.]+"),
    "사고사망만인율_2025": num(r"사고사망만인율\s+([\d.]+)\s+\(([\d.]+)\)"),
    "질병사망만인율_2025": num(r"질병사망만인율\s+([\d.]+)\s+[\d.]+"),
    "재해자수_2025": num(r"재해자수\(명\)\s+([\d,]+)"),
    "재해자수_2024": num(r"재해자수\(명\)\s+[\d,]+\s+([\d,]+)"),
    "사고재해자수_2025": num(r"사고재해자수\s+([\d,]+)"),
    "질병재해자수_2025": num(r"질병재해자수\s+([\d,]+)"),
    "사망자수_2025": num(r"사망자수\(명\)\s+([\d,]+)"),
    "사망자수_2024": num(r"사망자수\(명\)\s+[\d,]+\s+([\d,]+)"),
    "사고사망자수_2025": num(r"사고사망자수\s+([\d,]+)"),
    "질병사망자수_2025": num(r"질병사망자수\s+([\d,]+)"),
    "가입자수_2025": num(r"가입자수\(명\)\s+([\d,]+)"),
    "가입자수_2024": num(r"가입자수\(명\)\s+[\d,]+\s+([\d,]+)"),
    "가입자수_증감": num(r"가입자수\(명\)\s+[\d,]+\s+[\d,]+\s+([\d,]+)"),
    "가입자수_증감률": num(r"가입자수\(명\)\s+[\d,]+\s+[\d,]+\s+[\d,]+\s+([\d.]+)"),
}
ann["사고사망만인율_precise"] = re.search(r"사고사망만인율\s+[\d.]+\s+\(([\d.]+)\)\s+[\d.]+\s+\(([\d.]+)\)", total_block).groups() if re.search(r"사고사망만인율\s+[\d.]+\s+\(([\d.]+)\)", total_block) else None
ann["footnotes"] = [("※" + x).strip() for x in total_block.split("※")[1:]]

# industry table rows (key industries) - take first tokens after label
ind_block = ann_txt[ann_txt.find("○ 업종별 (명"):ann_txt.find("※ 주요업종별")] if "※ 주요업종별" in ann_txt else ""
ind_rows = {}
IND_LABELS = {
    "전체": r"전\s*체",
    "광업": r"광\s*업",
    "제조업": r"제\s*조\s*업",
    "건설업": r"건\s*설\s*업",
    "전기·가스·증기·수도사업": r"전기·가스·증기·수도사업",
    "운수창고통신업": r"운수창고\s*통신업",
    "임업": r"임\s*업",
    "어업": r"어\s*업",
    "농업": r"농\s*업",
    "금융및보험업": r"금융\s*및\s*보험업",
    "기타의사업": r"기타의\s*사업",
}
ROW_PAT = r"\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)\s+(-?[\d,]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d,]+)\s+([\d.]+)\s+([\d,]+)\s+([\d.]+)\s+(-?[\d,]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)"
for key, pat in IND_LABELS.items():
    m = re.search(r"(?:^|\s)" + pat + ROW_PAT, ind_block)
    if m:
        ind_rows[key] = {
            "가입자수_2025": m.group(1), "재해자수_2025": m.group(2), "재해율_2025": m.group(3),
            "가입자수_2024": m.group(4), "재해자수_2024": m.group(5), "재해율_2024": m.group(6),
            "사망자수_2025": m.group(11), "사망만인율_2025": m.group(12),
            "사망자수_2024": m.group(13), "사망만인율_2024": m.group(14),
        }
ann["industry_rows"] = ind_rows

# size table rows
size_block = ann_txt[ann_txt.find("○ 규모별 (명"):ann_txt.find("○ 지방청별")] if "○ 지방청별" in ann_txt else ""
size_rows = {}
for label in ["전    체", "5인 미만", "5인~49인", "50인~99인", "100인~299인", "300인~999인", "1,000인 이상"]:
    pat = re.escape(label) + r"\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)\s+(-?[\d,]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d,]+)\s+([\d.]+)\s+([\d,]+)\s+([\d.]+)\s+(-?[\d,]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)"
    m = re.search(pat, size_block)
    if m:
        size_rows[label.replace(" ", "")] = {
            "가입자수_2025": m.group(1), "재해자수_2025": m.group(2), "재해율_2025": m.group(3),
            "가입자수_2024": m.group(4), "재해자수_2024": m.group(5), "재해율_2024": m.group(6),
            "재해자수_증감": m.group(7), "재해율_증감": m.group(8),
            "재해자수_증감률": m.group(9), "재해율_증감률": m.group(10),
            "사망자수_2025": m.group(11), "사망만인율_2025": m.group(12),
            "사망자수_2024": m.group(13), "사망만인율_2024": m.group(14),
        }
ann["size_rows"] = size_rows
ann["size_block_len"] = len(size_block)
json.dump(ann, open(os.path.join(BASE, "stage1_kr_annual2025.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("annual summary values:", ann["values"])
print("industry rows:", list(ind_rows))
print("size rows:", list(size_rows))

# add annual quotes
quotes["annual_2025"]["총괄"] = "\n".join(ann["summary_lines"])
quotes["annual_2025"]["각주"] = "\n".join(ann["footnotes"])
quotes["annual_2025"]["오류_표기"] = "개요 문단에 재해율 0.65%(전년 대비 0.02‱p 감소)로 퍼밀리어드 기호가 쓰임(표는 -0.02%p)"

# ---------------- 2026 Q2/Q3 HWPX ----------------
def parse_quarter(fname):
    txt = open(os.path.join(CACHE, fname), encoding="utf-8").read()
    d = {"first_1200": txt[:1200]}
    def g(pat):
        m = re.search(pat, txt)
        return (m.group(1) if m else None)
    d["기간"] = g(r"(2026\.\s*\d분기\(누적\)\s*산업재해현황)")
    d["사망만인율"] = g(r"사망만인율:\s*([\d.]+)")
    d["사고사망만인율"] = g(r"사고사망만인율:\s*([\d.]+)")
    d["질병사망만인율"] = g(r"질병사망만인율:\s*([\d.]+)")
    d["사망자수"] = g(r"사망자수:\s*([\d,]+)명")
    d["사고사망자수"] = g(r"사고사망자수:\s*([\d,]+)명")
    d["질병사망자수"] = g(r"질병사망자수:\s*([\d,]+)명")
    d["재해율"] = g(r"재해율:\s*([\d.]+)%")
    d["사고재해율"] = g(r"사고재해율:\s*([\d.]+)%")
    d["질병재해율"] = g(r"질병재해율:\s*([\d.]+)%")
    d["재해자수"] = g(r"재해자수:\s*([\d,]+)명")
    d["사고재해자수"] = g(r"사고재해자수:\s*([\d,]+)명")
    d["질병재해자수"] = g(r"질병재해자수:\s*([\d,]+)명")
    return d

q2 = parse_quarter("kr_att_2026Q2_text.txt")
q3 = parse_quarter("kr_att_2026Q3_text.txt")
q = {"q2": q2, "q3": q3}
json.dump(q, open(os.path.join(BASE, "stage1_kr_quarterly2026.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Q2:", q2["재해율"], q2["재해자수"], q2["사망자수"], q2["사고사망자수"], q2["질병재해자수"])
print("Q3:", q3["재해율"], q3["재해자수"], q3["사망자수"], q3["사고사망자수"], q3["질병재해자수"])

quotes["quarterly_2026"]["q2_overview"] = q2["first_1200"]
quotes["quarterly_2026"]["q3_overview"] = q3["first_1200"]

json.dump(quotes, open(os.path.join(BASE, "stage1_kr_method_quotes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("quotes saved; keys:", list(quotes.keys()))
