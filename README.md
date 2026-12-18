# SEO AI Search Optimize

**SEO AI Search Optimize** is an evidence-based skill and multi-agent system for AI Search optimization (GEO/AEO): readiness audits, citability, entity SEO, crawler policy, structured data, Google Search Console analysis, and mention/citation/recommendation measurement across Google AI Overviews, ChatGPT Search, Perplexity, Gemini, and Copilot.

Current version: **v2.1.0**, public on GitHub at `duandigi/SEO-AI-Search-Optimize`. Author: Duẩn Digi (https://duandigi.com). License: all rights reserved; no open-source license has been granted yet — see `LICENSE`. A Vietnamese version of this README is available in `README.vi.md`; the internal skill documents are currently written in Vietnamese.

## What is inside

The system contains 124 skills (1 master skill, 12 modules, 53 sub-skills, 30 micro skills, and 28 execution/independent-QA agent skills), 10 local checking scripts, JSON Schemas, templates, synthetic examples with planted bugs, and 28 automated tests. Primary keywords: SEO AI Search Optimize, AI Search optimization, GEO, AEO, AI visibility, citability, entity SEO, Google AI Overviews, ChatGPT Search, Perplexity, Gemini, Copilot, Google Search Console.

## Core principles

Three separate score layers, never merged into a single "GEO Score":

1. **Readiness** — whether the website is technically eligible to be crawled, indexed, shown in snippets, and retrieved.
2. **Citability** — whether each page and passage has a clear entity, answers directly, and places evidence next to its claims.
3. **Observed Visibility** — whether, on a fixed prompt set, AI systems actually recognize, mention, cite, and recommend the brand.

A readiness score is not a probability of being cited. A mention is not a citation. A citation is not a recommendation. This system does not guarantee rankings or AI recommendation placement.

## Structure

- `skills/seo-ai-search-optimize/` — the master orchestration skill.
- `skills/modules/` — all 12 deep modules: crawler policy, technical eligibility, entity, prompt/fan-out, citability, evidence/information gain, structured data, corroboration/mentions, visibility measurement, GSC/GA4 analytics, experiment/longitudinal, and independent QA.
- `skills/sub/` — 53 module sub-skills, including multi-perspective analysis, experience-lesson synthesis, scenario analysis, recommendations, and Google Search Console opportunity mining.
- `skills/micro/` — 30 micro skills governing individual content components: user insight, information gain, semantic/entity, keywords, SEO title, meta description, lead paragraph, inverted pyramid, heading structure, heading descriptions, citable passages, lists, tables, images, FAQ, internal links, external references, conclusion/CTA, author/E-E-A-T, freshness, location, comparison criteria, review/rating, video, accessibility, URL, breadcrumb, quotations, statistics, and HowTo. The checking gate is in `docs/micro-quality-gate.md`.
- `skills/agents/` — 28 agents: 21 execution agents (Master Orchestrator, Research Lead, SERP & Competitor, Crawler Auditor, Technical Auditor, Entity Architect, Prompt Researcher, Fan-out Analyst, Citability Writer, Evidence Researcher, Schema Engineer, Corroboration & PR, Visibility Measurer, Analytics Analyst, Experiment Designer, Micro Editor, Visual Editor, QA Lead, Perspective Analyst, Experience Synthesizer, GSC Data Analyst) and 7 independent QA roles (Research/Evidence, Content/Semantic, Technical/Entity, Measurement, Visual/Presentation, Red Team, Final Controller). Organization and strict gates are in `docs/agent-orchestration-and-qa-gates.md`.
- `docs/` — architecture, methodology, evidence registry, platform registry, scoring rubric, and learning log.
- `data/` — crawler, AI-platform, and prompt-taxonomy registries with verification status.
- `schemas/` — JSON Schemas for entity records, prompt sets, visibility runs, and audit reports; `scripts/validate_data.py` validates prompt sets and entity records against them.
- `scripts/` — local checking tools that make no network calls: robots audit, JSON-LD validation, visibility scoring, citability heuristics, llms.txt validation, data validation, and repository consistency checks.
- `templates/`, `examples/`, `tests/` — report templates, a synthetic site with planted bugs, and automated tests.

## Try it

```bash
python3 scripts/audit_robots.py examples/synthetic-site/robots.txt
python3 scripts/validate_jsonld.py examples/synthetic-site/page.html
python3 scripts/visibility_score.py examples/visibility-runs-mau.csv
python3 scripts/citability_check.py examples/passage-mau.md
python3 scripts/validate_llms_txt.py examples/llms.txt
python3 scripts/validate_data.py prompt-set examples/prompt-set-mau.json
python3 scripts/gsc_analyze.py examples/gsc-export-mau.csv --brand "example brand"
python3 scripts/readiness_score.py examples/audit-input-mau.json
python3 scripts/micro_check.py examples/article-mau.md
python3 -m unittest discover -s tests -v
```

Note: `validate_jsonld.py` on the synthetic example exits with code 1 and prints 2 PROBLEM lines — that is the correct result, because the sample page intentionally contains entity-graph bugs.

## Evidence standard

Every recommendation must carry an evidence level (A: official platform documentation; B: peer-reviewed paper; C: large-sample empirical study; D: vendor data; E: anecdote), a verification source, a verification date, a failure check, and a leading indicator. See `docs/evidence-registry.md`.

Google states that optimizing for generative AI Search is still SEO at its core and requires no llms.txt or special schema; llms.txt therefore accounts for at most 3/100 readiness points in this rubric.
