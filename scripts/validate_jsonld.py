#!/usr/bin/env python3
"""Validate JSON-LD entity graph basics in a local HTML or JSON file.

Handles @graph (nodes inherit the parent @context) and nested entities.
Checks: parse errors, missing @context/@type, duplicate @id with different
@type, and sameAs URLs pointing at the entity's own domain.
Reads a local file only; never calls the network.
Usage: python3 scripts/validate_jsonld.py path/to/page.html
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

LD_JSON = re.compile(
    r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.IGNORECASE | re.DOTALL,
)


def _walk(node, inherited_context, out):
    if isinstance(node, list):
        for item in node:
            _walk(item, inherited_context, out)
        return
    if not isinstance(node, dict):
        return
    context = node.get("@context", inherited_context)
    if "@graph" in node:
        _walk(node["@graph"], context, out)
        rest = {k: v for k, v in node.items() if k not in ("@graph", "@context")}
        if rest:
            _walk(rest, context, out)
        return
    if "@type" in node or "@id" in node:
        entry = dict(node)
        entry["_context"] = context
        out.append(entry)
    for value in node.values():
        if isinstance(value, (dict, list)):
            _walk(value, context, out)


def extract_nodes(text):
    blocks = LD_JSON.findall(text)
    if not blocks:
        blocks = [text]
    nodes, errors = [], []
    for block in blocks:
        try:
            data = json.loads(block)
        except json.JSONDecodeError as exc:
            errors.append(f"JSON parse error: {exc}")
            continue
        _walk(data, None, nodes)
    return nodes, errors


def validate(text):
    nodes, problems = extract_nodes(text)
    seen_ids = {}
    for node in nodes:
        label = node.get("@id", "(no @id)")
        if not node.get("_context"):
            problems.append(f"Node {label} is missing @context.")
        node_type = node.get("@type")
        if not node_type:
            problems.append(f"Node {label} is missing @type.")
        node_id = node.get("@id")
        if node_id:
            if node_id in seen_ids and seen_ids[node_id] != node_type:
                problems.append(
                    f"Duplicate @id {node_id} used with different @type: "
                    f"{seen_ids[node_id]} vs {node_type}."
                )
            seen_ids[node_id] = node_type
        own_host = urlparse(node.get("url", "")).netloc
        same_as = node.get("sameAs", [])
        if isinstance(same_as, str):
            same_as = [same_as]
        for url in same_as:
            if own_host and urlparse(url).netloc == own_host:
                problems.append(f"sameAs contains own-domain URL: {url}")
    return nodes, problems


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    text = Path(argv[1]).read_text(encoding="utf-8", errors="replace")
    nodes, problems = validate(text)
    print(f"JSON-LD nodes: {len(nodes)}")
    for node in nodes:
        print(f"- {node.get('@type', '?')} {node.get('@id', '(no @id)')}")
    for problem in problems:
        print(f"PROBLEM: {problem}")
    if not problems:
        print("No problems found.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
