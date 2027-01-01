#!/usr/bin/env python3
"""
ZPD Daily Reading — Structural Readability & Anti-Bloat Linter (v3.4)
Zero external dependencies (Python stdlib only).

Purpose:
  Guard comfortable, signal-dense 8-10 min daily reading WITHOUT brittle word blacklists:
    1. Main-body citation density (prevent stuffing 8-11 papers into one piece)
    2. Main-body parenthetical English clutter (prevent dense academic-abstract feel)
    3. AI draft scaffolding & defensive boilerplate leaks (top syllabus wall, draft-hosting lines, defensive warning banners)
    4. Chopped telegraph fragmentation, length bounds & broken local image links
"""

import argparse
import pathlib
import re
import sys


# Windows PowerShell often exposes a GBK stdout. Keep diagnostics complete when
# warnings contain Unicode symbols such as ⚠️ or Chinese punctuation.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")


DRAFT_LEAK_PATTERNS = [
    (r"^>\s*(?:🎯|🔗|📚)\s*\*\*(?:所属模块|承接|核心原典)", "顶部挂了 AI 教案元数据墙（所属模块/承接/完整英文书目），请直接标题开讲，文献明细沉到底部或选读"),
    (r"(?:先看两个顺着时间|先交代清楚实验是怎么搭的|读到这里，?你完全可以提出|停下来想一秒这多出来的)", "正文泄漏了 AI 写稿主持词/后台自检口令，请直接讲事实或故事本身"),
    (r"^[⚠️\*]*\s*\*\*(?:实验边界|模型边界|类比失效边界|类比与模型的边界)\*\*", "正文插了防御性免责小牌子（⚠️ 边界），若真影响判断请自然融进叙事，否则直接删掉"),
    (r"[（(](?:详单见选读|细节与延伸文献见选读|细节见选读|详见选读)[）)]", "正文里打括号指路选读，像交作业汇报，请删掉括号指路，选读统一留在文末链接"),
]


def strip_footer(text: str) -> str:
    lines = text.splitlines()
    body_lines = []
    for ln in lines:
        s = ln.strip()
        if (
            s.startswith("📅 **明天")
            or s.startswith("**明天")
            or s.startswith("**下篇")
            or s.startswith("[选读")
            or s.startswith("📚 **延伸")
            or s.startswith("> 📅")
        ):
            break
        body_lines.append(ln)
    return "\n".join(body_lines)


def extract_citation_years(body: str) -> list:
    unit_suffix = r"(?:\s*(?:元|美元|人民币|日元|雷亚尔|英镑|欧元|块|万|亿|人|个|次|倍|天|周|月|小时|分钟|秒|厘米|米|公里|页|行|字|款|家|只|份|封|台|期|px|ms|%))"
    years = set()
    for m in re.finditer(r"(?<!\d)(1[789]\d{2}|20[012]\d)(?!\d)", body):
        yr = m.group(1)
        tail = body[m.end() : m.end() + 8]
        if re.match(unit_suffix, tail):
            continue
        head = body[max(0, m.start() - 6) : m.start()]
        if re.match(r"^(?:\s*年|\s*[)）,;、\.–\-])", tail) or re.search(r"[（(,，、]\s*$|在\s*$", head):
            years.add(yr)
    return sorted(years)


