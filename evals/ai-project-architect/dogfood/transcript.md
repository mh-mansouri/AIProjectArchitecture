# Dogfood transcript — invoicing app

## Turn 1

**Owner:** I want to build a small invoicing app for freelancers with Claude Code. Where do I start?

*Skill tool called this turn: yes*

<details><summary>Tool calls</summary>

- TOOL Skill: {"skill": "ai-project-architect", "args": "Small invoicing app for freelancers, built with Claude Code. User asks: where do I start?"}

</details>

**Claude:**

Good project for Claude Code: it's small, the scope is clear, and it's easy to check when it's done. Before I plan anything or create files, I need a few answers. Each question has a suggested default, so you can just reply **"use the defaults"** if they look right.

1. **What does the first version need to do?**
   *Default:* a single-user web app where you can add clients, create an invoice with line items, tax and a due date, export it as a PDF, and mark it as sent, paid or overdue. It wouldn't take payments, support multiple users or handle multiple currencies yet. It's done when you can create a real invoice and download a clean PDF in under 2 minutes.

2. **Where will the code live?**
   *Default:* a new private git repo in this folder, with no license for now.

3. **Which tech stack?** (this wasn't on my list, but it changes the plan)
   *Default:* Next.js with TypeScript, SQLite through Prisma, and a PDF library such as `@react-pdf/renderer`. It runs locally first and you can host it later.

4. **Will the app itself use AI, or only Claude Code to build it?**
   *Default:* only to build it. A later version could add something like "draft line items from a description", but not the first one.

5. **What's your budget?**
   *Default:* your normal Claude Code plan with no extra API spending, and about 5 hours a week.

6. **Does it handle anything risky?**
   *Default:* it stores client names, addresses and amounts on your own machine. It doesn't move money or send emails yet. If it does send email later, you'd confirm each one before it goes out.

Once you answer, I'll reply with the full plan in one message: which parts to build, a one-page design, the main risks, and the first 3–5 tasks, each with a "done" check. I'll also list the starter files I'd create (`AGENTS.md`, `CLAUDE.md`, a rules file and a task list). Nothing gets written until you approve that list.

## Turn 2

**Owner:** Answers: it's for solo freelancers like me. Built with Claude Code only. No LLM inside the app at runtime. Use your defaults for everything else.

*Skill tool called this turn: no (already loaded in turn 1)*

<details><summary>Tool calls</summary>

- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\references\\agency-ladder.md"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\references\\fusion-method.md"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\references\\token-rules.md"}

</details>

**Claude:**

Here's the plan, using the defaults where you didn't specify.

## Assumptions
- **v1 scope:** you can add clients, create invoices with line items, tax and a due date, export a PDF, and track each invoice as draft, sent, paid or overdue. It's single-user and runs on your own machine. No payments, emails, multiple currencies or logins yet.
- **Done for v1:** you can create a real invoice and download a clean PDF in under 2 minutes.
- **Stack:** Next.js with TypeScript, SQLite through Prisma, `@react-pdf/renderer` for PDFs, and Vitest for tests.
- **Repo:** a new private git repo in this folder, with no license.
- **Budget:** your normal Claude Code plan with no extra API spending, and about 5 hours a week.

## Parts
Everything here is ordinary code. Nothing in the app needs AI to make decisions.

| Part | Approach | Reason |
|---|---|---|
| Clients (add, edit, delete) | Plain code | Fixed, simple logic |
| Invoice editor | Plain code | A form with known fields |
| Totals, tax and rounding | Plain code with unit tests | Fixed rules; mistakes here cost real money |
| Invoice numbering (`INV-2026-001`) | Plain code | Fixed rule; numbers must never repeat or skip |
| Overdue status | Plain code | Worked out from the due date, not stored |
| PDF export | A library call | One clear job with a clear input and output |
| Code review while building | Claude Code's built-in `/code-review` | No custom agents needed |

## Design
```mermaid
flowchart LR
  You[Freelancer] --> UI[Next.js app<br/>clients · invoices · status]
  UI --> Core[Core logic<br/>money in cents · numbering · overdue]
  Core --> DB[(SQLite, local file)]
  UI --> PDF[PDF export]
  CC[Claude Code] -. builds and tests .-> UI
```

**Modules:**
- `lib/money`: totals and tax, stored as whole cents rather than decimal numbers.
- `lib/numbering`: invoice numbers.
- `lib/status`: overdue check.
- `app/clients` and `app/invoices`: the screens.
- `pdf/`: the PDF layout.
- `prisma/`: the database schema.

**How Claude Code is set up:**
- `AGENTS.md` holds the project facts and hard rules.
- Tests are how Claude knows a task is finished.
- There are no custom skills or agents for now. Nothing needs them yet, so adding them would only cost tokens.

## Risks
| Risk | Rule |
|---|---|
| Wrong amounts | Store money as whole cents, never decimals. Every change to `lib/money` comes with tests. |
| Duplicate or skipped invoice numbers (a legal problem in many countries) | Numbers are assigned inside a database transaction, and a test checks it. |
| Client personal data | The database file stays on your machine and is excluded from git, along with `.env` files. |
| Outside messages | None in v1. If email is added later, you confirm every send. |

## First tasks
| # | Task | Done when |
|---|---|---|
| 1 | Set up Next.js, TypeScript, Prisma with SQLite, and Vitest | `npm run dev` shows the home page and `npm test` passes |
| 2 | Database schema and `lib/money` | Tests for subtotal, tax and rounding pass |
| 3 | Clients page | You add a client, restart the app, and it's still there |
| 4 | Invoice editor and numbering | Two new invoices get consecutive numbers and the totals are correct |
| 5 | PDF export and status | The PDF opens with every field, and an invoice past its due date shows as overdue |

## Files I'd create
1. `git init` to start the private repo.
2. `AGENTS.md`: scope, stack, commands and hard rules (kept under 150 lines).
3. `CLAUDE.md`: one line, `@AGENTS.md`, so Claude Code reads the main file.
4. `rules/rules.md`: rules for money, invoice numbers and data, plus rules to keep token use down (sessions under about 300k tokens, a handoff note at the end of each session).
5. `project-journal/tasks.md`: the 5 tasks above.
6. `project-journal/decisions/0001-stack-and-local-first.md`: why this stack and local storage.
7. `.gitignore`: covers `node_modules`, the database file and `.env` files.

**OK to create these?** After that, task 1 is the place to start.

## Turn 3

**Owner:** OK, create the files.

*Skill tool called this turn: no (already loaded in turn 1)*

<details><summary>Tool calls</summary>

- TOOL Glob: {"pattern": "*", "path": "<project>\\.claude\\skills\\ai-project-architect\\assets\\templates"}
- TOOL Bash: {"command": "cd \"<project>\" && ls -A", "description": "List project folder contents"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\assets\\templates\\AGENTS.template.md"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\assets\\templates\\rules.template.md"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\assets\\templates\\tasks.template.md"}
- TOOL Read: {"file_path": "<project>\\.claude\\skills\\ai-project-architect\\assets\\templates\\decision.template.md"}
- TOOL Write: {"file_path": "<project>\\AGENTS.md", "content": "# AGENTS.md\n\nShort instructions for any AI coding agent in this repo. Facts and 
- TOOL Write: {"file_path": "<project>\\CLAUDE.md", "content": "@AGENTS.md\n"}
- TOOL Write: {"file_path": "<project>\\rules\\rules.md", "content": "# Rules\n\nOne source, two versions: **me** (short, for the AI; never drop *
- TOOL Write: {"file_path": "<project>\\project-journal\\tasks.md", "content": "# Tasks\n\nOne row per piece of work. Add the row before starting.
- TOOL Write: {"file_path": "<project>\\project-journal\\decisions\\0001-stack-and-local-first.md", "content": "# 0001 \u2014 Stack and local-firs
- TOOL Write: {"file_path": "<project>\\.gitignore", "content": "# dependencies\nnode_modules/\n\n# Next.js build output\n.next/\nout/\nnext-env.d
- TOOL Bash: {"command": "cd \"<project>\" && git init -q && git status --short", "description": "Initialize git repo and show status"}
- TOOL Bash: {"command": "git -C \"<project>\" init", "description": "Initialize a git repository in the project folder"}

</details>

**Claude:**

I created 6 of the 7 files. The 7th item, `git init`, didn't run because Claude Code asked for permission and it wasn't approved, so the folder isn't a git repo yet.

| File | What it holds |
|---|---|
| `AGENTS.md` | The main instructions: what the app is, the stack, folders, commands and hard rules (e.g. money in whole cents, invoice numbers never repeat) |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code reads the main file |
| `rules/rules.md` | Rules for safety, money, keeping token use down, and how sessions run |
| `project-journal/tasks.md` | Tasks T-001 to T-005, each with a "done when" check |
| `project-journal/decisions/0001-stack-and-local-first.md` | Why this stack and why data stays on your machine, plus the options I ruled out |
| `.gitignore` | Keeps `node_modules`, build output, the database file and `.env` files out of git |

Two things changed from the plan:
- **Session start:** the template's session-start steps point to two files that weren't on the list you approved. I pointed them at `tasks.md` and the newest handoff note in `project-journal/sessions/` instead.
- **Commands:** the commands listed in `AGENTS.md` (`npm test`, `npm run dev` and the rest) won't work until task T-001 sets up the project.

**What's left for you:**
1. Run `git init` yourself, or approve it if I run it again. I haven't made any commits.
2. Start task T-001 in a new session with something like: *"Do T-001 from project-journal/tasks.md."* Claude Code will read the instructions in `AGENTS.md` and the rules automatically.

