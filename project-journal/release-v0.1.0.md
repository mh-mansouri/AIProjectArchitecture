# Release v0.1.0 — prep note (T-009)

Everything below is ready except the owner's OK. Go public + release run only after the
owner types an OK that names them (rule o1).

## Checklist

- [x] History privacy scan clean: `python scripts/check_private.py --history` (T-013)
- [x] Commit emails are GitHub noreply addresses only
- [x] Evals recorded in [results.md](../evals/ai-project-architect/results.md) (Claude Code + Copilot CLI)
- [x] Dogfood run on a real idea, gaps fixed: [dogfood/](../evals/ai-project-architect/dogfood/README.md)
- [x] README: status, "Try it", install for Claude Code (plugin or copy), Copilot CLI, others
- [x] `.claude-plugin/marketplace.json` passes `claude plugin validate ./`
- [x] LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue + PR templates, CI
- [x] Owner's OK: "OK public + release v0.1.0" (2026-12-03)
- [x] Released 2026-12-03: https://github.com/mh-mansouri/AIProjectArchitecture/releases/tag/v0.1.0

## Repo settings

| Setting | Value |
|---|---|
| Description | Agent Skills that help you plan and build projects with AI coding agents: the simplest option per part, fewer agents, fewer tokens. |
| Topics | `agent-skills`, `claude-code`, `claude-skills`, `github-copilot`, `ai-agents`, `llm`, `software-architecture`, `token-optimization` |
| After public | Settings → Security → turn on **private vulnerability reporting** (SECURITY.md points to it) |

## Commands (T-010, after the OK)

```bash
gh repo edit --description "Agent Skills that help you plan and build projects with AI coding agents: the simplest option per part, fewer agents, fewer tokens." \
  --add-topic agent-skills,claude-code,claude-skills,github-copilot,ai-agents,llm,software-architecture,token-optimization
gh repo edit --visibility public --accept-visibility-change-consequences
gh api -X PUT repos/{owner}/{repo}/private-vulnerability-reporting
# CHANGELOG: rename [Unreleased] to [0.1.0] - <date>; skill metadata.version 0.1.0; commit + push
git tag -a v0.1.0 -m "v0.1.0" && git push origin v0.1.0
python -m zipfile -c ai-project-architect-0.1.0.zip skills/ai-project-architect
gh release create v0.1.0 ai-project-architect-0.1.0.zip --title "v0.1.0" --notes-file project-journal/release-v0.1.0-notes.md
```

## Release notes

Saved apart in [release-v0.1.0-notes.md](release-v0.1.0-notes.md) so `gh release` can use the file as is.
