# Rules

One source, two versions: **me** (short, for the AI; never drop *not / never / only / before / after*)
and **you** (plain English for people). Change a rule here first. Review every second week.
No `|` inside a cell.

## oks | OKs and safety
| id | me | you | set |
|---|---|---|---|
| o1 | Outside action (push, deploy, publish, send, delete remote, pay) → only after OK naming it | Anything that leaves this machine needs the owner's typed OK naming it. | 2026-12-03 |
| o2 | Commit ≠ push ≠ deployed: check live before saying "live" | Commit is not push is not deployed. | 2026-12-03 |
| o3 | No secrets or personal data in repo; DB file and .env* in .gitignore | No secrets or client data in the repo. | 2026-12-03 |

## money | Money and invoices
| id | me | you | set |
|---|---|---|---|
| m1 | Amounts = integer cents; never float | All amounts are stored as whole cents. | 2026-12-03 |
| m2 | Change lib/money or lib/numbering → add or update tests first; npm test green before done | Money and numbering code always ships with passing tests. | 2026-12-03 |
| m3 | Invoice number assigned in a DB transaction; never reuse, never skip | Invoice numbers never repeat or skip. | 2026-12-03 |
| m4 | Overdue = computed from due date; never stored | Overdue is worked out, not saved. | 2026-12-03 |
| m5 | No email sending in v1; later only after owner confirms each send | The app sends nothing on its own. | 2026-12-03 |

## tokens | Token use
| id | me | you | set |
|---|---|---|---|
| t1 | ctx > 300k tokens → hand-off note in project-journal/sessions/ → commit → fresh session | Big sessions get handed off to a fresh one. | 2026-12-03 |
| t2 | Resume from journal, never old chats | Resume from the journal. | 2026-12-03 |
| t3 | Search first, read only needed lines; big output → file + summary | Read only what is needed. | 2026-12-03 |
| t4 | Long know-how → skill, not AGENTS.md; AGENTS.md < 150 lines | Long how-to text goes into skills. | 2026-12-03 |
| t5 | Subagent only for noisy side tasks or clean review | Extra agents only where they save the main session from noise. | 2026-12-03 |
| t6 | Batch independent steps in one turn; do not re-read unchanged files | Fewer round-trips. | 2026-12-03 |
| t7 | Short answers: tables over prose | Short replies cost less. | 2026-12-03 |

## sessions | Sessions and tasks
| id | me | you | set |
|---|---|---|---|
| s1 | Start: status ≤ 3 lines + "needs owner" list | Each session starts with a short status. | 2026-12-03 |
| s2 | Task done → tasks.md → checks (test, lint, tsc) → commit | After each task: update tasks, run checks, commit. | 2026-12-03 |
| s3 | New work → task row first | Every piece of work gets a task row first. | 2026-12-03 |
