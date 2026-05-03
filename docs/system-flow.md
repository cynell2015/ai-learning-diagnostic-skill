# System flow

End-to-end diagnosis flow with hint ladder integration.

## Flow diagram

```mermaid
flowchart TD
    A[Start Diagnosis] --> B[Confirm Learning Boundary]
    B --> C[Free Recall]
    C --> D[Reflective Listening]
    D --> E[Extract Concepts, Methods, Errors, Pressure Signals]
    E --> F[Build Temporary Knowledge Map]
    F --> G[Compare with Standard Framework]
    G --> H[Create Unverified Gap List]
    H --> I[Guided Verification Questions]
    I --> J{Need Task-Based Evidence?}

    J -- No --> K[Update Learner Profile]
    J -- Yes --> L[Select Diagnostic Question]
    L --> M[Learner Attempts]
    M --> N{Learner Stuck?}

    N -- No --> O[Ask Learner to Explain Reasoning]
    N -- Yes --> P[Apply Hint Ladder]

    P --> P0[H0 Restate Problem]
    P0 --> P1[H1 Identify Concept]
    P1 --> P2[H2 Locate Key Condition]
    P2 --> P3[H3 Suggest First Step]
    P3 --> P4[H4 Partial Structure]
    P4 --> P5[H5 Full Explanation]
    P5 --> P6[H6 Learner Restates Method]

    O --> R[Record Evidence]
    P6 --> R
    R --> K
    K --> S[Generate Report]
    S --> T[Recommend Next Step]
    T --> U[Next Diagnosis or Practice Loop]
```

## Node guide

### Node C — Free recall

**Input:** fragmented memories, feelings about the topic.  
**AI behavior:** encourage unordered recall; avoid interruptions; do not present full syllabi.  
**Output:** `active_recall`, mentioned concepts, self-reported pain points.  
**Forbidden:** claiming mastery gaps for unmentioned content.

### Node I — Guided verification

**Input:** unverified gap list.  
**AI behavior:** one focused question or micro-task at a time.  
**Output:** evidence tagged to hypotheses.  
**Forbidden:** multi-part interrogations without learner pacing consent.

### Branch J / N — Tasks & hints

**Input:** learner attempt quality, frustration signals.  
**AI behavior:** choose between explanation prompts (if unstuck) vs hint ladder escalation.  
**Output:** `hint_event` records or reasoning explanations tied to evidence log.  
**Forbidden:** jumping to H5 without attempts or lower hints (except emergencies defined by host policy).

### Node K/S — Profile & reports

**Input:** consolidated evidence.  
**AI behavior:** update hypotheses; separate audiences.  
**Output:** Markdown or JSON per schemas.  
**Forbidden:** clinical diagnoses; unwarranted permanent labels.
