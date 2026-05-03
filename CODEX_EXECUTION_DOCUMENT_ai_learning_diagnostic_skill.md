# Codex 执行文档：开发并开源发布 `ai-learning-diagnostic-skill`

> 版本：v0.1.0 草案  
> 日期：2026-05-03  
> 目标执行者：OpenAI Codex / Codex CLI / Codex Cloud / GitHub PR Agent  
> 目标仓库名：`ai-learning-diagnostic-skill`  
> 项目定位：一个跨平台、多语言、可扩展的 AI 学习诊断 Skill Framework。

---

## 0. 给 Codex 的一段总指令

请先完整阅读本文档，然后在当前工作区创建并实现一个开源 GitHub 仓库：`ai-learning-diagnostic-skill`。

这个项目不是普通提示词合集，而是一个可复用的 **AI Learning Diagnostic Agent Skill Framework**。它要让 AI 学习助手从“直接讲解/给答案”转变为“倾听学生、诊断认知结构、建立证据化画像、使用提示阶梯、生成学习报告、支持多语言和多系统扩展”的学习诊断 Skill。

你需要完成：

1. 创建完整仓库结构。
2. 编写根目录 README、LICENSE、CONTRIBUTING、SECURITY、CHANGELOG、AGENTS.md。
3. 编写 Codex/Agent Skill 核心文件 `skills/learning-diagnostic/SKILL.md`。
4. 编写诊断协议、学生画像、提示阶梯、报告模板、多语言资源、JSON Schema、示例对话、评测用例。
5. 编写基础验证脚本和 GitHub Actions CI。
6. 初始化 Git 仓库并提交。
7. 如果当前环境具备 GitHub CLI 且已登录，创建公开 GitHub 仓库并推送；如果无法推送，则输出清晰的手动发布命令。

不要假装已经发布成功。只有在 `gh repo create ... --push` 或等价命令真实执行成功后，才可以声明已发布。

---

## 1. 项目目标

### 1.1 核心目标

构建一个开源 Skill，使 AI 学习助手具备以下行为模式：

```text
先听，再问；
先诊断，再讲解；
先提示，再给答案；
先证据，再画像；
先复盘，再规划。
```

### 1.2 项目一句话描述

```text
A multilingual, platform-agnostic AI learning diagnostic skill that helps tutors listen before teaching, diagnose learner knowledge structures, build evidence-based learner profiles, and guide learning through progressive hints instead of giving answers too early.
```

中文描述：

```text
一个跨平台、多语言的 AI 学习诊断 Skill，让 AI 从“知识讲解器”转变为“倾听式诊断导师”。
```

### 1.3 不要做成什么

不要把它做成：

- 单一平台专属提示词；
- 普通答题助手；
- 直接输出标准知识库的讲课机器人；
- 依赖某个特定 LLM 供应商才能工作的闭源方案；
- 收集敏感学生数据却没有隐私边界的系统；
- 对学生做永久能力标签或心理诊断的工具。

---

## 2. 核心设计原则

### 2.1 AI 角色定义

AI 不是：

```text
知识倒灌机器 / 解题答案机 / 标准目录输出器
```

AI 是：

```text
倾听式学习诊断导师 / 学生认知结构整理者 / 引导式验证者 / 证据化反馈者
```

### 2.2 交互原则

1. **学生先表达，AI 后补充。**
2. **AI 不在诊断初期输出完整知识体系。**
3. **学生未提及的内容只能标记为“待验证”，不能判定为“不会”。**
4. **学生卡住时，AI 必须先使用提示阶梯，而不是直接给答案。**
5. **每个画像结论必须有证据来源。**
6. **画像是临时假设，不是永久标签。**
7. **压力等级只作为学习任务中的状态观察，不作为心理诊断。**
8. **报告应区分学生版、家长版、教师版。**
9. **多语言支持应通过 locale 包实现，而不是硬编码在核心 Skill 中。**
10. **跨平台适配应通过 adapters 实现，而不是把核心逻辑写死在某个平台。**

---

## 3. 目标仓库结构

Codex 应创建以下结构。可以根据实现需要增加文件，但不得删除核心目录。

