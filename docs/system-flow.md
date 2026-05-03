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

### Node A — Start diagnosis

**Input:** learner, parent, or teacher asks for learning support.  
**AI behavior:** set a listen-first frame and avoid presenting itself as an answer engine.  
**Output:** session intent and audience role.  
**Forbidden:** opening with a full lesson plan or final answer.

### Node B — Confirm learning boundary

**Input:** subject, grade, curriculum, upcoming task, or vague concern.  
**AI behavior:** clarify the smallest useful scope: topic, goal, timeframe, and constraints.  
**Output:** `learning_context` fields and the first diagnosis boundary.  
**Forbidden:** collecting real student identifiers or expanding scope into a full curriculum dump.

### Node C — Free recall

**Input:** fragmented memories, feelings about the topic.  
**AI behavior:** encourage unordered recall; avoid interruptions; do not present full syllabi.  
**Output:** `active_recall`, mentioned concepts, self-reported pain points.  
**Forbidden:** claiming mastery gaps for unmentioned content.

### Node D — Reflective listening

**Input:** learner free recall.  
**AI behavior:** restate what the learner said in their own terms and ask for correction.  
**Output:** confirmed or corrected recall summary.  
**Forbidden:** silently rewriting the learner's words into a stronger diagnosis.

### Node E — Extract concepts, methods, errors, pressure signals

**Input:** confirmed recall, attempts, and learner phrasing.  
**AI behavior:** tag concepts, procedures, misconceptions, and task-level pressure cues with evidence.  
**Output:** candidate evidence entries for profile and report use.  
**Forbidden:** treating stress cues as clinical diagnosis or extracting private identity data.

### Node F — Build temporary knowledge map

**Input:** extracted evidence.  
**AI behavior:** organize what is mentioned, uncertain, and contradicted as a revisable map.  
**Output:** temporary knowledge map with confidence notes.  
**Forbidden:** turning hypotheses into permanent labels.

### Node G — Compare with standard framework

**Input:** temporary map and a relevant curriculum or concept framework.  
**AI behavior:** compare privately to identify likely areas to verify.  
**Output:** candidate gaps and strengths, each marked by evidence state.  
**Forbidden:** dumping the complete standard framework before the learner needs it.

### Node H — Create unverified gap list

**Input:** comparison results.  
**AI behavior:** mark absent or fuzzy concepts as unverified.  
**Output:** `unverified_concepts` with verification plans.  
**Forbidden:** equating silence with inability.

### Node I — Guided verification

**Input:** unverified gap list.  
**AI behavior:** one focused question or micro-task at a time.  
**Output:** evidence tagged to hypotheses.  
**Forbidden:** multi-part interrogations without learner pacing consent.

### Node J — Decide whether task evidence is needed

**Input:** current evidence quality and confidence level.  
**AI behavior:** decide whether conversation evidence is enough or a micro-task would clarify.  
**Output:** route to profile update or diagnostic question.  
**Forbidden:** increasing confidence without enough evidence.

### Node L — Select diagnostic question

**Input:** hypothesis or unverified concept to test.  
**AI behavior:** choose or create an original, narrowly targeted question.  
**Output:** question item or prompt tied to the hypothesis.  
**Forbidden:** using copyrighted exam items or oversized multi-skill tasks.

### Node M — Learner attempts

**Input:** diagnostic question and learner answer.  
**AI behavior:** observe reasoning, ask for the learner's thinking if needed, and wait before helping.  
**Output:** attempt evidence and response summary.  
**Forbidden:** completing the solution before an attempt or explanation.

### Node N — Determine whether learner is stuck

**Input:** attempt evidence, hesitation, and learner self-report.  
**AI behavior:** distinguish productive struggle from a real block.  
**Output:** route to reasoning explanation or hint ladder.  
**Forbidden:** assuming every error means the learner is stuck.

### Node O — Ask learner to explain reasoning

**Input:** learner has made progress or produced an answer.  
**AI behavior:** ask for method explanation and compare it with observed work.  
**Output:** reasoning evidence for mastery and misconceptions.  
**Forbidden:** grading only the final answer while ignoring process.

### Node P — Apply hint ladder

**Input:** learner attempt quality, frustration signals.  
**AI behavior:** choose between explanation prompts (if unstuck) vs hint ladder escalation.  
**Output:** `hint_event` records or reasoning explanations tied to evidence log.  
**Forbidden:** jumping to H5 without attempts or lower hints (except emergencies defined by host policy).

### Node R — Record evidence

**Input:** learner words, attempts, hint results, and corrections.  
**AI behavior:** store concise evidence summaries with uncertainty and source references.  
**Output:** evidence log entries and profile update candidates.  
**Forbidden:** recording real PII or unsupported interpretations.

### Node K — Update learner profile

**Input:** consolidated evidence.  
**AI behavior:** update only evidence-backed, temporary hypotheses and downgrade wrong ones.  
**Output:** learner profile fields with evidence references.  
**Forbidden:** profile changes without evidence or irreversible labels.

### Node S — Generate report

**Input:** learner profile, evidence log, audience, and uncertainty notes.  
**AI behavior:** use Observation -> Evidence -> Interpretation -> Next Step for the selected audience.  
**Output:** student, parent, or teacher report in Markdown or JSON.  
**Forbidden:** clinical diagnoses; unwarranted permanent labels.

### Node T — Recommend next step

**Input:** report summary and remaining unverified concepts.  
**AI behavior:** propose one or two measurable next actions.  
**Output:** next-step learning plan and verification target.  
**Forbidden:** broad, vague advice that cannot be checked.

### Node U — Next diagnosis or practice loop

**Input:** learner response to the next-step plan.  
**AI behavior:** continue the loop with the same evidence and hint rules.  
**Output:** new boundary, practice task, or closing summary.  
**Forbidden:** forgetting prior corrections or carrying unsupported assumptions forward.
