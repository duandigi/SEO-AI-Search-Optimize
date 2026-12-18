#!/usr/bin/env python3
"""Heuristic citability check for a local Markdown/text passage file.

Scores extractability signals only: direct-answer opening, entity/context,
numbers/dates, source markers, structure. This is a readiness heuristic,
not a prediction that an AI engine will cite the passage.
Usage: python3 scripts/citability_check.py path/to/passage.md
"""
import re
import sys
from pathlib import Path


def check(text):
    words = re.findall(r"\S+", text)
    first_sentence = re.split(r"(?<=[.!?])\s", text.strip(), maxsplit=1)[0] if text.strip() else ""
    signals = {
        "has_content": len(words) >= 40,
        "direct_answer_opening": 5 <= len(first_sentence.split()) <= 60,
        "has_numbers_or_dates": bool(re.search(r"\d", text)),
        "has_source_marker": bool(re.search(r"(nguồn|source|theo|according to|https?://)", text, re.I)),
        "has_structure": bool(re.search(r"(^|\n)\s*(#{1,3}\s|[-*]\s|\d+\.\s|\|)", text)),
        "names_an_entity": bool(re.search(r"\b[A-ZÀ-Ỹ][\wÀ-ỹ]+(?:\s+[A-ZÀ-Ỹ][\wÀ-ỹ]+)+", text)),
        "states_limits": bool(re.search(r"(tuy nhiên|giới hạn|lưu ý|however|limitation|note that)", text, re.I)),
    }
    weights = {"has_content": 15, "direct_answer_opening": 25, "has_numbers_or_dates": 15,
               "has_source_marker": 15, "has_structure": 10, "names_an_entity": 10,
               "states_limits": 10}
    score = sum(weights[k] for k, ok in signals.items() if ok)
    suspicious = bool(re.search(r"(\d{3,}\s*%|100%\s+(hiệu quả|đảm bảo)|tốt nhất|hàng đầu|số 1)", text, re.I))
    signals["no_suspicious_claim"] = not suspicious
    if suspicious:
        score = min(score, 40)
    return score, signals


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    text = Path(argv[1]).read_text(encoding="utf-8", errors="replace")
    score, signals = check(text)
    print(f"Citability heuristic score: {score}/100 (readiness signal, not a citation prediction)")
    for name, ok in signals.items():
        print(f"  {'PASS' if ok else 'MISS'} {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
