#!/usr/bin/env python3
"""Analyze a Google Search Console performance export (local CSV only).

Accepts GSC export columns in English or Vietnamese: query/page,
clicks, impressions, CTR, position. Reports top queries, striking-distance
opportunities (position 4-20), low-CTR pages, branded vs non-branded split,
and query cannibalization when both query and page columns exist.
This reads an export file the site owner provides; it never invents GSC
data and cannot access Search Console by itself.
Usage:
  python3 scripts/gsc_analyze.py examples/gsc-export-mau.csv --brand "Example"
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

ALIASES = {
    "query": ("query", "top queries", "cụm từ tìm kiếm", "truy vấn"),
    "page": ("page", "top pages", "trang", "url"),
    "clicks": ("clicks", "lượt nhấp", "nhấp chuột"),
    "impressions": ("impressions", "lượt hiển thị", "hiển thị"),
    "ctr": ("ctr", "tỷ lệ nhấp", "ctr trung bình"),
    "position": ("position", "average position", "vị trí", "vị trí trung bình"),
}


class DataError(ValueError):
    pass


def _num(value, field):
    text = str(value).strip().replace("%", "").replace(",", ".")
    try:
        return float(text) if text else 0.0
    except ValueError:
        raise DataError(f"Invalid number in {field}: {value!r}")


def normalize(rows):
    if not rows:
        raise DataError("No data rows found.")
    header = {str(k).strip().lower(): k for k in rows[0]}
    mapping = {}
    for field, names in ALIASES.items():
        for name in names:
            if name in header:
                mapping[field] = header[name]
                break
    for required in ("clicks", "impressions", "position"):
        if required not in mapping:
            raise DataError(f"Missing GSC column: {required}")
    if "query" not in mapping and "page" not in mapping:
        raise DataError("Export needs a query or page column.")
    out = []
    for row in rows:
        clicks = _num(row[mapping["clicks"]], "clicks")
        impressions = _num(row[mapping["impressions"]], "impressions")
        raw_ctr = row[mapping["ctr"]] if "ctr" in mapping else ""
        ctr = (_num(raw_ctr, "ctr") if "ctr" in mapping
               else (clicks / impressions * 100 if impressions else 0.0))
        if "%" not in str(raw_ctr) and ctr <= 1 and impressions and clicks:
            ctr *= 100
        out.append({
            "query": (row.get(mapping.get("query", ""), "") or "").strip(),
            "page": (row.get(mapping.get("page", ""), "") or "").strip(),
            "clicks": clicks, "impressions": impressions,
            "ctr": ctr, "position": _num(row[mapping["position"]], "position"),
        })
    return out


def analyze(rows, brand=""):
    data = normalize(rows)
    total_clicks = sum(r["clicks"] for r in data)
    total_impressions = sum(r["impressions"] for r in data)
    result = {
        "rows": len(data), "clicks": total_clicks,
        "impressions": total_impressions,
        "ctr": total_clicks / total_impressions * 100 if total_impressions else 0.0,
        "top": sorted(data, key=lambda r: -r["clicks"])[:10],
        "striking_distance": sorted(
            [r for r in data if 4 <= r["position"] <= 20 and r["impressions"] >= 50],
            key=lambda r: -r["impressions"])[:10],
        "low_ctr": sorted(
            [r for r in data if r["position"] <= 10 and r["impressions"] >= 100
             and r["ctr"] < 2.0],
            key=lambda r: -r["impressions"])[:10],
    }
    if brand:
        needle = brand.lower()
        branded = [r for r in data if needle in r["query"].lower()]
        result["branded_clicks"] = sum(r["clicks"] for r in branded)
        result["non_branded_clicks"] = total_clicks - result["branded_clicks"]
    by_query = defaultdict(set)
    for r in data:
        if r["query"] and r["page"]:
            by_query[r["query"]].add(r["page"])
    result["cannibalization"] = {q: sorted(pages) for q, pages in by_query.items()
                                 if len(pages) > 1}
    return result


def main(argv):
    brand = argv[argv.index("--brand") + 1] if "--brand" in argv else ""
    args = [a for a in argv[1:] if not a.startswith("--") and a != brand]
    if len(args) != 1:
        print(__doc__.strip())
        return 2
    with Path(args[0]).open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    try:
        result = analyze(rows, brand)
    except DataError as exc:
        print(f"DATA ERROR: {exc}")
        return 1
    print(f"Rows {result['rows']} | Clicks {result['clicks']:.0f} | "
          f"Impressions {result['impressions']:.0f} | CTR {result['ctr']:.2f}%")
    if brand:
        print(f"Branded clicks {result['branded_clicks']:.0f} | "
              f"Non-branded clicks {result['non_branded_clicks']:.0f}")
    print("\nStriking distance (position 4-20, impressions>=50):")
    for r in result["striking_distance"]:
        print(f"  pos {r['position']:.1f} imp {r['impressions']:.0f} "
              f"ctr {r['ctr']:.2f}%  {r['query'] or r['page']}")
    print("\nLow CTR despite top-10 position:")
    for r in result["low_ctr"]:
        print(f"  pos {r['position']:.1f} imp {r['impressions']:.0f} "
              f"ctr {r['ctr']:.2f}%  {r['query'] or r['page']}")
    if result["cannibalization"]:
        print("\nCannibalization (one query, multiple pages):")
        for query, pages in result["cannibalization"].items():
            print(f"  {query}: {', '.join(pages)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
