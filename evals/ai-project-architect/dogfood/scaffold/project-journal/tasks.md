# Tasks

One row per piece of work. Add the row before starting. Keep "done" rows for the current
milestone only; move older ones under the archive.

Status: `todo` · `doing` · `review` · `done` · `dropped` · Size: S (< 1 session) · M (1–3) · L (split it)

Milestone M1 = v1: create a real invoice and download a clean PDF in under 2 minutes.

| id | task | milestone | size | owner | status | due | done when |
|---|---|---|---|---|---|---|---|
| T-001 | Scaffold Next.js + TypeScript + Prisma (SQLite) + Vitest | M1 | S | AI | todo | | `npm run dev` shows the home page and `npm test` passes |
| T-002 | Add Prisma schema (Client, Invoice, LineItem) and `lib/money` | M1 | S | AI | todo | | Tests for subtotal, tax and rounding (integer cents) pass |
| T-003 | Build clients page (add, edit, delete) | M1 | S | AI | todo | | A client added, app restarted, client still there |
| T-004 | Build invoice editor and `lib/numbering` | M1 | M | AI | todo | | Two new invoices get consecutive numbers; totals match T-002 tests |
| T-005 | Add PDF export and `lib/status` | M1 | M | AI | todo | | PDF opens with every field; invoice past due date shows overdue |

<details><summary>Archive</summary>

| id | task | milestone | finished |
|---|---|---|---|

</details>
