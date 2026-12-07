# Project Journal — AI Project Architecture

Open this file first in any new session. Sections 8 and 9 tell you where things stand.

## 1. Scope & Repo Info

| Field | Value |
|---|---|
| Name | AI Project Architecture |
| Type | Open-source Agent Skills + method docs |
| Repo | `AIProjectArchitecture` on GitHub (private now, public at M4) |
| License | MIT |
| Short-term goal | v0.1.0 of `ai-project-architect`, tested on a real project (by Sun 2026-12-06; owner moved it up on 2026-12-02) |
| Long-term goal | A small, community-maintained set of skills for building projects with AI across agents |
| Product path | Stays open-source |
| Dev style | Hybrid: milestone plan, iterate inside each milestone |
| Review cadence | Weekly tasks review; rules and [sources](../docs/sources.md) every 2nd Monday ([reminders](reminders.md)) |
| Standing OKs | Local commits after each task (2026-12-02); push to this repo whenever needed, never force-push (2026-12-03). Releases, going public, issue comments still need a typed OK |

## 2. Overview

Help people build with AI without agent sprawl or wasted tokens: pick the simplest rung per
part, mix classic design with an AI layer, and keep work resumable across sessions.

## 3. Roadmap / Milestones

```mermaid
flowchart LR
  M0[M0 Scaffold<br/>Wed 2 Dec] --> M1[M1 Method agreed<br/>+ evals written<br/>Thu 3 Dec] --> M2[M2 Skill v0.1-rc<br/>evals pass<br/>Thu 3 Dec] --> M3[M3 Dogfood<br/>real project + Copilot CLI<br/>Fri 4 Dec] --> M4[M4 Public v0.1.0<br/>Sat 5 – Sun 6 Dec] --> M5[M5 More skills<br/>from real gaps<br/>backlog]
```

- [x] **M0 Scaffold** — rules, hooks, journal, skill draft, CI, templates, reference review (T-001, T-002, T-011)
- [ ] **M1 Method agreed** — ~~owner reviews research + ladder (T-003)~~ ✅; eval cases written (T-004)
- [ ] **M2 Skill v0.1-rc** — evals run and ≥ 10/12 pass; wording fixed (T-005, T-006)
- [ ] **M3 Dogfood** — one real project planned with the skill; tested in one non-Claude agent (T-007, T-008)
- [ ] **M4 Public v0.1.0** — repo public, release, install guide (T-009, T-010)
- [ ] **M5 More skills** — only where dogfooding showed a gap (candidates: token budget, task flow, clean-context review); translations

## 4. Key Decisions Log

| # | Decision | Reasoning | Date |
|---|---|---|---|
| [0001](decisions/0001-skills-first-fusion.md) | Ship Agent Skills; agency ladder; fusion design; reuse `project-planning-journaling` | Multi-agent ~15× tokens; skills ~100 tokens until used; classic design still works. Owner agreed with the research doc | 2026-12-02 |
| — | Review all sources every 2 weeks ([docs/sources.md](../docs/sources.md)) | Agent tooling changes fast; claims go stale. GitHub issue works without a session; reminder brings it into the next session | 2026-12-02 |
| [0002](decisions/0002-install-paths.md) | Install by copying the folder or as a Claude Code plugin (one `marketplace.json`, source `./`) | One file, no duplicate skill; validator passes; Copilot reads the plain folder | 2026-12-03 |

## 5. Architecture

```mermaid
flowchart TD
  U[Developer + AI agent] -->|asks to plan a project| S[ai-project-architect<br/>SKILL.md]
  S -->|loads only when needed| R1[references/agency-ladder.md]
  S --> R2[references/fusion-method.md]
  S --> R3[references/token-rules.md]
  S -->|copies| T[assets/templates/*]
  S -.->|if installed| PJ[project-planning-journaling skill]
  T --> P[User's project:<br/>AGENTS.md, rules, tasks, decisions, hand-offs]
```

| Layer in this repo | Files |
|---|---|
| Product | `skills/` |
| Tests | `evals/` |
| How we work | `AGENTS.md`, `CLAUDE.md`, `rules/rules.md`, `project-journal/` |
| Enforcement | `.claude/settings.json` hooks, `scripts/*.py`, `.github/workflows/` |

## 6. Code Changes

| Date | What | Files |
|---|---|---|
| 2026-12-02 | Initial scaffold | whole repo |

## 7. Git History

| Date | Commit | Message | Pushed |
|---|---|---|---|
| 2026-12-02 | first commit (see `git log`) | Scaffold: rules, hooks, journal, skill draft, CI, reference review | ✅ |

## 8. Current Status

- ✅ M0 done: scaffold pushed to GitHub (private); checks pass.
- ✅ Owner agreed with the research doc and the agency ladder.
- ✅ M1–M2 done 2026-12-03: 12 eval cases, headless runner (`scripts/run_evals.py`), skill 0.1.0-rc passes 12/12 (first clean run 7/12).
- ✅ M3–M4 prep done 2026-12-03: dogfood (3 gaps fixed, 1 in backlog), Copilot CLI 12/12, Claude Code 11/12, history scan clean, plugin marketplace, release prep note.
- ✅ **v0.1.0 released 2026-12-03**, repo public: [release](https://github.com/mh-mansouri/AIProjectArchitecture/releases/tag/v0.1.0).
- ⏰ Claude plugin directory (T-024): AI Project Architect + Data Broker Removal scans passed, publishing requested 2026-12-07, waiting for an Anthropic reviewer. Prompt Zipper skipped (owner's decision).
- ⏰ First reference review: Mon 2026-12-14.

## 9. Next Steps / Open Questions

| When | Tasks |
|---|---|
| ~~Thu 3 Dec 09:07~~ | ✅ T-004, T-012, T-005 done early (06:50) |
| ~~Thu 3 Dec 14:13~~ | ✅ T-006 done early: 12/12 pass |
| ~~Fri–Sat~~ | ✅ T-007, T-008, T-013, T-009, T-014 done early (2026-12-03) |
| ~~After owner's OK~~ | ✅ T-010: public + v0.1.0 released (2026-12-03) |
| ~~M5~~ | ✅ T-018 budget → session-limit table, T-019 plugin install check + README rule (2026-12-03) |
| 2026-12-16 | Owner: awesome-claude-code web form; check PR #904, issues #2533, #1201 (T-020) |
- ✅ Decided: both, see [0002](decisions/0002-install-paths.md).