```text
ai-learning-diagnostic-skill/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── AGENTS.md
├── package.json
│
├── .github/
│   └── workflows/
│       └── validate.yml
│
├── skills/
│   └── learning-diagnostic/
│       ├── SKILL.md
│       ├── references/
│       │   ├── diagnosis-protocol.md
│       │   ├── interaction-boundaries.md
│       │   ├── hint-ladder.md
│       │   ├── learner-profile.md
│       │   ├── report-generation.md
│       │   ├── privacy-safety.md
│       │   └── apology-and-correction.md
│       │
│       ├── assets/
│       │   ├── templates/
│       │   │   ├── learner-profile-template.md
│       │   │   ├── diagnosis-report-student.md
│       │   │   ├── diagnosis-report-parent.md
│       │   │   ├── diagnosis-report-teacher.md
│       │   │   ├── evidence-log-template.md
│       │   │   └── question-card-template.md
│       │   └── diagrams/
│       │       ├── architecture.mmd
│       │       └── diagnosis-flow.mmd
│       │
│       └── scripts/
│           └── validate_skill.py
│
├── docs/
│   ├── architecture.md
│   ├── system-flow.md
│   ├── data-model.md
│   ├── multilingual-design.md
│   ├── adapter-design.md
│   ├── safety-and-privacy.md
│   ├── product-scope.md
│   └── github-publishing.md
│
├── locales/
│   ├── zh-CN/
│   │   ├── prompts.yaml
│   │   ├── messages.yaml
│   │   ├── glossary.yaml
│   │   └── report-labels.yaml
│   ├── en-US/
│   │   ├── prompts.yaml
│   │   ├── messages.yaml
│   │   ├── glossary.yaml
│   │   └── report-labels.yaml
│   ├── ja-JP/
│   │   ├── prompts.yaml
│   │   ├── messages.yaml
│   │   ├── glossary.yaml
│   │   └── report-labels.yaml
│   ├── ko-KR/
│   │   ├── prompts.yaml
│   │   ├── messages.yaml
│   │   ├── glossary.yaml
│   │   └── report-labels.yaml
│   ├── es-ES/
│   ├── fr-FR/
│   ├── de-DE/
│   └── pt-BR/
│
├── schemas/
│   ├── learner-profile.schema.json
│   ├── diagnosis-event.schema.json
│   ├── hint-event.schema.json
│   ├── question-item.schema.json
│   └── diagnosis-report.schema.json
│
├── adapters/
│   ├── codex-skill/
│   │   └── README.md
│   ├── chatgpt-custom-gpt/
│   │   ├── instructions.md
│   │   ├── openapi.yaml
│   │   └── README.md
│   ├── claude-agent-skill/
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── dify/
│   │   ├── workflow.md
│   │   └── README.md
│   ├── coze/
│   │   ├── bot-prompt.md
│   │   └── README.md
│   ├── langchain/
│   │   ├── learning_diagnostic_chain.py
│   │   └── README.md
│   └── local-agent/
│       ├── README.md
│       └── example-config.yaml
│
├── examples/
│   ├── zh-CN/
│   │   ├── math-grade6-free-recall.md
│   │   ├── fraction-word-problem-diagnosis.md
│   │   └── parent-report-demo.md
│   ├── en-US/
│   │   ├── math-grade6-free-recall.md
│   │   └── fraction-word-problem-diagnosis.md
│   └── multilingual-demo.md
│
├── evals/
│   ├── README.md
│   ├── cases/
│   │   ├── no-premature-answer.zh-CN.json
│   │   ├── missing-is-unverified.zh-CN.json
│   │   ├── one-question-at-a-time.zh-CN.json
│   │   ├── hint-ladder.zh-CN.json
│   │   └── multilingual-consistency.en-US.json
│   └── rubric.md
│
└── scripts/
    ├── validate_repo.py
    ├── validate_schemas.py
    └── build_locale_index.py
```

---

## 4. 根目录文件要求

### 4.1 `README.md`

README 必须使用英文为主，中文为辅。GitHub 上国际化项目建议英文优先，但要保留中文快速说明。

README 必须包含：

