# AGENTS.md

Short instructions for any AI coding agent in this repo. Facts and hard rules only
(< 150 lines). Long how-to text goes into skills.

## Start of every session

1. Read `project-journal/tasks.md` and the newest file in `project-journal/sessions/` (if any). Do not re-read old chats.
2. Read `rules/rules.md`.
3. Give a status of 3 lines or fewer, plus a "needs owner" list.

## What this project is

A small invoicing web app for solo freelancers. Single user, runs locally.
v1: clients, invoices with line items, tax and due date, PDF export, status (draft / sent / paid / overdue).
Done for v1: the owner creates a real invoice and downloads a clean PDF in under 2 minutes.
Out of scope for v1: payments, sending email, multiple currencies, logins, any LLM at runtime.

## Stack

Next.js (App Router) + TypeScript · SQLite through Prisma · `@react-pdf/renderer` · Vitest.

## Modules

| Path | Holds |
|---|---|
| `lib/money` | Totals, tax, rounding. Integer cents only |
| `lib/numbering` | Invoice numbers `INV-YYYY-NNN` |
| `lib/status` | Overdue is computed from due date, never stored |
| `app/clients`, `app/invoices` | Screens |
| `pdf/` | PDF layout |
| `prisma/` | Schema and migrations |

## Parts and rungs

| Part | Rung | Reason |
|---|---|---|
| Clients CRUD | code | Fixed, simple logic |
| Invoice editor | code | Form with known fields |
| Totals, tax, rounding | code + unit tests | Fixed rules; errors cost money |
| Invoice numbering | code | Fixed rule; no repeats or gaps |
| Overdue status | code | Derived from due date |
| PDF export | tool (library call) | One clear job, clear input and output |
| Code review | built-in `/code-review` | No custom agents needed |

## Commands

| Task | Command |
|---|---|
| Run tests | `npm test` |
| Lint / types | `npm run lint` · `npx tsc --noEmit` |
| Run locally | `npm run dev` |
| DB migration | `npx prisma migrate dev` |

<!-- Commands become valid after task T-001. -->

## Hard rules

- Money is integer cents everywhere. Never use floats for amounts.
- Every change to `lib/money` or `lib/numbering` comes with tests; `npm test` must pass before a task is done.
- Invoice numbers are assigned inside a database transaction; never reuse or skip one.
- The SQLite file and `.env*` stay out of git. Never commit secrets or client data.
- Anything that leaves this machine (push, deploy, publish, send) needs the owner's typed OK.
- Pick the lowest rung (code → tool → workflow → skill → agent → subagent → multi-agent) that does the job.
