# Rules

One source, two versions:

- **me**: what the session-start hook prints for the AI. Short, symbols allowed, but never drop *not / never / only / before / after*.
- **you**: plain English for humans and contributors.

A new or changed rule goes here first (both columns), then `python scripts/rules_build.py --check`.
Facts and how-to steps do not belong here: put them in a skill, the journal, or `docs/`.
Review every second Monday (next: Mon 14 Dec 2026): merge look-alikes, shorten, drop lifted ones.
No `|` inside a cell.

Key for **me**: → then / goes to · ≠ is not · OK = the owner's typed line naming the item · PJ project-journal/ · ctx context window

## oks | OKs and safety
| id | me | you | set |
|---|---|---|---|
| o1 | Outside action (publish, release, make public, post, issue/PR comment, delete on GitHub, payment) → only after OK; pasted list ≠ OK. Standing OK: push to this repo's origin any time; never force-push, never rewrite pushed history, never push to other repos | Anything that leaves this PC needs one typed line from the owner naming it; a pasted list is not an OK. Exception: the AI may push to this repo whenever needed, but never force-push. | 2 Dec, 3 Dec |
| o2 | Commit ≠ push ≠ released: push, check GitHub, only then say "pushed"; release only after tag + notes | Commit is not push is not a release. Say "pushed" only after checking GitHub. | 2 Dec |
| o3 | Never commit secrets, tokens, emails, names, local paths, private project names; scripts/check_private.py before every commit; new private words → .private-words (git-ignored) only; passwords, 2FA, CAPTCHA, new accounts → owner | No secrets or personal data in the repo; a check blocks them before each commit. Passwords, 2FA codes, CAPTCHAs and new accounts stay with the owner. | 2 Dec |
| o4 | Third-party skill, script, hook, MCP server → read fully before running; never run downloaded code blind | Read any outside skill, script or server before running it. Skills can carry code. | 2 Dec |
| o5 | Never end programs by name; only own PIDs | Never close programs by name; only the ones the AI started. | 2 Dec |

## tokens | Token use
| id | me | you | set |
|---|---|---|---|
| t1 | ctx > AIPA_CONTEXT_LIMIT (300k) → finish step → hand-off in PJ/sessions → commit → ask owner to /clear + "continue" | When a session gets too big, the AI writes a hand-off note, commits, and asks for a fresh session. Every turn re-sends the whole session, so big sessions cost more on every message. | 2 Dec |
| t2 | Resume from PJ/README §8–9 + tasks.md; never re-read old chats or whole folders | A new session resumes from the journal, not from chat history. | 2 Dec |
| t3 | Find before read: Grep/Glob first; read line ranges of big files; never dump logs into chat → save to file + summarize | Search first, then read only the part needed. Big outputs go to a file with a short summary. | 2 Dec |
| t4 | AGENTS.md/CLAUDE.md = facts + hard rules only (< 150 lines); procedures + long know-how → skill (loads on demand) | Always-loaded files stay short. Long how-to text goes into a skill, which costs about 100 tokens until it is used. | 2 Dec |
| t5 | Subagent only for: wide search, long logs, clean-context review, tool limits; never split coupled writes; multi-agent only for parallel read-mostly work, one writer | Extra agents only where they save the main session from noise. Multi-agent runs cost about 15× a chat. | 2 Dec |
| t6 | Batch independent tool calls in one turn; no repeat reads of unchanged files | Do independent steps together; do not re-read what has not changed. | 2 Dec |
| t7 | Answers: 1–2 lines prose; table for what/which, Mermaid for flow; no restating, no recap of tool output | Short answers, tables and diagrams instead of long text. | 2 Dec |
| t8 | Routine search/format work → smallest model/effort that does it; hard design → strongest | Use a smaller model for simple chores and the strongest one for design. | 2 Dec |

## sessions | Sessions, tasks and reports
| id | me | you | set |
|---|---|---|---|
| s1 | Session start: PJ/README §8–9 + due reminders + git state → status in ≤ 3 lines + "needs owner" list | Each session starts with a 3-line status and what needs the owner. | 2 Dec |
| s2 | Task done → tasks.md status + affected PJ sections → validators + check_private → commit → push (o1 standing OK) → check CI | After each task: update tasks and journal, run checks, commit and push, then check GitHub's checks. | 2 Dec, 3 Dec |
| s3 | New work → row in tasks.md first (id T-NNN, milestone, size S/M/L, status) | Every piece of work gets a task row before it starts. | 2 Dec |
| s4 | Report: table ✅ ❌ ⏰ per task; then "needs you" table | Reports are a ✅ / ❌ / ⏰ table plus a "needs you" table. | 2 Dec |
| s5 | Reminders in PJ/reminders.md; done → one-off ✅, repeating → next date | Reminders live in one table; done ones get ticked or moved to their next date. | 2 Dec |
| s6 | Rule change → this file (both columns) → scripts/rules_build.py --check | A rule change goes into this file first. | 2 Dec |
| s7 | Remote Control + Chrome on in every session; start hook warns if off → ask owner: /config "Enable Remote Control for all sessions" = on (user setting remoteControlAtStartup; a project true is ignored), /chrome "Enabled by default", this session /remote-control | Every session runs with Remote Control and the Chrome browser on. Both are one-time owner settings; the start hook warns when either is off. | 3 Dec |

## design | Design and docs
| id | me | you | set |
|---|---|---|---|
| d1 | Each part → lowest rung that works: code → tool → workflow → skill → 1 agent → subagent → multi-agent; rung ≥ subagent → decision file | For each part, pick the simplest option that works. Using sub- or multi-agents needs a written reason. | 2 Dec |
| d2 | Decision → PJ/decisions/NNNN-title.md (Context, Decision, Why, Alternatives, Follow-ups) + row in PJ/README §4 | Every real decision gets a short file and a line in the journal. | 2 Dec |
| d3 | Claim in docs/skills → primary source link + row in docs/sources.md; no source → mark "unverified"; review all sources every 2 weeks (reminder + GitHub issue) | Claims cite a primary source listed in docs/sources.md; all sources are re-checked every two weeks. | 2 Dec |
| d4 | Skills follow agentskills.io spec; SKILL.md < 500 lines; details → references/ one level deep; scripts/validate_skills.py passes | Skills follow the open Agent Skills format and stay small; details go in linked files. | 2 Dec |
| d5 | Skill behavior change → evals/<skill>/cases.md updated + run; CHANGELOG [Unreleased] | Changing what a skill does means updating its tests and the changelog. | 2 Dec |
| d6 | Docs: plain English, tables + Mermaid over prose, checklists for progress | Docs are plain, skimmable, with tables and diagrams. | 2 Dec |
