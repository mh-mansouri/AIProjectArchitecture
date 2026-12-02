---
name: ai-project-architect
description: Plan and scaffold a software project that will be built with AI coding agents or that uses LLMs inside it. Scopes the project, splits it into parts, picks the simplest option for each part (plain code, tool, workflow, skill, single agent, subagent or multi-agent), writes a short design that mixes normal software design with an AI layer (agent instructions, skills, hooks, evals, token budget), and creates the starter files, task list and project journal. Use when someone starts a new project with AI, asks "should this be an agent or a skill", wants to cut token use or agent sprawl, or wants rules, tasks and hand-offs set up for AI-assisted work, even if they do not say "architecture".
license: MIT
metadata:
  version: "0.1.0-draft"
  repo: "https://github.com/mh-mansouri/AIProjectArchitecture"
---

# AI Project Architect

Turn a project idea into a small, buildable plan for AI-assisted work. Default to the
simplest design that works; every extra agent needs a written reason.

## Step 1 — Intake (ask before anything else)

Ask only what is not already known, in one message:

1. What is it, who is it for, and what does "done" look like for the first version?
2. Is there a repo? Public or private? License?
3. Which AI tools will build it (Claude Code, Codex, Cursor, Copilot, other)?
4. Does the product itself call an LLM at runtime, or is AI only used to build it?
5. Budget: rough monthly token or money limit, and how much time per week.
6. Risk: does anything touch money, personal data, production systems or outside messages?

If the `project-planning-journaling` skill is installed, use its intake and journal format
instead of repeating them here.

## Step 2 — Split into parts

List the parts (features, jobs, integrations) in a table: part, input, output, how often,
how much judgment it needs, what goes wrong if it fails.

## Step 3 — Pick a rung for each part

Use [references/agency-ladder.md](references/agency-ladder.md). Start at the bottom and go
up only when the lower rung clearly cannot do the job. Write the result as a table:
part, rung, one-line reason. Any part at "subagent" or "multi-agent" gets a decision file.

## Step 4 — Write the design (fusion)

Follow [references/fusion-method.md](references/fusion-method.md): keep the normal software
design pieces (scope, context diagram, module list, decisions, tests) and add the AI layer
(instruction file, skills list, hooks, evals, token budget). Keep it to one page plus
Mermaid diagrams.

## Step 5 — Scaffold

Create only the files the project needs, from [assets/templates/](assets/templates/):

| File | From template |
|---|---|
| `AGENTS.md` (+ `CLAUDE.md` with `@AGENTS.md` for Claude Code) | `AGENTS.template.md` |
| `rules/rules.md` | `rules.template.md` |
| `project-journal/tasks.md` | `tasks.template.md` |
| `project-journal/decisions/0001-<title>.md` | `decision.template.md` |
| `project-journal/sessions/<date>-handoff.md` (when a session ends) | `handoff.template.md` |

Show the file list and wait for the owner's OK before writing into an existing repo.

## Step 6 — Token rules

Add the rules in [references/token-rules.md](references/token-rules.md) to the project's
rules file, adjusted to the owner's budget from Step 1.

## Step 7 — Check

- Every part has a rung and a reason; no agent without a reason.
- Each planned skill has at least 3 "should trigger" and 2 "should not trigger" test prompts.
- The first 3–5 tasks are written, small, and each has a clear "done" check.
- Nothing is pushed or published without the owner's typed OK.

Report as a short table: what was created, what needs the owner.
