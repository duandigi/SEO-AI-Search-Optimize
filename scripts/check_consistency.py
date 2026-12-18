#!/usr/bin/env python3
"""Check repository consistency.

Required files, module skills, frontmatter name/description, internal path
references, CSV shape, JSON validity, version sync across VERSION/README/
CHANGELOG/master skill, and rubric weights in code vs docs.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
    "VERSION", "skills/seo-ai-search-optimize/SKILL.md",
    "docs/architecture.md", "docs/methodology.md", "docs/evidence-registry.md",
    "docs/platform-registry.md", "docs/scoring-rubric.md", "docs/learning-log.md",
    "docs/roadmap.md", "data/ai-crawlers.csv", "data/ai-platforms.csv",
    "data/prompt-taxonomy.csv", "scripts/audit_robots.py",
    "scripts/validate_jsonld.py", "scripts/visibility_score.py",
    "scripts/citability_check.py", "scripts/validate_llms_txt.py",
    "scripts/validate_data.py",
    "examples/synthetic-site/robots.txt", "examples/synthetic-site/page.html",
    "examples/visibility-runs-mau.csv", "examples/prompt-set-mau.json",
    "examples/llms.txt", "examples/passage-mau.md", "tests/test_scripts.py",
]
MODULES = [
    "01-platform-crawler-policy", "02-technical-eligibility",
    "03-entity-brand-facts", "04-prompt-fanout-research",
    "05-citability-answer-passages", "06-evidence-information-gain",
    "07-structured-data-machine-readability", "08-corroboration-mentions",
    "09-visibility-measurement", "10-analytics-gsc-ga4",
    "11-experiment-longitudinal", "12-independent-qa-red-team",
]
MICRO = [
    "micro-user-insight", "micro-information-gain", "micro-semantic-entities",
    "micro-keyword-mapping", "micro-seo-title", "micro-meta-description",
    "micro-sapo", "micro-inverted-pyramid", "micro-heading-structure",
    "micro-heading-description", "micro-paragraph", "micro-list",
    "micro-table", "micro-image", "micro-faq", "micro-internal-link",
    "micro-external-reference", "micro-conclusion-cta",
]
RUBRIC = {"technical": 25, "crawler": 15, "entity": 15, "citability": 20,
          "evidence": 15, "structured_data": 7, "llms_txt": 3}


def check(root=ROOT):
    problems = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            problems.append(f"Missing required file: {rel}")
    skill_files = sorted((root / "skills").rglob("SKILL.md"))
    if len(skill_files) < 100:
        problems.append(f"Only {len(skill_files)} SKILL.md files; expected at least 100.")
    for expected in MODULES:
        if not (root / "skills/modules" / expected / "SKILL.md").is_file():
            problems.append(f"Missing module skill: {expected}")
    for expected in MICRO:
        if not (root / "skills/micro" / expected / "SKILL.md").is_file():
            problems.append(f"Missing micro skill: {expected}")
    for skill in skill_files:
        if not skill.is_file():
            problems.append(f"Missing module skill: {skill.parent.name}")
            continue
        text = skill.read_text(encoding="utf-8")
        match = re.match(r"---\n(.*?)\n---", text, re.DOTALL)
        if not match:
            problems.append(f"{skill.parent.name}: missing YAML frontmatter")
            continue
        name = re.search(r"^name:\s*(.+)$", match.group(1), re.MULTILINE)
        desc = re.search(r"^description:\s*(.+)$", match.group(1), re.MULTILINE)
        if not name or name.group(1).strip() != skill.parent.name:
            problems.append(f"{skill.parent.name}: frontmatter name does not match folder")
        if not desc or not (20 <= len(desc.group(1)) <= 1024):
            problems.append(f"{skill.parent.name}: description missing or out of length bounds")
    if sum(RUBRIC.values()) != 100:
        problems.append(f"Rubric weights sum to {sum(RUBRIC.values())}, not 100.")
    if RUBRIC["llms_txt"] > 3:
        problems.append("llms.txt weight exceeds the 3/100 cap.")
    rubric_doc = root / "docs/scoring-rubric.md"
    if rubric_doc.is_file() and "llms.txt phụ trợ 3" not in rubric_doc.read_text(encoding="utf-8"):
        problems.append("docs/scoring-rubric.md does not match rubric weights in code.")
    for schema in (root / "schemas").glob("*.json"):
        try:
            json.loads(schema.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"Invalid JSON in {schema.name}: {exc}")
    for csv_path in list((root / "data").glob("*.csv")) + [root / "examples/visibility-runs-mau.csv"]:
        if not csv_path.is_file():
            continue
        with csv_path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        if any(None in row or None in row.values() for row in rows):
            problems.append(f"Ragged CSV rows in {csv_path.name}")
    version_file = root / "VERSION"
    if version_file.is_file():
        version = version_file.read_text(encoding="utf-8").strip()
        for rel in ("README.md", "CHANGELOG.md", "skills/seo-ai-search-optimize/SKILL.md"):
            target = root / rel
            if target.is_file() and version not in target.read_text(encoding="utf-8"):
                problems.append(f"Version {version} not found in {rel}")
    md_text = ""
    for md in root.rglob("*.md"):
        if ".git" not in md.parts:
            md_text += md.read_text(encoding="utf-8")
    for ref in sorted(set(re.findall(
            r"`((?:docs|skills|scripts|data|schemas|templates|examples|tests)/[^`\s]+)`", md_text))):
        if not (root / ref.rstrip(".,")).exists():
            problems.append(f"Referenced path does not exist: {ref}")
    return problems


def main():
    problems = check()
    for problem in problems:
        print(f"PROBLEM: {problem}")
    if problems:
        return 1
    print("Repository consistency: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
