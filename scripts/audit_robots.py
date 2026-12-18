#!/usr/bin/env python3
"""Audit a local robots.txt for AI crawler policy, split by purpose.

Implements RFC 9309 group parsing (consecutive User-agent lines share one
group), most-specific group selection, and longest-match Allow/Disallow
precedence with * and $ wildcards. Reads a local file only.
Usage:
  python3 scripts/audit_robots.py path/to/robots.txt [--path /some/page]
"""
import re
import sys
from pathlib import Path

BOTS = {
    "googlebot": ("Google", "search"),
    "google-extended": ("Google", "training_control"),
    "oai-searchbot": ("OpenAI", "search"),
    "gptbot": ("OpenAI", "training"),
    "chatgpt-user": ("OpenAI", "user_fetch"),
    "perplexitybot": ("Perplexity", "search"),
    "perplexity-user": ("Perplexity", "user_fetch"),
    "bingbot": ("Microsoft", "search"),
    "claude-searchbot": ("Anthropic", "search"),
    "claudebot": ("Anthropic", "training"),
    "claude-user": ("Anthropic", "user_fetch"),
}


def parse_robots(text):
    """Return ({agent_lower: [(rule, path), ...]}, [sitemap_urls])."""
    groups = {}
    sitemaps = []
    current_agents = []
    group_has_rules = False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, value = [part.strip() for part in line.split(":", 1)]
        key = key.lower()
        if key == "sitemap":
            sitemaps.append(value)
        elif key == "user-agent":
            if group_has_rules:
                current_agents = []
                group_has_rules = False
            agent = value.lower()
            if agent not in current_agents:
                current_agents.append(agent)
            groups.setdefault(agent, [])
        elif key in ("allow", "disallow") and current_agents:
            group_has_rules = True
            for agent in current_agents:
                groups.setdefault(agent, []).append((key, value))
    return groups, sitemaps


def _pattern_matches(pattern, path):
    if pattern == "":
        return False
    regex = "^" + re.escape(pattern).replace(r"\*", ".*")
    if pattern.endswith("$"):
        regex = regex[:-2] + "$"
    return re.match(regex, path) is not None


def is_allowed(rules, path="/"):
    """Longest matching rule wins; Allow wins ties (RFC 9309)."""
    best_len = -1
    allowed = True
    for rule, pattern in rules:
        if not pattern or not _pattern_matches(pattern, path):
            continue
        length = len(pattern)
        if length > best_len or (length == best_len and rule == "allow"):
            best_len = length
            allowed = rule == "allow"
    return allowed


def bot_status(groups, bot, path="/"):
    if bot in groups:
        rules, specified = groups[bot], True
    elif "*" in groups:
        rules, specified = groups["*"], False
    else:
        return "not_specified"
    if not is_allowed(rules, path):
        return "blocked"
    restricted = [p for rule, p in rules if rule == "disallow" and p and p != "/"]
    if restricted and path == "/":
        return "allowed_with_restrictions:" + ",".join(restricted)
    return "allowed" if specified else "allowed_by_wildcard"


def audit(text, path="/"):
    groups, _ = parse_robots(text)
    return [
        {"bot": bot, "platform": platform, "purpose": purpose,
         "status": bot_status(groups, bot, path)}
        for bot, (platform, purpose) in BOTS.items()
    ]


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    path = "/"
    if "--path" in argv:
        path = argv[argv.index("--path") + 1]
    if len(args) != 1:
        print(__doc__.strip())
        return 2
    text = Path(args[0]).read_text(encoding="utf-8", errors="replace")
    _, sitemaps = parse_robots(text)
    warnings = []
    for row in audit(text, path):
        print(f"{row['platform']:12} {row['bot']:18} {row['purpose']:17} {row['status']}")
        if row["purpose"] == "search" and row["status"] == "blocked":
            warnings.append(f"WARNING: search bot {row['bot']} is blocked for {path}; AI search visibility is at risk.")
        if row["purpose"] == "user_fetch" and row["status"] == "blocked":
            warnings.append(f"NOTE: {row['bot']} is user-triggered; robots.txt may not be honored by every platform.")
    for sitemap in sitemaps:
        print(f"Sitemap: {sitemap}")
    if not sitemaps:
        print("NOTE: no Sitemap directive found.")
    for warning in warnings:
        print(warning)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
