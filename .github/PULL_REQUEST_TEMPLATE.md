## What and why

<!-- One or two lines. Link the issue: Fixes #123 -->

## How I tested it

<!-- e.g. ran the skill on a real project in Claude Code / Codex; eval cases that pass -->

## Checklist

- [ ] `python scripts/validate_skills.py` passes
- [ ] `python scripts/check_private.py` passes (no secrets or personal data)
- [ ] If a skill's behavior or `description` changed: eval cases updated and run
- [ ] If a skill changed: line added under `[Unreleased]` in `CHANGELOG.md`
- [ ] New claims cite a primary source with the date checked
- [ ] `SKILL.md` still under 500 lines; detail moved to `references/`
