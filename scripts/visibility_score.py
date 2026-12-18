#!/usr/bin/env python3
"""Compute AI visibility rates from a local CSV of measured runs.

Required columns: run_id, prompt_set_id, prompt_id, platform, timestamp,
recognized, mentioned, cited, recommended (boolean true/false).
Optional columns: competitors_mentioned and cited_urls (semicolon-separated)
enable share-of-voice and citation-domain reporting.
Invalid data fails loudly instead of being silently counted as false.
Rates are always reported separately with n and a Wilson interval.
Usage: python3 scripts/visibility_score.py examples/visibility-runs-mau.csv
"""
import csv
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

METRICS = ["recognized", "mentioned", "cited", "recommended"]
REQUIRED = ["run_id", "prompt_set_id", "prompt_id", "platform", "timestamp"] + METRICS


class DataError(ValueError):
    pass


def wilson(successes, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - margin), min(1.0, centre + margin))


def parse_bool(value, field, run_id):
    text = str(value).strip().lower()
    if text in ("true", "1", "yes"):
        return True
    if text in ("false", "0", "no"):
        return False
    raise DataError(f"Run {run_id}: field {field} has invalid boolean value {value!r}.")


def validate_rows(rows):
    if not rows:
        raise DataError("No data rows found.")
    missing = [c for c in REQUIRED if c not in rows[0]]
    if missing:
        raise DataError(f"Missing required columns: {', '.join(missing)}")
    seen_runs = set()
    prompt_sets = set()
    for row in rows:
        run_id = (row.get("run_id") or "").strip()
        if not run_id:
            raise DataError("A row is missing run_id.")
        if run_id in seen_runs:
            raise DataError(f"Duplicate run_id: {run_id}")
        seen_runs.add(run_id)
        prompt_sets.add((row.get("prompt_set_id") or "").strip())
        for metric in METRICS:
            parse_bool(row.get(metric, ""), metric, run_id)
    if len(prompt_sets) > 1:
        raise DataError(
            f"Mixed prompt_set_id values {sorted(prompt_sets)}; "
            "score one prompt set version at a time."
        )
    return rows


def score(rows):
    validate_rows(rows)
    by_platform = defaultdict(list)
    for row in rows:
        by_platform[row["platform"]].append(row)
    result = {}
    for platform, platform_rows in sorted(by_platform.items()):
        n = len(platform_rows)
        entry = {"n": n}
        for metric in METRICS:
            hits = sum(1 for row in platform_rows
                       if parse_bool(row[metric], metric, row["run_id"]))
            low, high = wilson(hits, n)
            entry[metric] = {"hits": hits, "rate": hits / n,
                             "ci_low": low, "ci_high": high}
        competitor_hits = Counter()
        citation_domains = Counter()
        for row in platform_rows:
            for name in filter(None, (row.get("competitors_mentioned") or "").split(";")):
                competitor_hits[name.strip()] += 1
            for url in filter(None, (row.get("cited_urls") or "").split(";")):
                host = urlparse(url.strip()).netloc
                if host:
                    citation_domains[host] += 1
        brand_mentions = entry["mentioned"]["hits"]
        total_mentions = brand_mentions + sum(competitor_hits.values())
        entry["share_of_voice"] = (
            brand_mentions / total_mentions if total_mentions else None
        )
        entry["competitor_mentions"] = dict(competitor_hits.most_common())
        entry["citation_domains"] = dict(citation_domains.most_common())
        result[platform] = entry
    return result


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    with Path(argv[1]).open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    try:
        results = score(rows)
    except DataError as exc:
        print(f"DATA ERROR: {exc}")
        return 1
    for platform, data in results.items():
        print(f"{platform} (n={data['n']})")
        for metric in METRICS:
            m = data[metric]
            print(f"  {metric:12} {m['hits']}/{data['n']} = {m['rate']:.1%} "
                  f"(95% CI {m['ci_low']:.1%}-{m['ci_high']:.1%})")
        if data["share_of_voice"] is not None:
            print(f"  share_of_voice {data['share_of_voice']:.1%} "
                  f"(competitors: {data['competitor_mentions']})")
        if data["citation_domains"]:
            print(f"  citation_domains {data['citation_domains']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
