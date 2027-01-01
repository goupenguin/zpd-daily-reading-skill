#!/usr/bin/env python3
"""Corpus diagnostics for ZPD readings.

This is deliberately descriptive rather than a pass/fail gate. It compares a
small corpus against its own median so that one article does not become a
global template. It does not score prose quality or replace a human blind read.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import statistics


def strip_footer(text: str) -> str:
    for marker in ("📅 **明天", "**明天", "[选读", "📚 **延伸"):
        if marker in text:
            text = text.split(marker, 1)[0]
    return text


def metrics(path: pathlib.Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    body = strip_footer(raw)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    prose = [p for p in paras if not p.startswith(("#", ">", "!", "---"))]
    han = lambda s: len(re.findall(r"[\u4e00-\u9fff]", s))
    para_lengths = [han(p) for p in prose]
    first_two = para_lengths[:2]
    years = sorted(set(re.findall(r"(?<!\d)(?:18|19|20)\d{2}(?!\d)", body)))
    latin_terms = re.findall(r"[（(]([A-Za-z][A-Za-z0-9\s\-/,&'’\.]{2,56})[）)]", body)
    draft_markers = re.findall(
        r"先看两个顺着时间|先交代清楚实验怎么搭|读到这里.*反驳|停下来想一秒|实验边界|模型边界|详见选读",
        body,
    )
    return {
        "file": path.name,
        "han_chars": han(raw),
        "body_han_chars": han(body),
        "paragraphs": len(prose),
        "mean_paragraph_han": round(statistics.mean(para_lengths), 1) if para_lengths else 0,
        "p90_paragraph_han": round(statistics.quantiles(para_lengths, n=10)[8], 1)
        if len(para_lengths) >= 10 else (max(para_lengths) if para_lengths else 0),
        "first_two_paragraph_han": first_two,
        "distinct_years": len(years),
        "english_parentheticals": len(set(latin_terms)),
        "draft_or_defensive_markers": len(draft_markers),
        "image_count": len(re.findall(r"!\[[^\]]*\]\([^)]*\)", raw)),
        "heading_count": len(re.findall(r"^#{1,6} ", body, flags=re.M)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", help="reading markdown files")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    args = ap.parse_args()
    rows = [metrics(pathlib.Path(f)) for f in args.files]
    numeric = [
        "body_han_chars",
        "paragraphs",
        "mean_paragraph_han",
        "p90_paragraph_han",
        "distinct_years",
        "english_parentheticals",
        "draft_or_defensive_markers",
        "image_count",
        "heading_count",
    ]
    medians = {k: statistics.median([r[k] for r in rows]) for k in numeric}
    for row in rows:
        row["relative_to_corpus_median"] = {
            k: round(row[k] / medians[k], 2) if medians[k] else None for k in numeric
        }
    result = {"files": rows, "medians": medians, "note": "diagnostic only, no quality verdict"}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("ZPD corpus diagnostics (descriptive only)")
        print("median:", json.dumps(medians, ensure_ascii=False))
        for row in rows:
            print(
                f"{row['file']}: chars={row['body_han_chars']} "
                f"paras={row['paragraphs']} p90={row['p90_paragraph_han']} "
                f"years={row['distinct_years']} en={row['english_parentheticals']} "
                f"draft={row['draft_or_defensive_markers']} images={row['image_count']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
