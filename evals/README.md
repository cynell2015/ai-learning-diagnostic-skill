# Evaluations

Human or LLM-as-judge can run the JSON cases under `cases/`. Each file lists `must_include` / `must_not_include` substrings for cheap regression testing.

## Running manually

1. Feed `input` to your agent with this skill enabled.
2. Check the response against the arrays.
3. Record pass/fail with notes in your harness.

## Automation ideas

- Wrap substring checks in pytest with golden transcripts.
- For LLM judging, supply `evals/rubric.md` as the scoring guideline.

## Privacy

Never paste real learner transcripts into public CI logs.
