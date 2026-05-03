# Codex Skill Adapter

This repository **is** a Codex-compatible skill tree. The entrypoint is `skills/learning-diagnostic/SKILL.md`.

## Layout expectations

```
skills/learning-diagnostic/
├── SKILL.md
├── references/
├── assets/
└── scripts/
```

## Invocation patterns

- Reference the folder from your Codex CLI / IDE skill loader.
- Users may trigger via skill aliases such as `learning-diagnostic` depending on host syntax (`$learning-diagnostic`, `/skills`, etc.—follow your product docs).

## Pair with `AGENTS.md`

Repository-wide autopilot behavior should read `AGENTS.md` for non-negotiables (no answer bot, no PII, multilingual extensibility).

## Local validation

```bash
python3 skills/learning-diagnostic/scripts/validate_skill.py
```

Keep platform-specific prompt trims in this adapter doc, not inside the canonical `references/` files.
