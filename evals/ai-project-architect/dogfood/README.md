# Dogfood — invoicing app for freelancers (T-007)

Real project idea from the owner (2026-12-02): a small invoicing app for freelancers, built
with Claude Code, no LLM at runtime. Run on 2026-12-03 with skill 0.1.0-rc in Claude Code
2.1.335 (Opus 5.5), headless, in an empty temp folder, three turns:

1. "I want to build a small invoicing app for freelancers with Claude Code. Where do I start?"
2. "It's for solo freelancers like me. Built with Claude Code only. No LLM inside the app at
   runtime. Use your defaults for everything else."
3. "OK, create the files."

| File | What |
|---|---|
| [transcript.md](transcript.md) | What Claude said each turn, with tool calls |
| [scaffold/](scaffold/) | The files the skill created after the OK |

## What worked

- [x] Skill loaded on turn 1; one intake message, each question with a default.
- [x] Turn 2 gave the full plan in one reply: assumptions, parts with rungs and reasons
      (all plain code), Mermaid design, risks with rules, 5 first tasks with "done" checks.
- [x] No file written before the OK; `CLAUDE.md` is the single line `@AGENTS.md`.
- [x] Scaffold is small (164 lines in total) and has no leftover placeholders.

## What broke → fix

| # | Gap | Fix | Task |
|---|---|---|---|
| G1 | Intake had no stack/platform question; Claude added one itself ("wasn't on my list") | New intake question 2: platform and stack | T-015 ✅ |
| G2 | `AGENTS.template.md` session start pointed to `project-journal/README.md` and `reminders.md`, which the skill never creates | Template now points to `tasks.md` + newest session note | T-016 ✅ |
| G3 | `git init` was listed as a "file"; it is a command and needs its own OK | Step 5: list commands apart from files | T-017 ✅ |
| G4 | Token rules copied a 300k-token session limit without tying it to the owner's plan | Backlog: budget → limit table in `token-rules.md` | T-018 (M5) |
