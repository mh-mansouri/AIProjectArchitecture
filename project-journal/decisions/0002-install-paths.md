# 0002 — Install paths: copy the folder + Claude Code plugin marketplace

Date: 2026-12-03 · Status: accepted (open question from M4)

## Context

Users need an easy way to install `ai-project-architect`. Options were "copy the folder"
only, or also packaging it as a Claude Code plugin.

## Decision

Offer both. Keep `skills/ai-project-architect/` as the single source, and add one file,
`.claude-plugin/marketplace.json`, with a plugin whose source is the repo root (`./`). No
`plugin.json` and no copy of the skill.

## Why

- One extra file, no duplicate content: Claude Code scans `skills/` by default and the
  marketplace entry acts as the manifest ([plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)).
- `claude plugin validate ./` passes; a live test loaded the skill from the plugin folder.
- Copying the folder still works for every agent that reads Agent Skills, including
  GitHub Copilot CLI (`.github/skills/`, `.claude/skills/`, `~/.copilot/skills/`).

## Alternatives

| Option | Why not |
|---|---|
| Copy the folder only | Two-command install is much easier for Claude Code users |
| Separate plugin folder with its own `plugin.json` | Duplicates the skill; two places to keep in sync |
| Copilot plugin package | Copilot already reads the plain skill folder; revisit if users ask |

## Follow-ups

- Plugin skill name is `ai-project-architecture:ai-project-architect`; fine, since the model
  picks it by description.
- T-019 (2026-12-03, Claude Code 2.1.335): installed from GitHub with
  `claude plugin marketplace add` + `claude plugin install` (project scope, temp folder).
  The skill loaded, but reading `references/*.md` under `~/.claude/plugins/cache/...` needed
  permission (denied headless; a prompt in an interactive session). The answer was still
  right without them. With `Read(~/.claude/plugins/cache/ai-project-architecture/**)` in
  `permissions.allow` the read worked with no prompt. The docs give no prompt-free way:
  `allowed-tools` lasts one turn and shows only Bash rules
  ([skills](https://code.claude.com/docs/en/skills)). Fix: a README note with that rule.
  Test install removed afterwards.