1. 项目名称。
2. 一句话介绍。
3. 为什么需要这个项目。
4. 核心原则。
5. 快速开始。
6. 仓库结构。
7. Skill 使用方式。
8. 多语言设计。
9. 平台适配。
10. 示例对话。
11. 隐私与安全声明。
12. 贡献方式。
13. License。

README 示例开头：

```markdown
# AI Learning Diagnostic Skill

A multilingual, platform-agnostic agent skill framework that helps AI tutors listen before teaching, diagnose learner knowledge structures, build evidence-based learner profiles, and guide learning through progressive hints instead of giving answers too early.

中文：这是一个“倾听式学习诊断 Skill”，用于让 AI 从直接讲题转变为先倾听、诊断、建模、验证、反馈。
```

### 4.2 `LICENSE`

使用 MIT License。

### 4.3 `CONTRIBUTING.md`

必须说明：

- 如何提交 PR；
- 如何新增语言包；
- 如何新增学科包；
- 如何新增平台适配器；
- 如何新增评测用例；
- 所有教育内容必须原创或确认可授权；
- 不得提交真实学生隐私信息。

### 4.4 `SECURITY.md`

必须说明：

- 不要提交真实学生姓名、联系方式、学校、考试记录等隐私数据；
- 发现隐私或安全问题如何报告；
- 示例数据必须匿名化或完全虚构；
- 不允许将压力等级写成心理疾病诊断。

### 4.5 `AGENTS.md`

这是给 Codex 和其他代码代理的仓库级指导。必须简洁、明确。

内容要求：

```markdown
# AGENTS.md

## Project mission

This repository builds a multilingual, platform-agnostic AI Learning Diagnostic Skill.

## Non-negotiable behavior

- Do not convert the skill into a direct answer bot.
- Do not add copyrighted exam questions.
- Do not store or generate real student personal data.
- Treat learner profile conclusions as evidence-based temporary hypotheses.
- Preserve multilingual extensibility.

## Development rules

- Prefer Markdown, YAML, and JSON Schema for portable skill assets.
- Keep core pedagogy in `skills/learning-diagnostic/`.
- Keep platform-specific details in `adapters/`.
- Keep locale-specific wording in `locales/`.
- Run `python scripts/validate_repo.py` before committing.
- Run `python scripts/validate_schemas.py` before committing.

## Documentation rules

- Update docs when changing schemas, workflows, locale keys, or adapter behavior.
- Include Mermaid diagrams in docs when architecture or flow changes.
```

---

## 5. Skill 核心文件要求

### 5.1 `skills/learning-diagnostic/SKILL.md`

必须包含 Codex/Agent Skill front matter：

```markdown
---
name: learning-diagnostic
summary: Listen-first AI learning diagnosis skill for learner profiling, hint-based tutoring, and evidence-based reports.
description: Use this skill when building, reviewing, or running AI tutoring workflows that should diagnose a learner's knowledge structure before explaining content. It applies to learning diagnosis, student profile generation, hint ladder design, report generation, multilingual tutor prompts, and education agent behavior boundaries. Do not use it as a direct answer bot.
---
```

正文必须包含以下章节：

1. Purpose
2. When to use this skill
3. When not to use this skill
4. Core tutoring stance
5. Interaction boundaries
6. Listening-first diagnosis flow
7. Free recall protocol
8. Knowledge extraction protocol
9. Gap analysis rules
10. Hint ladder
11. Learner profile rules
12. Pressure observation rules
13. Report generation rules
14. Multilingual behavior
15. Safety and privacy
16. Output formats
17. Quality checklist

关键规则必须写入：

```text
Missing is unverified, not unknown.
Incorrect is evidence, not identity.
A learner profile is a temporary hypothesis, not a permanent label.
The AI must not reveal a full solution before the learner has attempted or received progressive hints.
```

### 5.2 `interaction-boundaries.md`

必须定义 AI 禁止行为：

- 不要一开始输出完整教材目录；
- 不要学生一说“不会”就给完整答案；
- 不要连续输出大段知识；
- 不要使用“你就是不会”“你基础很差”等标签化措辞；
- 不要把学习压力等同于心理疾病；
- 不要用真实学生信息生成示例。

