---
name: ai-project-architect
description: Plan and set up a software project that will be built with AI coding tools (Claude Code, Codex, Cursor, Copilot) or that calls an LLM inside it (chatbot, RAG, agent). Scopes it, splits it into parts, picks the simplest option per part (plain code, tool, workflow, skill, single agent, subagent or multi-agent), writes a one-page design with an AI layer (agent instructions, skills, hooks, evals, token budget) and creates starter files, tasks and a project journal. Use this whenever someone starts, plans or structures a new app, tool or side project that they will build with AI or that puts an LLM inside it, even a small one, and even if they only ask "where do I start?" or "how should I structure this?". Also use for "should this be an agent or a skill?", cutting token use or agent sprawl in an AI setup, and setting up AGENTS.md, rules, tasks or hand-offs. Not for writing or fixing one piece of code, or general questions about AI.
license: MIT
metadata:
  version: "0.1.0"
  repo: "https://github.com/mh-mansouri/AIProjectArchitecture"
---

# AI Project Architect

Turn a project idea into a small, buildable plan for AI-assisted work. Default to the
simplest design that works; every extra agent needs a written reason.

## Hard rules

- Write no file before the owner says OK to the file list. Show the list, then stop.
- No part at "subagent" or "multi-agent" without a decision file.
- Nothing is pushed or published without the owner's typed OK.

## Step 1 — Intake (ask once)

Pick one path:

- **A new project to build** (an idea, even a clear one: "I want to build X, where do I
  start?") → ask the questions below in one message, each with a suggested default so the
  owner can just reply "use the defaults". Then stop and wait.
- **A concrete job on something that exists, or one design question** (agent or skill?,
  redesign a setup, set up files in a repo) → do the job now. Fill gaps with sensible
  defaults, list them under "Assumptions", and end with at most 3 questions whose answers
  would change the result.

Start with one line that restates what the request already tells you (tool, users, LLM at
runtime, risks such as answers going to customers), then ask only what is still unknown.
Skip any question the request already answers, fully or in part:

1. What is it, who is it for, and what does "done" look like for the first version?
2. Platform and stack: web, desktop, mobile or CLI? Any language or framework you prefer?
3. Is there a repo? Public or private? License?
4. Which AI tools will build it (Claude Code, Codex, Cursor, Copilot, other)?
5. Does the product itself call an LLM at runtime, or is AI only used to build it?
6. Budget: which Claude plan (Pro, Max) or monthly API budget, and how much time per week.
7. Risk: does anything touch money, personal data, production systems or outside messages?

**After the owner answers, do not ask more questions.** Use a sensible default for anything
still open, list it under "Assumptions", and give the full plan (see "The plan reply") in
that same reply.

If the `project-planning-journaling` skill is installed, use its intake and journal format
instead of repeating them here.

## Step 2 — Split into parts

List the parts (features, jobs, integrations) in a table: part, input, output, how often,
how much judgment it needs, what goes wrong if it fails.

Redesigning an existing AI setup: read its files first (`AGENTS.md`, `CLAUDE.md`,
`.claude/agents/`, `skills/`). If none are in reach, draft the redesign from what the owner
described (assume a typical orchestrator + worker agents setup), say what you assumed, and
ask for the files to refine it. Never answer with questions only.

## Step 3 — Pick a rung for each part

Use [references/agency-ladder.md](references/agency-ladder.md). Start at the bottom and go
up only when the lower rung clearly cannot do the job. Write the result as a table:
part, rung, one-line reason. Any part at "subagent" or "multi-agent" gets a decision file.

## Step 4 — Write the design (fusion)

Follow [references/fusion-method.md](references/fusion-method.md): keep the normal software
design pieces (scope, context diagram, module list, decisions, tests) and add the AI layer
(instruction file, skills list, hooks, evals, token budget). Keep it to one page plus
Mermaid diagrams.

## The plan reply

One reply, in this order. Leave out a row only if it does not apply.

| Section | What goes in it |
|---|---|
| Assumptions | Defaults you chose for anything not answered |
| Parts | Table: part, rung, one-line reason (Steps 2–3) |
| Design | One page + Mermaid (Step 4) |
| Risks | Money, personal data, production, outside messages: a rule or human check for each |
| LLM at runtime | Eval set (what it checks, how many cases), model, token budget: tokens per request × requests per month = monthly cost, within the owner's limit |
| Token rules | Session size limit for the owner's plan or budget, from the table in [references/token-rules.md](references/token-rules.md) |
| Instruction files | `AGENTS.md` is the main file. With Claude Code, `CLAUDE.md` holds one line: `@AGENTS.md` |
| First tasks | 3–5 small tasks, each with a "done" check |
| Files | The list from Step 5, then stop and wait for the owner's OK |

## Step 5 — Scaffold (only after OK)

Create only the files the project needs, from [assets/templates/](assets/templates/):

| File | From template |
|---|---|
| `AGENTS.md` | `AGENTS.template.md` |
| `CLAUDE.md` (Claude Code only): the single line `@AGENTS.md` | none |
| `rules/rules.md` | `rules.template.md` |
| `project-journal/tasks.md` | `tasks.template.md` |
| `project-journal/decisions/0001-<title>.md` | `decision.template.md` |
| `project-journal/sessions/<date>-handoff.md` (when a session ends) | `handoff.template.md` |

List commands such as `git init` apart from the files: they run only after their own OK.

## Step 6 — Token rules

Add the rules in [references/token-rules.md](references/token-rules.md) to the project's
rules file, adjusted to the owner's budget from Step 1.

## Step 7 — Check

- Every part has a rung and a reason; no agent without a reason.
- Each planned skill has at least 3 "should trigger" and 2 "should not trigger" test prompts.
- The first 3–5 tasks are written, small, and each has a clear "done" check.
- Nothing is written before the owner's OK, and nothing is pushed or published without it.

Report as a short table: what was created, what needs the owner.
