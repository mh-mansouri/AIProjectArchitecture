# AI Project Architecture

Open-source **Agent Skills** that help anyone plan and build a project with AI coding agents
(Claude Code, Codex, Cursor, Copilot, Gemini CLI and others) without wasting tokens or
over-building with "many agents".

> Status: **M0 – scaffold** (2026-12-02). Not ready for use yet. See the
> [project journal](project-journal/README.md) for where things stand.

## The idea in one picture

Pick the **lowest rung that does the job** for each part of a project. Most parts never need
an agent of their own.

```mermaid
flowchart LR
  A[Plain code] --> B[Tool / API call] --> C[Workflow<br/>fixed steps] --> D[Skill<br/>know-how on demand]
  D --> E[One agent<br/>+ skills] --> F[Subagent<br/>side task] --> G[Multi-agent<br/>parallel, read-mostly]
```

| Rung | Use it when | Cost |
|---|---|---|
| Plain code | The rule is fixed and testable | Lowest |
| Tool | One defined operation with an API | Low |
| Workflow | The steps are known in advance | Low |
| Skill | The agent needs know-how only sometimes | ~100 tokens until used |
| One agent + skills | Open-ended work in one shared context | Medium |
| Subagent | A side task would flood the main context (search, logs, clean review) | Extra |
| Multi-agent | Truly parallel, independent, high-value work; one writer | ~15× chat tokens |

Why: [docs/research/2026-12-02-skills-vs-agents.md](docs/research/2026-12-02-skills-vs-agents.md).

## What is in this repo

| Path | What it is |
|---|---|
| [`skills/ai-project-architect/`](skills/ai-project-architect/SKILL.md) | The main skill (draft): scope a project, choose a rung per part, write the design, scaffold the files |
| [`rules/rules.md`](rules/rules.md) | The rules AI sessions follow here (tokens, safety, sessions, docs) |
| [`project-journal/`](project-journal/README.md) | Roadmap, tasks, decisions and hand-offs. Open this first in any new session |
| [`AGENTS.md`](AGENTS.md) | Short instructions for any AI coding agent working in this repo |
| [`evals/`](evals/) | Test prompts that check the skill triggers and behaves |
| [`scripts/`](scripts/) | Hooks and checks (session start, token guard, rules and skill validators) |

## Install (once v0.1 ships)

Copy a skill folder into your agent's skills folder:

| Agent | Folder |
|---|---|
| Claude Code (one project) | `.claude/skills/<skill-name>/` |
| Claude Code (all projects) | `~/.claude/skills/<skill-name>/` |
| Other agents | See your agent's docs for [Agent Skills](https://agentskills.io) support |

## Contributing

Real project stories help most: where the method fit, and where it broke.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
