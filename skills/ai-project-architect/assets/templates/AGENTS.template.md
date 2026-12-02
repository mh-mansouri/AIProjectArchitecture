# AGENTS.md

Short instructions for any AI coding agent in this repo. Facts and hard rules only
(< 150 lines). Long how-to text goes into skills.

## Start of every session

1. Read `project-journal/README.md` "Current Status" and "Next Steps". Do not re-read old chats.
2. Read `rules/rules.md`.
3. Check `project-journal/reminders.md` for anything due.

## What this project is

<!-- 2-3 lines: what, for whom, what "done" means for v1 -->

## Parts and rungs

| Part | Rung | Reason |
|---|---|---|
| <!-- e.g. invoice totals --> | <!-- code --> | <!-- fixed rule --> |

## Commands

| Task | Command |
|---|---|
| Run tests | <!-- e.g. pytest --> |
| Lint | <!-- --> |
| Run locally | <!-- --> |

## Hard rules

- Anything that leaves this machine (push, deploy, publish, send) needs the owner's typed OK.
- Never commit secrets or personal data.
- Pick the lowest rung (code → tool → workflow → skill → agent → subagent → multi-agent) that does the job.
