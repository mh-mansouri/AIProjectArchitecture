# Skills vs. agents: is "build skills, not many agents" right?

- **Date checked:** 2026-12-02
- **Trigger:** the video [«دوران Agent ها هم بسر آمد! - پس چه باید کرد؟»](https://youtu.be/qu-0CBPXbsQ) ("The era of agents is over too — so what now?"), channel *Bug & Fix*, 30 Nov 2026, 12 min, Persian. Read from its auto-generated transcript.

## What the video says

1. Many agents/subagents eat the context window; the window fills up before the task is done.
2. Each agent has its own context, burns its own tokens, and does not know what the others know. Coordination falls on you and the design turns into something like microservices.
3. Agents overlap, repeat work, and it gets unclear who did what.
4. Better: **one agent with shared context and reasoning, plus many skills**. Skills fire by themselves when the task matches.
5. A rule of thumb for what to build:

| If you have… | Build |
|---|---|
| One defined operation (e.g. an API) | Tool |
| Steps in a known order | Workflow |
| Know-how (e.g. how to compute profit) | Skill |
| Truly independent contexts | (Sub)agent |
| Several things that must happen together | Multi-agent |
| None of the above | Single agent |

6. Demo: an accounting system (invoice, tax, reconciliation, compliance agents + coordinator in LangGraph) redone as one "accounting" agent with skills.
7. Caveat from the speaker: do not jump to skills blindly either; use the rule of thumb.

## Verdict, claim by claim

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Many agents cost far more tokens | ✅ Supported | Agents ~4×, multi-agent ~15× the tokens of chat ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)) |
| 2 | Separate contexts lose information; coordination is hard | ✅ Supported | "Share context" and "actions carry implicit decisions" ([Cognition, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)); shared-context and coding tasks are a poor fit for multi-agent ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)) |
| 3 | Agents overlap and repeat work | ✅ Supported | Same Cognition principle: parallel agents make conflicting choices |
| 4 | Subagents fill the main context window | ⚠️ Partly | A subagent runs in its own context and returns a summary, which *protects* the main context ([Claude Code docs](https://code.claude.com/docs/en/sub-agents)). The real issues are total token spend and many returned reports adding up |
| 5 | One agent + many skills is better | ✅ Mostly | Skills load in stages: ~100 tokens at start, body only when used ([Agent Skills spec](https://agentskills.io/specification)). Best for know-how; not a replacement for code, tools or tests |
| 6 | "We cannot call a skill; it decides itself" | ❌ Inaccurate | Users can call `/skill-name`; `disable-model-invocation` makes a skill manual-only ([Claude Code docs](https://code.claude.com/docs/en/skills)). Auto-triggering depends on a good description and can miss |
| 7 | "The era of agents is over" | ❌ Overstated | Skills run *inside* an agent. Multi-agent still wins for parallel, read-heavy, high-value work ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)); patterns where extra agents add intelligence but one agent writes now work ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)) |
| 8 | The tool/workflow/skill/agent rule of thumb | ✅ Sound | Matches "find the simplest solution; maybe no agent at all" ([Anthropic, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)) |

## What the video leaves out

| Gap | Why it matters |
|---|---|
| Plain code and tests | The cheapest, most reliable rung; many "AI" parts should be code |
| Evals | Without test prompts you cannot tell if a skill triggers or helps |
| Skill security | Skills can include scripts; third-party skills are a supply-chain risk |
| Hooks | Rules that must always run (start check, size guard) are better enforced by hooks than by prompts |
| Portability | Agent Skills is an open format used by many agents ([spec](https://agentskills.io)); write to the spec, not to one tool |

## Conclusion for this project

The core idea holds: **default to one agent + skills, and climb to subagents or multi-agent
only with a written reason**. We turn this into a 7-rung "agency ladder" (code → tool →
workflow → skill → one agent → subagent → multi-agent) and combine it with classic software
design (the "fusion method"). See
[agency-ladder.md](../../skills/ai-project-architect/references/agency-ladder.md) and
[fusion-method.md](../../skills/ai-project-architect/references/fusion-method.md).

## Portability check (2026-12-03)

Same skill folder, same 12 eval cases, no changes for either tool
([results](../../evals/ai-project-architect/results.md)):

| Agent | Where it finds the skill | Result |
|---|---|---|
| Claude Code 2.1.335 (Opus 5.5) | `.claude/skills/`, or as a plugin | 11/12 |
| GitHub Copilot CLI 1.0.119 (auto model) | `.github/skills/`, `.agents/skills/`, `.claude/skills/`, `~/.copilot/skills/` ([`copilot skill --help`](https://docs.github.com/copilot/concepts/agents/copilot-cli/about-cli-plugins)) | 12/12 |

Findings: writing to the open spec was enough; Copilot used the description to pick the
skill exactly as Claude Code did. One early probe in auto mode was routed to a small model
that answered directly without the skill; the full runs afterwards loaded it in every
trigger case. Pinned Claude models were not available on the tested Copilot plan, so only
auto mode was tested there.
