#!/usr/bin/env python3
"""Compute AI Search Readiness score from an audit JSON input.

Rubric v1 weights: technical 25, crawler 15, entity 15, citability 20,
evidence 15, structured_data 7, llms_txt 3. Hard gates override the total:
if eligibility or search-bot access fails, the verdict is BLOCKED no matter
how high the numeric score is. Readiness is not a citation probability.
Usage: python3 scripts/readiness_score.py examples/audit-input-mau.json
"""
import json
import sys
from pathlib import Path

WEIGHTS = {"technical": 25, "crawler": 15, "entity": 15, "citability": 20,
           "evidence": 15, "structured_data": 7, "llms_txt": 3}
HARD_GATES = ("indexable", "snippet_eligible", "search_bots_allowed",
              "entity_record_verified", "no_fabricated_claims")


class DataError(ValueError):
    pass


def score(data):
    if data.get("rubric_version") != "v1":
        raise DataError("rubric_version must be 'v1' for this scorer.")
    groups = data.get("groups") or {}
    detail = {}
    for name, weight in WEIGHTS.items():
        value = groups.get(name)
        if value is None:
            raise DataError(f"Missing group score: {name}")
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise DataError(f"Group {name} score must be a number, got {value!r}.")
        if not 0 <= float(value) <= weight:
            raise DataError(f"Group {name} score {value} outside 0-{weight}.")
        detail[name] = float(value)
    gates = data.get("hard_gates") or {}
    failed = [g for g in HARD_GATES if gates.get(g) is not True]
    total = sum(detail.values())
    verdict = "BLOCKED" if failed else ("READY" if total >= 80 else
                                        "NEEDS_WORK" if total >= 50 else "NOT_READY")
    return {"total": total, "detail": detail, "failed_gates": failed,
            "verdict": verdict, "rubric_version": "v1"}


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    try:
        data = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        result = score(data)
    except (json.JSONDecodeError, DataError) as exc:
        print(f"DATA ERROR: {exc}")
        return 1
    print(f"Readiness {result['total']:.0f}/100 (rubric {result['rubric_version']}) "
          f"— verdict: {result['verdict']}")
    for name, value in result["detail"].items():
        print(f"  {name:16} {value:.0f}/{WEIGHTS[name]}")
    for gate in result["failed_gates"]:
        print(f"  HARD GATE FAILED: {gate}")
    print("Note: readiness is eligibility, not a citation probability.")
    return 1 if result["verdict"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
