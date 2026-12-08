# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [SemVer](https://semver.org/).

## [Unreleased]

### Changed

- Code of Conduct now follows Contributor Covenant 3.0 (was 2.1).
- Sources reviewed 2026-12-08: all 20 still online and current; the Cognition post moved to cognition.com, links updated.
- Token rules: table from the owner's plan or budget to a session size limit, with sources (T-018, #1). Intake asks for the Claude plan; the plan reply states the session limit.
- README: plugin installs ask once to read the skill's reference files; documented a tested allow rule to skip the prompt (T-019, #2).
- Token rules: a short section on shortening an instruction file that is already too long, with the Prompt Zipper skill (same author) as an optional tool. New eval case N5: a too-long CLAUDE.md should not load this skill (T-023).
- README: an image of a real run at the top (T-022).

## [0.1.0] - 2026-12-03

### Added

- `ai-project-architect` skill: intake, agency ladder, fusion method, token rules, templates.
- Repo process: rules file, session-start and session-size hooks, project journal, validators, CI.
- Eval cases for `ai-project-architect`: 6 should-trigger, 4 should-not-trigger, 2 output-quality.
- `scripts/run_evals.py`: runs each eval case headless with Claude Code in a clean temp folder, grades with code checks plus a judge model, appends to `results.md`.
- `run_evals.py --agent copilot`: same cases in GitHub Copilot CLI (Claude still judges).
- `check_private.py --history`: scans every past file version, commit message and author email.
- `.claude-plugin/marketplace.json`: install as a Claude Code plugin from this repo.
- Dogfood run on a real project idea (invoicing app): `evals/ai-project-architect/dogfood/`.

### Changed

- `ai-project-architect` 0.1.0-rc (from eval results: 7/12 → 12/12):
  - Description triggers on "where do I start?" / "how should I structure this?" and small projects; says what it is not for.
  - Hard rules at the top: no file written before the owner's OK on the file list.
  - Intake once: new project → questions with defaults; concrete job → draft with assumptions, ≤ 3 questions. No more questions after the owner answers.
  - Fixed plan reply format (assumptions, parts, design, risks, runtime LLM eval + token budget, instruction files, first tasks, file list).
  - `CLAUDE.md` is the single line `@AGENTS.md`.
  - From the dogfood run: intake asks platform and stack; restates what the request already says and skips answered questions; commands like `git init` are listed apart from files; `AGENTS.template.md` points only to files the skill creates.
- Eval runner hides the user's own `~/.claude/CLAUDE.md` (`claudeMdExcludes`), so personal style rules can't bias results.

[Unreleased]: https://github.com/mh-mansouri/AIProjectArchitecture/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/mh-mansouri/AIProjectArchitecture/releases/tag/v0.1.0
