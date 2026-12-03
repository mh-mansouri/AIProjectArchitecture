# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [SemVer](https://semver.org/).

## [Unreleased]

### Added

- `ai-project-architect` skill (draft): intake, agency ladder, fusion method, token rules, templates.
- Repo process: rules file, session-start and session-size hooks, project journal, validators, CI.
- Eval cases for `ai-project-architect`: 6 should-trigger, 4 should-not-trigger, 2 output-quality.
- `scripts/run_evals.py`: runs each eval case headless with Claude Code in a clean temp folder, grades with code checks plus a judge model, appends to `results.md`.
