@AGENTS.md

## Claude Code only

- Hooks in `.claude/settings.json` put the compact rules, git state and due reminders in context at start, and warn when the session passes the token limit (`AIPA_CONTEXT_LIMIT`, default 300k).
- To use this repo's own skill while building it, copy `skills/ai-project-architect/` to `.claude/skills/` (that folder is git-ignored so the source of truth stays in `skills/`).
- Subagents: only for side tasks with long output (wide search, logs) or a clean-context review. Never split coupled write work across agents.
