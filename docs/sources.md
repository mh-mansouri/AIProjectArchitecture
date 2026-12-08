# Sources

Every outside source the skills and docs rely on. Reviewed **every two weeks**
(`.github/workflows/reference-review.yml` opens an issue; `project-journal/reminders.md`
brings it up at session start). Link liveness is checked weekly by `links.yml`.

**Review steps, per row:** still online? still current (no newer edition or post that
replaces it)? still reputable (cited or adopted elsewhere)? Then set "checked" to today.
If something changed: update the files in "used in", add a CHANGELOG line, and note it in
the "change" column.

| # | Source | Backs | Used in | Checked | Change |
|---|---|---|---|---|---|
| 1 | [Anthropic — Building effective agents (Dec 2024)](https://www.anthropic.com/engineering/building-effective-agents) | Simplest solution first; workflows vs agents | agency-ladder, research doc | 2026-12-08 | Still holds; a banner says tooling changed since 2024 (claims unaffected) |
| 2 | [Anthropic — Multi-agent research system (Jun 2025)](https://www.anthropic.com/engineering/multi-agent-research-system) | ~4× / ~15× token use; coding and shared context are a poor fit | agency-ladder, token-rules, research doc | 2026-12-08 | Still holds (verbatim 4×, 15×, coding caveat) |
| 3 | [Anthropic — Equipping agents with Agent Skills (Oct 2025)](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | Progressive disclosure | research doc | 2026-12-08 | Still holds |
| 4 | [Agent Skills specification](https://agentskills.io/specification) | SKILL.md format, limits, ~100-token metadata | validate_skills.py, agency-ladder, token-rules | 2026-12-08 | Still holds; `name` must also match the folder (validate_skills.py already checks) |
| 5 | [Cognition — Don't build multi-agents (Jun 2025)](https://cognition.com/blog/dont-build-multi-agents) | Share context; hidden conflicting decisions | agency-ladder, research doc | 2026-12-08 | 2026-12-08: domain moved to cognition.com (301); links updated. Narrowed by row 6, still holds for parallel writers |
| 6 | [Cognition — Multi-agents: what's actually working (Apr 2026)](https://cognition.com/blog/multi-agents-working) | Single writer, extra agents add intelligence | agency-ladder, research doc | 2026-12-08 | Still holds; newest relevant post |
| 7 | [Claude Code docs — Skills](https://code.claude.com/docs/en/skills) | `/skill-name`, `disable-model-invocation`, project skill folder | research doc, README | 2026-12-08 | Still holds |
| 8 | [Claude Code docs — Subagents](https://code.claude.com/docs/en/sub-agents) | Own context, summary returns, when to use | agency-ladder, research doc | 2026-12-08 | Still holds; Task tool renamed Agent (old name still works) |
| 9 | [Bug & Fix — video, 30 Nov 2026](https://youtu.be/qu-0CBPXbsQ) | The claims we evaluated | research doc | 2026-12-08 | Still online |
| 10 | [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) | Changelog format | CHANGELOG | 2026-12-08 | Still latest |
| 11 | [Semantic Versioning](https://semver.org/) | Version bumps | CONTRIBUTING, CHANGELOG | 2026-12-08 | Still 2.0.0 |
| 12 | [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/) | Code of conduct | CODE_OF_CONDUCT | 2026-12-08 | Version 3.0 exists; 2.1 still valid. Kept 2.1 (owner may switch) |
| 13 | [Claude Code: plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) | `.claude-plugin/marketplace.json` format, install commands | README, `.claude-plugin/marketplace.json` | 2026-12-08 | Still holds; `/plugin install` now opens the plugin panel first (one more click); shell form `claude plugin install` also documented |
| 14 | [GitHub Copilot CLI: about plugins](https://docs.github.com/copilot/concepts/agents/copilot-cli/about-cli-plugins) + `copilot skill --help` (v1.0.119) | Copilot reads skills from `.github/skills/`, `.claude/skills/`, `~/.copilot/skills/` | README, research doc | 2026-12-08 | `copilot skill --help` (1.0.119, re-run 2026-12-08) also lists `.agents/skills/` and `~/.agents/skills/`; our 3 paths still valid |
| 15 | [Claude Code: manage costs](https://code.claude.com/docs/en/costs) | Full conversation sent with every request; `/clear` is free | `references/token-rules.md` | 2026-12-08 | Still holds |
| 16 | [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing) | Cache-hit prices (Opus 5.5 $0.20, Sonnet 5.5 $0.10 per MTok); Haiku 5.5 over-100k prices | `references/token-rules.md` | 2026-12-08 | Still holds; newer Fable 5.2 has the same $0.20 cache hit as Opus 5.5 |
| 17 | [Claude models overview](https://platform.claude.com/docs/en/about-claude/models/overview) | 1M-token context window for the 5.5 models | `references/token-rules.md` | 2026-12-08 | Still holds; Fable 5.2 also 1M |
| 18 | [Claude Code with Pro or Max](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan) + [Max plan](https://support.claude.com/en/articles/11049741-what-is-the-max-plan) | Five-hour and weekly limits, shared with chat; Max = 5× Pro | `references/token-rules.md` | 2026-12-08 | Still holds; the old Max 20× tier is now Ultra (not cited) |
| 19 | [Claude Code permissions](https://code.claude.com/docs/en/permissions) + [skills](https://code.claude.com/docs/en/skills) | `Read(~/…)` rule form (also tested); `allowed-tools` lasts one turn | README, decision 0002 | 2026-12-08 | Still holds (`~/` and `**` documented; our rule tested) |
| 20 | [Prompt Zipper skill (same author)](https://github.com/mh-mansouri/prompt-zipper) | Optional tool: shortens an instruction file and checks protected parts and listed phrases are kept | token-rules | 2026-12-08 | Added 2026-12-06 (T-023); Still online |

New source? Add a row here in the same pull request that cites it.
