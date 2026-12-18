#!/usr/bin/env python3
"""Validate prompt-set JSON and entity-record JSON against repo schemas.

Implements the required-field and enum checks declared in schemas/
without external dependencies, so schemas are enforced, not just documented.
Usage:
  python3 scripts/validate_data.py prompt-set examples/prompt-set-mau.json
  python3 scripts/validate_data.py entity-record path/to/entity.json
"""
import json
import sys
from pathlib import Path

PROMPT_GROUPS = {"identity", "industry", "comparison", "recommendation",
                 "reputation", "price", "howto"}
ENTITY_TYPES = {"Organization", "Person", "LocalBusiness", "Product", "Service"}


def validate_prompt_set(data):
    problems = []
    for field in ("prompt_set_id", "version", "language", "prompts"):
        if field not in data:
            problems.append(f"Missing required field: {field}")
    prompts = data.get("prompts") or []
    if not prompts:
        problems.append("prompts must contain at least one prompt.")
    seen = set()
    for prompt in prompts:
        for field in ("prompt_id", "group", "text"):
            if field not in prompt:
                problems.append(f"Prompt missing field: {field}")
        pid = prompt.get("prompt_id")
        if pid in seen:
            problems.append(f"Duplicate prompt_id: {pid}")
        seen.add(pid)
        if prompt.get("group") not in PROMPT_GROUPS:
            problems.append(f"Prompt {pid} has invalid group: {prompt.get('group')!r}")
    return problems


def validate_entity_record(data):
    problems = []
    for field in ("entity_id", "name", "entity_type", "entity_home_url"):
        if field not in data:
            problems.append(f"Missing required field: {field}")
    if data.get("entity_type") not in ENTITY_TYPES:
        problems.append(f"Invalid entity_type: {data.get('entity_type')!r}")
    home = data.get("entity_home_url", "")
    if home and not home.startswith(("http://", "https://")):
        problems.append("entity_home_url must be an absolute URL.")
    return problems


VALIDATORS = {"prompt-set": validate_prompt_set, "entity-record": validate_entity_record}


def main(argv):
    if len(argv) != 3 or argv[1] not in VALIDATORS:
        print(__doc__.strip())
        return 2
    try:
        data = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"PROBLEM: invalid JSON: {exc}")
        return 1
    problems = VALIDATORS[argv[1]](data)
    for problem in problems:
        print(f"PROBLEM: {problem}")
    if not problems:
        print(f"{argv[1]}: OK")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
