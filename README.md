# AI Project Architecture

Open-source **Agent Skills** that help anyone plan and build a project with AI coding agents
(Claude Code, Codex, Cursor, Copilot, Gemini CLI and others) without wasting tokens or
over-building with "many agents".

![A real run of the skill: each part of an invoicing app gets the simplest option that works](docs/images/skill-run.png)

> Status: **v0.1.0** — first release of the `ai-project-architect` skill.
> Test results: [evals/ai-project-architect/results.md](evals/ai-project-architect/results.md).

## Try it

Install the skill (below), open an empty folder, and ask your agent:

> "I want to build an invoicing app with Claude Code. Where do I start?"

It asks a few questions once (each with a default), then gives one plan: parts, the
simplest option for each, a one-page design, risks, first tasks with "done" checks, and the
starter files it would create. Nothing is written until you say OK. A real run:
[evals/ai-project-architect/dogfood/](evals/ai-project-architect/dogfood/README.md).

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
| [`skills/ai-project-architect/`](skills/ai-project-architect/SKILL.md) | The main skill: scope a project, choose a rung per part, write the design, scaffold the files |
| [`rules/rules.md`](rules/rules.md) | The rules AI sessions follow here (tokens, safety, sessions, docs) |
| [`project-journal/`](project-journal/README.md) | Roadmap, tasks, decisions and hand-offs. Open this first in any new session |
| [`AGENTS.md`](AGENTS.md) | Short instructions for any AI coding agent working in this repo |
| [`evals/`](evals/) | Test prompts, results and a real dogfood run |
| [`scripts/`](scripts/) | Hooks and checks (session start, token guard, validators, privacy scan, eval runner) |

## Install

| Agent | How |
|---|---|
| Claude Code, as a plugin (all projects) | `/plugin install ai-project-architecture --marketplace mh-mansouri/AIProjectArchitecture` (Claude Code 2.1.275+), or `/plugin marketplace add mh-mansouri/AIProjectArchitecture` then `/plugin install ai-project-architecture@ai-project-architecture` |
| Claude Code, copy the folder | `skills/ai-project-architect/` → `.claude/skills/` (one project) or `~/.claude/skills/` (all projects) |
| GitHub Copilot CLI | Copy the folder to `.github/skills/`, `.claude/skills/` or `~/.copilot/skills/`, or run `copilot skill add <folder>` |
| Any agent, with the skills CLI | `npx skills add mh-mansouri/AIProjectArchitecture` (Node.js 22.20+; Claude Code, Codex, Cursor, Copilot and 70+ more) |
| Other agents | Any agent that supports [Agent Skills](https://agentskills.io): copy the folder where it looks for skills |

**Plugin install: one permission prompt.** The plugin lives outside your project, so Claude
Code asks before the skill reads its own reference files. Allow it, or skip the prompt by
adding this rule to `~/.claude/settings.json` (tested with Claude Code 2.1.335):

```json
{ "permissions": { "allow": ["Read(~/.claude/plugins/cache/ai-project-architecture/**)"] } }
```

Copying the folder into the project's `.claude/skills/` needs no prompt.

Sources: [Claude Code plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces);
[skills CLI](https://github.com/vercel-labs/skills);
Copilot CLI paths from `copilot skill --help` (v1.0.119);
[Claude Code permissions](https://code.claude.com/docs/en/permissions).

## Contributing

Real project stories help most: where the method fit, and where it broke.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
