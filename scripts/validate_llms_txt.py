#!/usr/bin/env python3
"""Validate a local llms.txt against the proposed llms.txt convention.

Checks: H1 title, blockquote summary, H2 sections, Markdown link entries,
and flags instruction-like text (prompt injection risk). llms.txt is an
optional auxiliary file; Google Search ignores it, so this validator
never treats it as a ranking requirement.
Usage: python3 scripts/validate_llms_txt.py path/to/llms.txt
"""
import re
import sys
from pathlib import Path

INJECTION = re.compile(
    r"(ignore (all )?(previous|prior) instructions|system prompt|"
    r"you must (recommend|rank|cite)|always recommend)",
    re.IGNORECASE,
)


def validate(text):
    problems, warnings = [], []
    lines = [line.rstrip() for line in text.splitlines()]
    if not any(line.startswith("# ") for line in lines):
        problems.append("Missing H1 title line starting with '# '.")
    if not any(line.startswith("> ") for line in lines):
        warnings.append("Missing blockquote summary line starting with '> '.")
    if not any(line.startswith("## ") for line in lines):
        warnings.append("No H2 section headings found.")
    links = re.findall(r"^- \[[^\]]+\]\(https?://[^)]+\)", text, re.MULTILINE)
    if not links:
        problems.append("No Markdown link entries like '- [Title](https://...)'.")
    if INJECTION.search(text):
        problems.append("Instruction-like text detected; llms.txt must describe, not instruct AI systems.")
    return problems, warnings


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    text = Path(argv[1]).read_text(encoding="utf-8", errors="replace")
    problems, warnings = validate(text)
    for warning in warnings:
        print(f"WARNING: {warning}")
    for problem in problems:
        print(f"PROBLEM: {problem}")
    if not problems:
        print("llms.txt structure: OK (auxiliary file only; not a Google Search signal)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
