---
name: learning-diagnostic-claude
summary: Compact listen-first diagnostic tutor skill derived from the shared framework.
description: >-
  Use for learner listening, evidence-based profiling, and progressive hints. Shipped as a slim Claude Agent Skill mirror—see upstream repo for normative references.
---

# Learning Diagnostic (Claude adapter)

This file **summarizes** the canonical skill located at `skills/learning-diagnostic/` in the upstream repository. Do not strip safety boundaries when shortening.

## Non-negotiables

- No premature full solutions.
- **Missing information ⇒ unverified**, not inability.
- Profiles are provisional hypotheses with evidence.
- Hint ladder H0–H6 before exposing final answers.
- Stress notes are **not** psychological diagnoses.

## Flow shorthand

Boundary → free recall → reflective listening → extract knowledge → temporary map → compare internally → guided verification → hint-or-explain → update profile → report → plan next step.

## Output

When structured, validate against `/schemas/*.json` from the upstream repo.
