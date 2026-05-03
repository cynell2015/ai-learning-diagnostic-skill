# Architecture

This document explains how the AI Learning Diagnostic Skill is layered so pedagogy stays portable while platforms and languages vary.

## System diagram

```mermaid
flowchart TB
    U[User: learner / parent / teacher] --> P[AI Platform]
    P --> A[Platform Adapter]
    A --> S[Learning Diagnostic Skill Core]

    S --> B1[Interaction Boundaries]
    S --> B2[Diagnosis Protocol]
    S --> B3[Hint Ladder]
    S --> B4[Learner Profile Rules]
    S --> B5[Report Generation]
    S --> B6[Safety and Privacy]

    S --> L[Locale Layer]
    L --> L1[zh-CN]
    L --> L2[en-US]
    L --> L3[ja-JP]
    L --> L4[ko-KR]
    L --> L5[Other Locales]

    S --> C[Curriculum / Knowledge Extension]
    C --> C1[Generic Subjects]
    C --> C2[Regional Curriculum Packs]
    C --> C3[Custom School Packs]

    S --> Q[Question and Diagnosis Extension]
    Q --> Q1[Original Sample Questions]
    Q --> Q2[Tagged Question Items]
    Q --> Q3[External Question Bank Adapter]

    S --> O[Outputs]
    O --> O1[Student Feedback]
    O --> O2[Learner Profile]
    O --> O3[Parent Report]
    O --> O4[Teacher Report]
```

## Layer responsibilities

- **Core (`skills/learning-diagnostic/`)** — Platform-agnostic pedagogy, references, templates, diagrams.
- **Adapters (`adapters/`)** — Invocation mechanics, host prompts, workflow glue, and future API stubs.
- **Locales (`locales/`)** — Natural language strings, glossaries, and label packs; tone may vary by culture.
- **Schemas (`schemas/`)** — Contract for structured events, profiles, hints, items, and reports.
- **Evaluation (`evals/`)** — Lightweight cases to catch regressions toward “answer bots.”
- **Privacy / safety references** — Boundaries for minors, PII, and non-clinical stress notes.

## Design guarantees

1. Core logic never imports vendor SDKs.
2. Adapters translate host capabilities (tools, message formats) into the skill’s steps.
3. Locale packs can ship independently of core version bumps when only wording changes.
4. Evaluations guard against premature solutions and misclassified “unknowns.”

## Asset mirrors

Canonical Mermaid sources also live in `skills/learning-diagnostic/assets/diagrams/` for packaging with the skill.
