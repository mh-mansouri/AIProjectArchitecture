# Project Journal — AI Project Architecture

Open this file first in any new session. Sections 8 and 9 tell you where things stand.

## 1. Scope & Repo Info

| Field | Value |
|---|---|
| Name | AI Project Architecture |
| Type | Open-source Agent Skills + method docs |
| Repo | `AIProjectArchitecture` on GitHub (private now, public at M4) |
| License | MIT |
| Short-term goal | v0.1.0 of `ai-project-architect`, tested on a real project (by 2027-01-20) |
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
  M0[M0 Scaffold<br/>2 Dec] --> M1[M1 Method agreed<br/>+ evals written<br/>9 Dec] --> M2[M2 Skill v0.1-rc<br/>evals pass<br/>23 Dec] --> M3[M3 Dogfood<br/>real project + 2nd agent<br/>13 Jan] --> M4[M4 Public v0.1.0<br/>20 Jan] --> M5[M5 More skills<br/>from real gaps<br/>Feb–Mar]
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
- ⏰ Skill tests scheduled for Thu 2026-12-03 09:07 (timed run in the open session; reminder as backup).
- ⏰ First reference review: Mon 2026-12-14.

## 9. Next Steps / Open Questions

- [ ] T-004 Write eval cases (12) — 2026-12-03
- [ ] T-012 Test runner `scripts/run_evals.py` — 2026-12-03
- [ ] T-005 Run evals, record results — 2026-12-03
- Open: package as a Claude Code plugin too, or only "copy the folder"? Decide at M4 after checking current plugin docs.