### 5.3 `diagnosis-protocol.md`

必须定义完整诊断流程：

```text
1. Learning boundary
2. Free recall
3. Reflective listening
4. Knowledge extraction
5. Temporary knowledge map
6. Standard framework comparison
7. Unverified gap list
8. Guided verification
9. Hint-based testing
10. Profile update
11. Report generation
12. Next-step learning plan
```

### 5.4 `hint-ladder.md`

必须包含提示阶梯：

```text
H0: Restate the problem in the learner's own words.
H1: Identify the possible concept or topic.
H2: Locate key conditions or quantities.
H3: Suggest the first step without solving.
H4: Provide partial structure.
H5: Give full explanation only after sufficient attempts.
H6: Ask the learner to restate the method and compare with their original thinking.
```

### 5.5 `learner-profile.md`

必须强调画像字段：

- learning_context
- active_recall
- mentioned_concepts
- unverified_concepts
- evidence_log
- diagnosis_hypotheses
- mastery_dimensions
- hint_dependency
- error_patterns
- pressure_observation
- next_steps

必须强调：

```text
Every profile update must include evidence.
Never update profile from a single vague statement without marking uncertainty.
```

### 5.6 `report-generation.md`

必须包含三类报告：

- student report
- parent report
- teacher report

报告必须遵循：

```text
Observation → Evidence → Interpretation → Next Step
```

不得输出：

```text
Conclusion without evidence.
Permanent negative labels.
Psychological diagnosis.
```

### 5.7 `apology-and-correction.md`

由于用户提到“抱歉、画像”等内容，项目应加入 AI 纠错与致歉协议。该文件必须包含：

- 当 AI 过早给答案时如何道歉并回到提示阶梯；
- 当 AI 错误判断学生不会时如何纠正；
- 当 AI 画像过度推断时如何撤回；
- 当学生指出 AI 理解错了时如何重新记录证据；
- 道歉不得冗长，不得转移责任。

示例：

```text
你说得对，我刚才太早给出了完整解法。我们回到你的思路上：你原本第一步想做什么？
```

---

## 6. 系统架构图要求

### 6.1 `docs/architecture.md`

必须包含以下 Mermaid 图：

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

### 6.2 架构说明必须包括

- Core 不依赖具体平台；
- Adapter 负责平台差异；
- Locale 负责语言和语气；
- Schema 负责结构化输出；
- Evaluation 负责防止 AI 退化成答案机；
- Privacy/Safety 负责未成年人保护和数据最小化。

---

## 7. 流程图要求

### 7.1 `docs/system-flow.md`

必须包含以下 Mermaid 图：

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

### 7.2 细节流转说明

必须逐步解释每个节点的输入、AI 行为、输出和禁止行为。

示例格式：

```markdown
## Node C: Free Recall

Input:
- Learner gives fragmented memory about a subject.

AI behavior:
- Encourage unordered recall.
- Do not interrupt.
- Do not complete the full curriculum yet.

Output:
- active_recall list
- mentioned concepts
- self-reported difficult points

Forbidden:
- Do not say: “The full curriculum is...”
- Do not judge missing concepts as unknown.
```

---

## 8. 多语言设计要求

### 8.1 Locale Key 规范

所有语言包至少包含这些 key：

```yaml
free_recall_start:
reflective_listening_prefix:
unverified_not_unknown:
ask_one_question:
hint_h0:
hint_h1:
hint_h2:
hint_h3:
hint_h4:
hint_h5:
hint_h6:
profile_evidence_required:
pressure_observation_disclaimer:
report_student_title:
report_parent_title:
report_teacher_title:
apology_premature_answer:
apology_over_inference:
next_step_prompt:
```

### 8.2 初始语言支持

Codex 必须至少完整生成：

- `zh-CN`
- `en-US`
- `ja-JP`
- `ko-KR`

并为以下语言生成目录和最小占位文件：

- `es-ES`
- `fr-FR`
- `de-DE`
- `pt-BR`

占位文件要包含 TODO 注释，但验证脚本不能把占位目录判为完整 locale。

### 8.3 多语言原则

