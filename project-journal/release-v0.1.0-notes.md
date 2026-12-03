First release of **ai-project-architect**, an Agent Skill that turns a project idea into a
small, buildable plan for AI-assisted work, with the simplest option for each part and
fewer agents and tokens.

## What it does

- Asks a few questions once, each with a default (or drafts right away for a concrete job).
- Splits the project into parts and picks the lowest rung that does each job:
  code → tool → workflow → skill → one agent → subagent → multi-agent.
- Gives one plan: assumptions, parts with reasons, a one-page design, risks with rules,
  evals and a token budget if an LLM runs inside the product, and 3–5 first tasks with
  "done" checks.
- Creates `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), rules, a task list and a decision record,
  but only after you say OK to the file list.

## Install

- Claude Code plugin: `/plugin install ai-project-architecture --marketplace mh-mansouri/AIProjectArchitecture`
- Or copy `skills/ai-project-architect/` (also in the zip below) to `.claude/skills/`,
  `~/.claude/skills/`, or for GitHub Copilot CLI `.github/skills/` / `~/.copilot/skills/`.

## Tested

| Agent | Model | Result |
|---|---|---|
| Claude Code 2.1.335 | Opus 5.5 | 11/12 eval cases |
| GitHub Copilot CLI 1.0.119 | auto | 12/12 eval cases |

Cases, grading and full results: `evals/ai-project-architect/`. A real three-turn run on an
invoicing-app idea is in `evals/ai-project-architect/dogfood/`.

## Known limits

- Results come from single runs, and model output varies from run to run.
- A judge model grades the output cases. Read the notes in `results.md`, not just the score.
- Sometimes asks whether a second AI tool will be used, even when one is already named.
