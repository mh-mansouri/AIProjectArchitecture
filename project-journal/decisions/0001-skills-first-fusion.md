# 0001 — Skills-first, fusion design

- **Date:** 2026-12-02
- **Status:** accepted

## Context

The project ships open-source help for building projects with AI. We had to choose what
to ship (agents, skills, a framework) and which design method to teach.

## Decision

1. Ship **Agent Skills** (agentskills.io format), starting with one: `ai-project-architect`.
2. Teach the **agency ladder**: pick the lowest rung per part (code → tool → workflow → skill → one agent → subagent → multi-agent).
3. Teach a **fusion method**: classic software design (scope, C4, ADRs, tests, SemVer) plus an AI layer (AGENTS.md, skills, hooks, evals, token budget).
4. Do **not** duplicate the existing public `project-planning-journaling` skill; hand journaling off to it when installed.

## Why

- Evidence in [docs/research/2026-12-02-skills-vs-agents.md](../../docs/research/2026-12-02-skills-vs-agents.md): multi-agent costs ~15× chat tokens and fits poorly with shared-context work; skills cost ~100 tokens until used.
- Skills are portable across agents that support the open format, so contributors are not tied to one vendor.
- Classic design still works for the deterministic parts; only estimation and agent wiring are new.

## Alternatives considered

| Option | Why not |
|---|---|
| A multi-agent framework (LangGraph/CrewAI style) | Heavy, vendor-tied, the costs the research warns about |
| A brand-new AI-only method | Throws away proven practice (tests, ADRs, SemVer) for no gain |
| One big prompt | Always loaded, costs tokens every turn, hard to contribute to |

## Follow-ups

- [ ] After M3 dogfooding: does one skill suffice, or should token rules / task flow become their own skills? (by 2027-01-13)
- [ ] Re-check sources at each monthly review (links, newer editions).