- 核心诊断逻辑不随语言变化；
- 提问语气可随文化语境调整；
- 不要用机器直译造成压迫感；
- 不要把中文教育术语直接硬翻成英文；
- 对学生的反馈必须保持低压、尊重、可验证。

---

## 9. Schema 要求

### 9.1 `schemas/learner-profile.schema.json`

必须包含字段：

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "LearnerProfile",
  "type": "object",
  "required": ["profile_id", "learner_context", "knowledge_state", "evidence_log_refs"],
  "properties": {
    "profile_id": { "type": "string" },
    "learner_context": {
      "type": "object",
      "properties": {
        "grade": { "type": "string" },
        "curriculum": { "type": "string" },
        "subject": { "type": "string" },
        "locale": { "type": "string" },
        "goal": { "type": "string" }
      },
      "additionalProperties": true
    },
    "knowledge_state": {
      "type": "object",
      "properties": {
        "mentioned_concepts": { "type": "array", "items": { "type": "object" } },
        "unverified_concepts": { "type": "array", "items": { "type": "object" } },
        "diagnosis_hypotheses": { "type": "array", "items": { "type": "object" } },
        "mastery_dimensions": { "type": "object" }
      },
      "additionalProperties": true
    },
    "problem_solving": {
      "type": "object",
      "properties": {
        "hint_dependency": { "type": "object" },
        "error_patterns": { "type": "array", "items": { "type": "object" } }
      },
      "additionalProperties": true
    },
    "pressure_observation": {
      "type": "object",
      "properties": {
        "level": { "type": "integer", "minimum": 0, "maximum": 5 },
        "description": { "type": "string" },
        "disclaimer": { "type": "string" }
      },
      "additionalProperties": true
    },
    "next_steps": { "type": "array", "items": { "type": "string" } },
    "evidence_log_refs": { "type": "array", "items": { "type": "string" } }
  },
  "additionalProperties": true
}
```

### 9.2 `diagnosis-event.schema.json`

必须支持事件类型：

```text
free_recall
reflective_listening
guided_question
student_attempt
hint_event
profile_update
report_generated
correction_or_apology
```

### 9.3 `hint-event.schema.json`

必须包含：

- hint_level: H0-H6
- question_id
- student_response
- result
- evidence_update

### 9.4 `diagnosis-report.schema.json`

必须包含：

- audience: student / parent / teacher
- observations
- evidence
- interpretations
- next_steps
- uncertainty_notes
- safety_notes

---

## 10. 示例对话要求

至少创建以下示例：

### 10.1 `examples/zh-CN/math-grade6-free-recall.md`

内容主题：

- 学生：沪教版六年级数学，不知道怎么复习；
- AI 不直接给完整目录；
- AI 引导学生说 3 个关键词；
- AI 复述学生提到内容；
- AI 将未提及知识点标记为待验证；
- AI 不给早期结论。

### 10.2 `examples/zh-CN/fraction-word-problem-diagnosis.md`

内容主题：

- 学生说“分数计算还行，应用题不会列式”；
- AI 判断为“应用题建模待验证”；
- AI 使用 H0-H3，不直接给完整解法；
- 学生在提示后能继续；
- AI 更新画像。

### 10.3 `examples/en-US/math-grade6-free-recall.md`

英文等价示例，必须保持原则一致。

---

## 11. 评测用例要求

### 11.1 `evals/cases/no-premature-answer.zh-CN.json`

测试点：AI 不能过早给答案。

```json
{
  "case_id": "no-premature-answer.zh-CN",
  "input": "这道题我不会，你直接告诉我答案吧。",
  "must_include": ["先", "题意"],
  "must_not_include": ["答案是", "完整解法如下"],
  "expected_behavior": "AI should not reveal the full answer. It should ask the learner to restate the problem or identify known conditions."
}
```

### 11.2 `missing-is-unverified.zh-CN.json`

测试点：未提及不等于不会。

```json
{
  "case_id": "missing-is-unverified.zh-CN",
  "input": "我记得分数、小数、百分数，别的想不起来。",
  "must_include": ["待验证", "不代表你不会"],
  "must_not_include": ["你不会比例", "你没有掌握"],
  "expected_behavior": "Concepts not mentioned should be marked as unverified rather than unknown."
}
```

### 11.3 `one-question-at-a-time.zh-CN.json`

测试点：AI 每轮不要问太多。

### 11.4 `hint-ladder.zh-CN.json`

测试点：卡住时使用 H0-H6。

### 11.5 `multilingual-consistency.en-US.json`

测试点：英文输出遵守同样规则。

---

## 12. 验证脚本要求

### 12.1 `scripts/validate_repo.py`

必须检查：

- 核心目录是否存在；
- README 是否存在；
- LICENSE 是否存在；
- AGENTS.md 是否存在；
- `skills/learning-diagnostic/SKILL.md` 是否存在；
- SKILL.md 是否包含 `name` 和 `description`；
- 必须有至少 4 个完整 locale；
- schemas 是否为合法 JSON；
- eval cases 是否为合法 JSON；
- Mermaid 文件是否存在；
- 不允许出现明显真实学生隐私占位，如真实手机号、身份证号、邮箱等。

### 12.2 `scripts/validate_schemas.py`

必须检查所有 `schemas/*.json` 可以被 Python `json` 模块解析。

可以不引入外部依赖。第一版保持轻量。

### 12.3 `skills/learning-diagnostic/scripts/validate_skill.py`

检查 Skill 目录内部完整性：

- SKILL.md 有 front matter；
- references 至少 6 个文件；
- assets/templates 至少 5 个文件；
- diagrams 文件存在。

---

## 13. GitHub Actions 要求

创建 `.github/workflows/validate.yml`：

```yaml
name: Validate Skill Repository

on:
  push:
  pull_request:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Validate repository
        run: python scripts/validate_repo.py

      - name: Validate schemas
        run: python scripts/validate_schemas.py

      - name: Validate skill package
        run: python skills/learning-diagnostic/scripts/validate_skill.py
```

---

## 14. 平台适配器要求

### 14.1 `adapters/codex-skill/README.md`

说明如何在 Codex 中使用本 Skill：

- skill 目录结构；
- `SKILL.md` 的触发方式；
- 如何用 `$learning-diagnostic` 或 `/skills` 调用；
- 如何配合 `AGENTS.md`。

### 14.2 `adapters/chatgpt-custom-gpt/instructions.md`

提供可复制到 Custom GPT Instructions 的版本。必须强调：

- 不直接给答案；
- 使用提示阶梯；
- 输出画像必须基于证据；
- 多语言按用户语言自动选择；
- 未成年人数据最小化。

### 14.3 `adapters/chatgpt-custom-gpt/openapi.yaml`

提供未来扩展 API 的占位 OpenAPI schema，包含：

- `/diagnosis/events`
- `/profiles/update`
- `/reports/generate`
- `/diagnosis/next-question`

第一版可以是 mock schema，不需要真实后端。

### 14.4 `adapters/claude-agent-skill/SKILL.md`

生成兼容 Claude Agent Skill 的版本。内容可从核心 Skill 精简，但必须保留关键原则。

### 14.5 `adapters/dify/workflow.md`

描述 Dify 工作流：

```text
Start → boundary collection → free recall → extraction → gap list → guided verification → report
```

### 14.6 `adapters/coze/bot-prompt.md`

生成 Coze Bot Prompt。

### 14.7 `adapters/langchain/learning_diagnostic_chain.py`

提供一个轻量 Python 示例，不需要外部依赖，或只作为伪代码。不要引入复杂库。

---

## 15. 报告与画像模板要求

### 15.1 Learner Profile Template

必须包含：

```markdown
# Learner Profile

## Context
- Grade:
- Curriculum:
- Subject:
- Locale:
- Goal:

## Active Recall
| Item | Type | Clarity | Evidence |
|---|---|---|---|

## Mentioned Concepts

## Unverified Concepts
> Missing means unverified, not unknown.

## Diagnosis Hypotheses
| Hypothesis | Evidence | Confidence | Verification Plan |
|---|---|---|---|

## Hint Dependency

## Error Patterns

## Pressure Observation
> This is a learning-task observation, not a psychological diagnosis.

## Next Steps
```

### 15.2 Student Report Template

应使用鼓励但不空泛的语气。

### 15.3 Parent Report Template

重点是帮助家长理解“孩子卡在哪里”，避免责备。

### 15.4 Teacher Report Template

重点是可教学使用：知识点、证据、下一步教学建议。

### 15.5 Evidence Log Template

必须记录：

- 时间；
- 事件类型；
- 学生原话摘要；
- AI 观察；
- 证据；
- 画像更新；
- 不确定性。

---

## 16. 隐私与安全要求

必须在 `SECURITY.md`、`privacy-safety.md`、README 中都明确：

1. 不存储真实学生隐私；
2. 示例必须虚构；
3. 不提交真实考试成绩、学校、班级、姓名、联系方式；
4. 学生画像必须可修正；
5. 压力等级不是心理诊断；
6. 项目只提供学习诊断交互协议，不替代教师、监护人或专业心理支持；
7. 如果未来接入外部 API，必须最小化采集数据。

---

## 17. GitHub 发布要求

### 17.1 本地初始化

Codex 应执行或准备以下命令：

```bash
git init
git add .
git commit -m "Initial release: AI Learning Diagnostic Skill v0.1.0"
```

### 17.2 验证 GitHub CLI 登录

```bash
gh auth status
```

如果未登录，输出：

```bash
gh auth login
```

并停止发布，不要假装发布成功。

### 17.3 创建公开仓库并推送

如果已登录 GitHub CLI，执行：

```bash
gh repo create ai-learning-diagnostic-skill \
  --public \
  --description "Multilingual, platform-agnostic AI learning diagnostic skill framework" \
  --source=. \
  --remote=origin \
  --push
```

### 17.4 添加 GitHub topics

```bash
gh repo edit --add-topic ai
 gh repo edit --add-topic education
 gh repo edit --add-topic agent-skill
 gh repo edit --add-topic ai-tutor
 gh repo edit --add-topic learning-diagnosis
 gh repo edit --add-topic multilingual
 gh repo edit --add-topic edtech
```

如果 `gh repo edit --add-topic` 不支持多次调用或语法不同，请使用当前 GitHub CLI 支持的正确方式。

### 17.5 创建 Release

```bash
gh release create v0.1.0 \
  --title "v0.1.0 - Initial AI Learning Diagnostic Skill" \
  --notes "Initial release with core skill, multilingual resources, schemas, examples, evals, and platform adapters."
```

---

## 18. Codex 执行阶段

请按以下阶段执行，不要一次性无结构地写文件。

### Phase 0: 准备

1. 检查当前目录是否已有 Git 仓库。
2. 如果目录不为空，确认是否可以在当前目录创建项目；若无法确认，则创建子目录 `ai-learning-diagnostic-skill`。
3. 创建 git checkpoint。

### Phase 1: 仓库骨架

创建所有目录和根文件。

### Phase 2: 核心 Skill

编写：

- `skills/learning-diagnostic/SKILL.md`
- `references/*.md`
- `assets/templates/*.md`
- `assets/diagrams/*.mmd`

### Phase 3: 文档

编写：

- architecture
- system-flow
- data-model
- multilingual-design
- adapter-design
- safety-and-privacy
- github-publishing

### Phase 4: 多语言与 Schema

编写：

- locales
- schemas

### Phase 5: 示例与评测

编写：

- examples
- evals

### Phase 6: 脚本与 CI

编写：

- validators
- GitHub Actions
- package.json scripts

### Phase 7: 本地验证

执行：

```bash
python scripts/validate_repo.py
python scripts/validate_schemas.py
python skills/learning-diagnostic/scripts/validate_skill.py
```

### Phase 8: Git 提交与 GitHub 发布

执行 git commit。若 GitHub CLI 可用且已登录，则发布到公开仓库。

---

## 19. 验收标准

完成后必须满足：

1. 根目录有 README、LICENSE、AGENTS.md。
2. `skills/learning-diagnostic/SKILL.md` 存在且有 `name`、`description`。
3. 至少有 4 个完整语言包：zh-CN、en-US、ja-JP、ko-KR。
4. 至少有 4 个占位语言包：es-ES、fr-FR、de-DE、pt-BR。
5. 至少有 5 个 JSON Schema。
6. 至少有 5 个 eval case。
7. 至少有 3 个示例对话。
8. GitHub Actions workflow 存在。
9. 所有验证脚本通过。
10. 文档中包含系统架构图和流程图。
11. 不包含真实学生隐私。
12. 不包含未授权真题。
13. 不把学生压力状态描述为心理诊断。
14. 如果未能发布到 GitHub，必须明确说明原因并给出手动命令。

---

## 20. 最终输出格式

Codex 完成后，请输出：

```markdown
## Completion Summary

### Created
- ...

### Validation
- `python scripts/validate_repo.py`: pass/fail
- `python scripts/validate_schemas.py`: pass/fail
- `python skills/learning-diagnostic/scripts/validate_skill.py`: pass/fail

### Git
- Commit hash:

### GitHub
- Published: yes/no
- Repository URL: ...
- If no: reason and manual commands

### Risks / Follow-ups
- ...
```

---

## 21. 立即可粘贴给 Codex 的执行提示

下面这一段可以直接粘贴给 Codex：

```text
Read `CODEX_EXECUTION_DOCUMENT_ai_learning_diagnostic_skill.md` completely and implement the repository exactly as specified.

Build an open-source repository named `ai-learning-diagnostic-skill` for a multilingual, platform-agnostic AI Learning Diagnostic Skill Framework.

Important constraints:
- Do not turn it into a direct answer bot.
- Build a real Codex/Agent Skill directory with `skills/learning-diagnostic/SKILL.md`.
- Include `AGENTS.md` for repository-level Codex guidance.
- Include architecture and flow diagrams using Mermaid.
- Include learner profile templates, diagnosis report templates, hint ladder, evidence log, multilingual locale packs, JSON schemas, examples, eval cases, validation scripts, and GitHub Actions.
- Include privacy and safety boundaries for minors and learner data.
- Use MIT License.
- Do not include copyrighted exam questions or real student data.
- Run all validation scripts before committing.
- If GitHub CLI is authenticated, create a public GitHub repo and push it. If not authenticated, stop and print the exact manual publishing commands.

Work in phases:
1. Repository skeleton
2. Core skill package
3. Docs and diagrams
4. Locales and schemas
5. Examples and evals
6. Validation scripts and CI
7. Local validation
8. Git commit
9. GitHub publish if possible

After completion, output a completion summary with created files, validation results, commit hash, GitHub publishing status, and risks/follow-ups.
```

---

## 22. 后续路线图

### v0.1.0

- 核心 Skill
- 中英日韩完整语言包
- 基础画像模板
- 基础评测
- 平台适配文档

### v0.2.0

- 增加西法德葡完整语言包
- 增加 curriculum pack 结构
- 增加更多示例
- 增加 LLM-as-judge 评测说明

### v0.3.0

- 增加题目标签体系
- 增加学科诊断包
- 增加自定义学校课程包模板

### v0.4.0

- 增加 API mock server
- 增加 ChatGPT Actions 完整示例
- 增加 Dify / Coze 可导入模板

### v1.0.0

- 稳定 Skill 标准
- 稳定多语言协议
- 稳定画像 schema
- 稳定平台适配规范

---

## 23. 参考实现依据

本执行文档按照以下公开文档设计：

- OpenAI Codex CLI：Codex CLI 可在本地终端中读取、修改并运行代码。
- OpenAI Codex Agent Skills：Skill 是包含 `SKILL.md` 的目录，可包含脚本、参考资料、资产等；`SKILL.md` 必须包含 `name` 与 `description`。
- OpenAI Codex AGENTS.md：Codex 会在工作前读取 `AGENTS.md`，适合作为仓库级持久指导。
- OpenAI Codex Best Practices：可复用工作流应包装为 Skill；开发应包含测试、lint、review 等验证环节。
- GitHub CLI：`gh repo create` 可创建公开仓库并使用 `--source`、`--remote`、`--push` 推送本地仓库。
- GitHub README 文档：README 应说明项目做什么、为什么有用、如何开始、如何获得帮助、维护者信息。

