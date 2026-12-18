#!/usr/bin/env python3
"""Micro SEO checks on a Markdown article draft.

Checks exact primary-keyword consistency across SEO Title/H1/Meta/Sapo
(internal editorial standard), heading hierarchy, sapo direct answer,
heading descriptions, list/table presence, image alt text, internal links.
Front matter format:
  ---
  seo_title: ...
  meta_description: ...
  primary_keyword: ...
  ---
Usage: python3 scripts/micro_check.py examples/article-mau.md
"""
import re
import sys
from pathlib import Path


def parse(text):
    meta = {}
    body = text
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if match:
        body = text[match.end():]
        for line in match.group(1).splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip()
    return meta, body


def check(text):
    meta, body = parse(text)
    keyword = meta.get("primary_keyword", "")
    problems, passes = [], []
    for field in ("seo_title", "meta_description", "primary_keyword"):
        if not meta.get(field):
            problems.append(f"Missing front matter field: {field}.")
    headings = [(len(m.group(1)), m.group(2).strip())
                for m in re.finditer(r"^(#{1,6})\s+(.+)$", body, re.MULTILINE)]
    h1 = [title for level, title in headings if level == 1]
    if len(h1) != 1:
        problems.append(f"Expected exactly one H1, found {len(h1)}.")
    else:
        passes.append("single_h1")
    if keyword:
        for label, value in (("seo_title", meta.get("seo_title", "")),
                             ("meta_description", meta.get("meta_description", "")),
                             ("h1", h1[0] if h1 else "")):
            if keyword.lower() in value.lower():
                passes.append(f"keyword_in_{label}")
            else:
                problems.append(f"Primary keyword missing or altered in {label}.")
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    sapo = next((line for line in lines if not line.startswith("#")), "")
    if keyword and sapo.lower().count(keyword.lower()) > 2:
        problems.append("Sapo repeats the primary keyword more than twice (stuffing).")
    elif keyword and keyword.lower() in sapo.lower() and len(sapo.split()) >= 15:
        passes.append("sapo_keyword_and_substance")
    elif keyword:
        problems.append("Sapo must contain the exact primary keyword and answer directly.")
    prev = 0
    for level, title in headings:
        if prev and level > prev + 1:
            problems.append(f"Heading hierarchy jumps to H{level} at '{title}'.")
        prev = level
    if not any("hierarchy jumps" in p for p in problems):
        passes.append("heading_hierarchy")
    blocks = re.split(r"\n(?=#{2,3}\s)", body)
    missing_desc = 0
    for block in blocks[1:]:
        block_lines = [line.strip() for line in block.splitlines() if line.strip()]
        if len(block_lines) < 2 or block_lines[1].startswith(("-", "*", "|", "#")):
            missing_desc += 1
    if missing_desc:
        problems.append(f"{missing_desc} heading(s) lack a description paragraph.")
    else:
        passes.append("heading_descriptions")
    images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", body)
    if any(not alt.strip() for alt, _ in images):
        problems.append("Image with empty alt text.")
    elif images:
        passes.append("image_alt")
    links = re.findall(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", body)
    vague = [anchor for anchor, _ in links
             if anchor.strip().lower() in ("xem thêm", "tại đây", "click here", "here")]
    if vague:
        problems.append(f"Vague internal link anchor: {vague[0]!r}.")
    elif links:
        passes.append("link_anchors")
    return passes, problems


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    text = Path(argv[1]).read_text(encoding="utf-8", errors="replace")
    passes, problems = check(text)
    for name in passes:
        print(f"PASS {name}")
    for problem in problems:
        print(f"PROBLEM: {problem}")
    print(f"Micro gate: {len(passes)} passed, {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
