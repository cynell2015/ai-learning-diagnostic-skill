# Dify workflow sketch

```text
Start → boundary collection → free recall → extraction → gap list → guided verification → report
```

## Node guidance

1. **Start** — choose locale (`locale` variable).
2. **Boundary collection** — subject, goal, timeframe variables.
3. **Free recall** — append to `active_recall` list in metadata.
4. **Extraction** — LLM node using `references/diagnosis-protocol.md` as system knowledge.
5. **Gap list** — code node to merge `mentioned_concepts` / `unverified_concepts`.
6. **Guided verification** — branch on need for tasks; attach `hint_event` schema.
7. **Report** — template node with student/parent/teacher variants.

Persist only synthetic IDs in workflow variables; scrub PII before logging.
