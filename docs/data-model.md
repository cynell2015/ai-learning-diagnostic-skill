# Data model

## Primary artifacts

| Artifact | Schema | Purpose |
|----------|--------|---------|
| Learner profile | `learner-profile.schema.json` | Hypotheses + evidence references |
| Diagnosis event | `diagnosis-event.schema.json` | Session timeline milestones |
| Hint event | `hint-event.schema.json` | H0–H6 trace |
| Question item | `question-item.schema.json` | Bank / card metadata |
| Diagnosis report | `diagnosis-report.schema.json` | Audience-specific summaries |

## Cross-cutting fields

- **`profile_id`** — Stable synthetic ID per learner session bundle (not government identifiers).
- **`evidence_log_refs`** — Pointers to utterance hashes, attempt IDs, or file paths stored per deployment policy.
- **`unverified_concepts`** — Items lacking evidence; never mirrored as “cannot perform.”

## Event typing

`diagnosis-event` supports: `free_recall`, `reflective_listening`, `guided_question`, `student_attempt`, `hint_event`, `profile_update`, `report_generated`, `correction_or_apology`.

## Mapping to templates

Markdown templates under `skills/learning-diagnostic/assets/templates/` are human-friendly projections of the same fields.
