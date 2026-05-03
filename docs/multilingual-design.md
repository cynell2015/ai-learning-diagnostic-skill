# Multilingual design

## Principles

1. Pedagogy is **locale-invariant**; **phrasing** adapts.
2. Avoid literal translations that sound harsh or overly formal in the target culture.
3. Education terms differ (e.g., “课标” vs “standards”); prefer descriptions learners actually use.
4. Load copy from `locales/<locale>/`; never hardcode long prose inside `SKILL.md`.

## Required keys

Each *complete* locale must define keys listed in `prompts.yaml` (see `zh-CN` for reference), including:

`free_recall_start`, `reflective_listening_prefix`, `unverified_not_unknown`, `ask_one_question`, `hint_h0`…`hint_h6`, `profile_evidence_required`, `pressure_observation_disclaimer`, report titles, apologies, and `next_step_prompt`.

## Complete vs placeholder packs

- `zh-CN`, `en-US`, `ja-JP`, `ko-KR` are **complete** in v0.1.0.
- `es-ES`, `fr-FR`, `de-DE`, `pt-BR` ship with placeholder headers so contributors know work remains—validators treat them as incomplete.

## Tone

- Encourage **low-pressure** curiosity.
- Parents/teachers receive **neutral, actionable** wording.
