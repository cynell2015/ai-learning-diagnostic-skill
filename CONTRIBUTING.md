# Contributing

Thank you for helping improve the AI Learning Diagnostic Skill. This project uses evidence-based, listen-first pedagogy—please keep changes aligned with that mission.

## Pull requests

1. Fork the repository and create a feature branch.
2. Run validation before opening a PR:

   ```bash
   python3 scripts/validate_repo.py
   python3 scripts/validate_schemas.py
   python3 skills/learning-diagnostic/scripts/validate_skill.py
   ```

3. Describe what changed and why. Link related issues if any.
4. Do not commit real student names, contact details, schools, or exam records.

## Adding a language pack

1. Add a directory under `locales/<locale>/` with `prompts.yaml`, `messages.yaml`, `glossary.yaml`, and `report-labels.yaml`.
2. Include every key listed in `docs/multilingual-design.md` (or match an existing complete locale such as `en-US`).
3. Prefer natural, culturally appropriate phrasing over literal machine translation.
4. Remove the `LOCALE_PLACEHOLDER` header from `prompts.yaml` when the pack is complete.
5. Update `scripts/validate_repo.py` if you add new “complete” locale expectations (discuss in PR).

## Adding a subject or curriculum pack

1. Keep subject-specific examples under `examples/` or a future `curriculum/` tree; do not embed proprietary textbook content.
2. All educational examples must be original or clearly licensed for redistribution.
3. Tag difficulty and locale in filenames or front matter for clarity.

## Adding a platform adapter

1. Create a subdirectory under `adapters/<platform>/`.
2. Document install steps, environment variables, and how the adapter maps to core skill files.
3. Keep vendor-specific prompts in the adapter; keep pedagogy in `skills/learning-diagnostic/`.

## Adding evaluation cases

1. Add JSON files under `evals/cases/`.
2. Follow the structure in existing cases: `case_id`, `input`, `must_include`, `must_not_include`, `expected_behavior`.
3. Update `evals/README.md` and `evals/rubric.md` if you introduce new rubric dimensions.

## Content and privacy rules

- Educational content must be original or confirmed as authorized for use.
- Never submit real student personal information or identifiable assessment data.

## Code of conduct

All participants must follow `CODE_OF_CONDUCT.md`.
