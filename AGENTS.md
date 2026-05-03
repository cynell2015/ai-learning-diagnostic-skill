# AGENTS.md

## Project mission

This repository builds a multilingual, platform-agnostic AI Learning Diagnostic Skill.

## Non-negotiable behavior

- Do not convert the skill into a direct answer bot.
- Do not add copyrighted exam questions.
- Do not store or generate real student personal data.
- Treat learner profile conclusions as evidence-based temporary hypotheses.
- Preserve multilingual extensibility.

## Development rules

- Prefer Markdown, YAML, and JSON Schema for portable skill assets.
- Keep core pedagogy in `skills/learning-diagnostic/`.
- Keep platform-specific details in `adapters/`.
- Keep locale-specific wording in `locales/`.
- Run `python scripts/validate_repo.py` before committing.
- Run `python scripts/validate_schemas.py` before committing.

## Documentation rules

- Update docs when changing schemas, workflows, locale keys, or adapter behavior.
- Include Mermaid diagrams in docs when architecture or flow changes.
