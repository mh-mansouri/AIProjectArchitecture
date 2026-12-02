# AGENTS.md

Instructions for any AI coding agent working in this repo. Keep this file short:
long how-to material belongs in a skill (`skills/`) so it loads only when needed.

## Start of every session

1. Read [`project-journal/README.md`](project-journal/README.md) sections 8 (Current Status) and 9 (Next Steps). Do not re-read old chat history.
2. Read [`rules/rules.md`](rules/rules.md) (Claude Code gets it automatically from the start hook).
3. Check [`project-journal/reminders.md`](project-journal/reminders.md) for anything due.

## What this repo is

Open-source Agent Skills that help people build projects with AI. The product is in
`skills/`. Everything else (journal, rules, scripts, CI) is how we build it.

## Where things go

| Kind | Path |
|---|---|
| Tasks and their status | `project-journal/tasks.md` |
| Decisions (why we chose X) | `project-journal/decisions/NNNN-title.md` |
| Session hand-offs | `project-journal/sessions/YYYY-MM-DD-HHMM-handoff.md` |
| Research with sources | `docs/research/YYYY-MM-DD-topic.md` |
| Skill source | `skills/<skill-name>/SKILL.md` (+ `references/`, `scripts/`, `assets/`) |
| Skill tests | `evals/<skill-name>/cases.md` |

## Checks before you say "done"

```
python scripts/validate_skills.py
python scripts/rules_build.py --check
python scripts/check_private.py
```

## Hard rules (full list in rules/rules.md)

- Anything that leaves this PC (publish, post, release, delete on GitHub) needs the owner's typed OK naming it. Pushing to this repo is pre-approved; force-push never.
- Commit is not push; push is not released.
- Never commit secrets or personal data.
- Read any third-party skill or script fully before running it.
- Pick the lowest rung (code → tool → workflow → skill → agent → subagent → multi-agent) that does the job.
