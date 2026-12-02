# Security

Skills can include scripts that an AI agent runs on your machine. Treat every skill,
including ours, as code: read it before installing.

## Report a problem

Use GitHub's **private vulnerability reporting** (Security tab → "Report a vulnerability").
Do not open a public issue for security problems. We aim to answer within 7 days.

## What we check in every pull request

| Check | How |
|---|---|
| No secrets or personal data | `scripts/check_private.py` in CI |
| Skill format valid | `scripts/validate_skills.py` in CI |
| Scripts in skills | Reviewed by a maintainer by hand: no network calls or file deletion unless the skill says so up front |
