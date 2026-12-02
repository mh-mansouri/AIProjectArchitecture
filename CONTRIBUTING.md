# Contributing

Thanks for helping. The most useful contribution is a **real project story**: where the
agency ladder or the fusion method fit, and where it broke.

## Ways to help

| You have | Do this |
|---|---|
| A case where the method failed or confused the AI | Open an issue with the "Field report" form |
| An idea for a new skill | Open an issue with the "Skill proposal" form first; one skill per real gap |
| A wording fix or a better source | Open a pull request directly |
| A test prompt that the skill gets wrong | Add it to `evals/<skill>/cases.md` in a pull request |

## How work flows

```mermaid
flowchart LR
  I[Issue] --> T[Task row in project-journal/tasks.md] --> B[Branch] --> PR[Pull request] --> C{CI: skills, rules,<br/>links, privacy} --> R[Review] --> M[Merge] --> CL[CHANGELOG Unreleased] --> REL[Release]
```

## Where things live

| Path | What it is |
|---|---|
| `skills/<name>/SKILL.md` | The skill. Most behavior changes go here |
| `skills/<name>/references/` | Longer material the skill loads only when needed |
| `skills/<name>/assets/templates/` | Files the skill copies into a user's project |
| `evals/<name>/cases.md` | Test prompts: should / should not trigger, expected output |
| `docs/research/` | Evidence behind the method, with dated primary sources |
| `rules/rules.md` | Rules for AI sessions working on this repo |
| `project-journal/` | Roadmap, tasks, decisions, hand-offs |

## Pull request steps

1. Fork, branch from `main` (`fix/...`, `skill/...`, `docs/...`).
2. Make the change. Keep `SKILL.md` under 500 lines; move detail to `references/`.
3. Run the checks:
   ```
   python scripts/validate_skills.py
   python scripts/rules_build.py --check
   python scripts/check_private.py
   ```
4. Changed what a skill does? Update its eval cases and add a line under `[Unreleased]` in `CHANGELOG.md`.
5. Cite a primary source (with the date you checked it) for any claim.
6. Open the PR and fill in the template, including how you tested it.

## Releases (SemVer, per skill)

| Bump | When |
|---|---|
| PATCH | Wording or typo, same behavior |
| MINOR | New capability; projects set up with the old version still work |
| MAJOR | Changes what users must do, or breaks files the skill created before |

A change to a skill's `description` can change when it triggers: treat it as at least MINOR.

## Ground rules

- Plain English, tables and diagrams over long text.
- Explain the *why* of a change.
- Never commit secrets or personal data.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).

AI-written contributions are welcome; you are responsible for checking them.
