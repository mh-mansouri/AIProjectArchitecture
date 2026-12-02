# Fusion method: normal software design + an AI layer

Keep what classic software design does well. Add what AI-built and AI-powered projects need.
Drop only what AI makes unreliable (fine-grained hour estimates).

| Classic practice | Keep? | AI-era change |
|---|---|---|
| Scope, users, "done" definition | Keep | Write it where the agent reads it at start (journal §1) |
| Requirements / user stories | Keep | Add an acceptance check the agent can run itself |
| Context + container diagram (C4 levels 1–2) | Keep | Add the rung per part (agency map) |
| Module boundaries | Keep, stricter | Small modules = smaller context per task |
| Decision records (ADR) | Keep | Also record model, tool and rung choices |
| Coding standards | Keep | Short rules in AGENTS.md; long guides as skills |
| Unit / integration tests | Keep, more important | They are how the agent knows it is done |
| — | **New** | Evals: test prompts for each skill (should / should not trigger, expected output) |
| — | **New** | Token budget as a non-functional requirement (per session, per month) |
| — | **New** | Hooks that enforce rules (start check, size guard) instead of hoping the model remembers |
| — | **New** | Resumable journal: any new session picks up from one file |
| Code review | Keep | Add a clean-context reviewer subagent; humans approve outside actions |
| Sprints with hour estimates | Change | Milestones + small tasks (S/M/L) + session hand-offs |
| Release, SemVer, changelog | Keep | A skill's description change can change behavior: treat it as a release |

## One-page design template

1. **Scope**: what, for whom, "done" for v1 (3 lines).
2. **Context diagram** (Mermaid): users, the system, outside services, LLM calls.
3. **Parts table**: part | rung | reason | test.
4. **AI layer**: instruction file, skills (name + one line each), hooks, evals, token budget.
5. **Risks**: money, personal data, outside actions, prompt injection from untrusted input.
6. **First tasks**: 3–5 small tasks with a "done" check each.

## Which mix fits which project

| Project kind | Lean on |
|---|---|
| Normal app built with AI help (no LLM at runtime) | Classic design + AI layer for the build process only |
| App with a few LLM features | Classic design; each LLM feature as tool or workflow first |
| Knowledge-heavy assistant (support, accounting, tutoring) | One agent + many skills |
| Research or data-gathering at scale | Workflow or multi-agent with one writer |
| Long-running autonomous operations | One agent + hooks + strict OK rules; add subagents only for noisy side tasks |