def analyze(path: pathlib.Path, max_years: int = 5, max_en_brackets: int = 6) -> dict:
    raw = path.read_text(encoding="utf-8")
    body = strip_footer(raw)

    han_total = len(re.findall(r"[\u4e00-\u9fff]", raw))
    han_body = len(re.findall(r"[\u4e00-\u9fff]", body))
    citation_years = extract_citation_years(body)

    en_brackets = []
    for m in re.finditer(r"[（(]([A-Za-z][A-Za-z0-9\s\-/,&'’\.]{2,56})[）)]", body):
        inner = m.group(1).strip()
        if re.search(r"\b(?:1[789]\d{2}|20\d{2})\b", inner):
            continue
        if re.match(r"^(?:Day\s*\d+|p|t|F|r|M|SD|N|RMSE|d|P\s*=|Access|Table|Fig)\b", inner):
            continue
        if inner.startswith("http"):
            continue
        if inner not in en_brackets:
            en_brackets.append(inner)

    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    max_short_run = 0
    cur_run = 0
    for p in paras:
        if (
            p.startswith("#")
            or p.startswith(">")
            or p.startswith("-")
            or p.startswith("*")
            or p.startswith("!")
            or p.startswith("$$")
            or re.match(r"^\d+\.", p)
            or p == "---"
        ):
            cur_run = 0
            continue
        h = len(re.findall(r"[\u4e00-\u9fff]", p))
        if h <= 35:
            cur_run += 1
            max_short_run = max(max_short_run, cur_run)
        else:
            cur_run = 0

    draft_leaks = []
    for idx, ln in enumerate(body.splitlines(), 1):
        for pat, msg in DRAFT_LEAK_PATTERNS:
            if re.search(pat, ln.strip()):
                draft_leaks.append(f"L{idx}: {msg}")

    missing_assets = []
    for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", raw):
        target = m.group(1).strip()
        if target.startswith("http"):
            continue
        tp = pathlib.Path(target) if pathlib.Path(target).is_absolute() else (path.parent / target).resolve()
        if not tp.exists():
            missing_assets.append(target)

    warnings = []
    if han_total < 1500:
        warnings.append(f"字数偏薄（{han_total} 汉字 < 1500），确认是否把核心实验过程压太扁")
    elif han_total > 3200:
        warnings.append(f"字数偏长（{han_total} 汉字 > 3200），请删掉读者用不上的学术碎账与铺垫废话")
    if len(citation_years) > max_years:
        warnings.append(
            f"正文出现 {len(citation_years)} 个不同年份文献（{', '.join(citation_years)} > 上限 {max_years}）："
            "请只保留 1–2 个核心主实验，其余移入选读。"
        )
    if len(en_brackets) > max_en_brackets:
        warnings.append(
            f"正文括号英文过多（{len(en_brackets)} 处 > 上限 {max_en_brackets}）：{', '.join(en_brackets[:8])}。"
            "只保留 2–3 个真正核心的新术语即可。"
        )
    if max_short_run >= 4:
        warnings.append(f"检测到连续 {max_short_run} 段超短段落（≤35 汉字），疑似碎短句电报腔。")
    for dl in draft_leaks:
        warnings.append(dl)
    if missing_assets:
        warnings.append(f"缺失本地图片文件：{', '.join(missing_assets)}")

    return {
        "file": str(path),
        "han_total": han_total,
        "han_body": han_body,
        "citation_years": citation_years,
        "en_brackets": en_brackets,
        "max_short_run": max_short_run,
        "draft_leaks": draft_leaks,
        "missing_assets": missing_assets,
        "warnings": warnings,
    }


def main():
    ap = argparse.ArgumentParser(description="ZPD Daily Reading Structural Readability Linter (v3.4)")
    ap.add_argument("files", nargs="+", help="Markdown reading file(s) to check")
    ap.add_argument("--max-years", type=int, default=5, help="Max distinct citation years in main body (default 5)")
    ap.add_argument("--max-en-brackets", type=int, default=6, help="Max English parentheticals in main body (default 6)")
    args = ap.parse_args()

    any_warn = False
    for f in args.files:
        p = pathlib.Path(f)
        res = analyze(p, max_years=args.max_years, max_en_brackets=args.max_en_brackets)
        status = "PASS" if not res["warnings"] else f"WARN ({len(res['warnings'])})"
        print(
            f"[{status}] {p.name} | {res['han_total']} 汉字 | "
            f"正文年份={len(res['citation_years'])} | 英文括号={len(res['en_brackets'])} | "
            f"草稿/防御泄漏={len(res['draft_leaks'])} | 碎段连击={res['max_short_run']}"
        )
        for w in res["warnings"]:
            any_warn = True
            print(f"   - {w}")
    sys.exit(1 if any_warn else 0)


if __name__ == "__main__":
    main()
