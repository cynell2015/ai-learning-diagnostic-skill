# AI Learning Diagnostic Skill

A multilingual, platform-agnostic agent skill framework that helps AI tutors **listen before teaching**, diagnose learner knowledge structures, build **evidence-based** learner profiles, and guide learning through **progressive hints** instead of giving answers too early.

中文：这是一个“倾听式学习诊断 Skill”，用于让 AI 从直接讲题转变为先倾听、诊断、建模、验证、反馈。

## Why this exists

Many tutoring bots jump straight to explanations or final answers. That short-circuits diagnosis, hides misconceptions, and trains hint-dependency. This framework gives agents a **shared protocol**: boundaries, listening, hint ladders, profile hygiene, and safe reporting—across tools and languages.

## Core principles

- **Listen first, then supplement.** Students speak; the tutor reflects before dumping curriculum.
- **Diagnose before explaining.** Build a temporary map; verify gaps; avoid premature conclusions.
- **Hints before answers.** Use the hint ladder (H0–H6) when learners are stuck.
- **Evidence before profile updates.** *Missing is unverified, not unknown. Incorrect is evidence, not identity.*
- **Reports for audiences.** Separate student, parent, and teacher views; no psychological diagnosis from stress signals.

## Quick start

1. Clone this repository.
2. Read `skills/learning-diagnostic/SKILL.md` (the core agent skill).
3. Point your agent runtime at that folder or copy the skill into your agent’s skills directory.
4. Choose a locale under `locales/` and instruct the host to load prompts/messages for the learner’s language.
5. Validate locally:

   ```bash
   python3 scripts/validate_repo.py
   python3 scripts/validate_schemas.py
   python3 skills/learning-diagnostic/scripts/validate_skill.py
   ```

## Repository layout

- `skills/learning-diagnostic/` — Core skill, references, templates, diagrams, skill-level validation.
- `docs/` — Architecture, flows, data model, multilingual & adapter design, safety, publishing.
- `locales/` — Per-locale YAML (prompts, messages, glossary, report labels).
- `schemas/` — JSON Schemas for profiles, events, hints, items, reports.
- `examples/` — Sample dialogues demonstrating boundaries and hinting.
- `evals/` — Lightweight evaluation cases and rubric.
- `adapters/` — Platform-specific wiring notes (Codex, ChatGPT, Claude, Dify, Coze, LangChain stub, local).
- `scripts/` — Repository and schema validators.

## Using the skill

- **Codex / Cursor-style skills:** Install the `skills/learning-diagnostic` folder per your product’s skill mechanism; ensure `AGENTS.md` is present at repo root for repository-level guidance.
- **Custom GPT / other hosts:** Start from `adapters/chatgpt-custom-gpt/instructions.md` and trim to token limits.
- **Structured output:** Validate assistant outputs against `schemas/*.json` when serializing profiles or reports.

## Multilingual design

Core pedagogy stays constant; **tone and examples** adapt per locale. Full packs ship for `zh-CN`, `en-US`, `ja-JP`, and `ko-KR`. Additional directories (`es-ES`, `fr-FR`, `de-DE`, `pt-BR`) are placeholders marked for future completion—see `docs/multilingual-design.md`.

## Platform adapters

Platform-specific prompts, OpenAPI stubs, or workflow sketches live in `adapters/*/`. Keep vendor logic there; keep diagnosis protocol in `skills/learning-diagnostic/references/`.

## Example dialogues

See `examples/zh-CN/` and `examples/en-US/` for:

- Free recall without dumping a full syllabus.
- Fraction word problems with H0–H3 hints instead of full solutions.
- Multilingual consistency demo: `examples/multilingual-demo.md`.

## Privacy & safety

This project provides **pedagogical protocols**, not professional counseling or licensed teaching replacement. Do not store real minors’ PII in examples. Pressure fields are **observational** during learning tasks—not clinical assessments. Read `SECURITY.md` and `skills/learning-diagnostic/references/privacy-safety.md`.

## Contributing

See `CONTRIBUTING.md` for PRs, new locales, adapters, and evaluation cases.

## License

MIT—see `LICENSE`.
