# Rules

One source, two versions: **me** (short, for the AI; never drop *not / never / only / before / after*)
and **you** (plain English for people). Change a rule here first. Review every second week.
No `|` inside a cell.

## oks | OKs and safety
| id | me | you | set |
|---|---|---|---|
| o1 | Outside action (push, deploy, publish, send, delete remote, pay) → only after OK naming it | Anything that leaves this machine needs the owner's typed OK naming it. | |
| o2 | Commit ≠ push ≠ deployed: check live before saying "live" | Commit is not push is not deployed. | |
| o3 | No secrets or personal data in repo | No secrets or personal data in the repo. | |

## tokens | Token use
| id | me | you | set |
|---|---|---|---|
| t1 | ctx > LIMIT → hand-off note → commit → fresh session | Big sessions get handed off to a fresh one. | |
| t2 | Resume from journal, never old chats | Resume from the journal. | |
| t3 | Search first, read only needed lines; big output → file + summary | Read only what is needed. | |
| t4 | Long know-how → skill, not AGENTS.md | Long how-to text goes into skills. | |
| t5 | Subagent only for noisy side tasks or clean review | Extra agents only where they save the main session from noise. | |

## sessions | Sessions and tasks
| id | me | you | set |
|---|---|---|---|
| s1 | Start: status ≤ 3 lines + "needs owner" list | Each session starts with a short status. | |
| s2 | Task done → tasks.md + journal → checks → commit | After each task: update tasks and journal, run checks, commit. | |
| s3 | New work → task row first | Every piece of work gets a task row first. | |
