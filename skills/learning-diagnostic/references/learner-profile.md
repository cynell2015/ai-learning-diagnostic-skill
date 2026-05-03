# Learner profile rules

Profiles are **hypotheses**, not permanent labels. Each field should trace to evidence.

## Core fields

- **learning_context** — Grade, curriculum, subject, locale, goal, time horizon.
- **active_recall** — Free-recall items with clarity ratings and evidence snippets.
- **mentioned_concepts** — Concepts the learner explicitly brought up.
- **unverified_concepts** — Not mentioned or unclear; **not** “unknown ability.”
- **evidence_log** — Chronological pointers (utterance summaries, task outcomes).
- **diagnosis_hypotheses** — Testable statements with confidence + verification plan.
- **mastery_dimensions** — Optional rubric dimensions with levels + justification.
- **hint_dependency** — Whether progress required hints; which levels.
- **error_patterns** — Misconceptions with exemplar evidence (de-identified).
- **pressure_observation** — Task-level stress cues + disclaimer (not clinical).
- **next_steps** — Small, measurable actions.

```text
Every profile update must include evidence.
Never update profile from a single vague statement without marking uncertainty.
```

## Confidence levels (suggested)

- **low** — Single weak signal.
- **medium** — Consistent signals or one solid task.
- **high** — Repeated independent tasks; still revisable if new evidence appears.

## Revocation

When wrong, **delete or downgrade** hypotheses and document the corrective evidence—see `apology-and-correction.md`.
