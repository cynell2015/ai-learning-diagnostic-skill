# Adapter design

Adapters isolate **host-specific** mechanics from pedagogy.

## Responsibilities

| Concern | Adapter | Core skill |
|---------|---------|------------|
| Tool APIs, MCP, HTTP actions | Yes | No |
| Token-trimmed instructions | Yes | Provides source |
| Workflow orchestration (Dify/Coze) | Yes | Supplies canonical steps |
| Hint ladder semantics | Shared reference | Owns normative text |

## Adding an adapter

1. Create `adapters/<name>/README.md` with setup, env vars, and security notes.
2. Link back to `skills/learning-diagnostic/SKILL.md` as the source of truth.
3. Document how locale selection happens (HTTP header, user setting, etc.).

## Testing adapters

Run repository validators plus manual transcripts using `examples/` to ensure the adapted prompts still forbid premature answers.
