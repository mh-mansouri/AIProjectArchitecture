# The agency ladder

Pick the **lowest rung that does the job**. Each rung up adds cost, delay and ways to fail.

| # | Rung | Use when | Do not use when | Example (accounting app) |
|---|---|---|---|---|
| 0 | Plain code | The rule is fixed and testable | The input is free text needing judgment | VAT rounding |
| 1 | Tool / API call | One defined operation with clear inputs and outputs | Several steps need judgment between them | Fetch an exchange rate |
| 2 | Workflow (code runs the steps) | The steps and their order are known in advance | The next step depends on what was found | Monthly invoice run: pull → total → PDF → email draft |
| 3 | Skill (know-how loaded on demand) | The agent needs a method, policy or domain knowledge only sometimes | The knowledge is needed on every turn (put a short line in AGENTS.md) | "How we compute profit", "tax rules for country X" |
| 4 | One agent + skills | Open-ended work in one shared context; the steps are not known up front | — (this is the default for open work) | "Close the books for Q3" |
| 5 | Subagent | A side task would flood the main context (wide search, long logs) or needs a clean, unbiased view (review) or tighter tool limits | The side task writes to the same files or needs the main thread's history | Scan 2 years of bank logs and return a 20-line summary |
| 6 | Multi-agent | Many truly independent, high-value, read-mostly jobs in parallel; one agent does all writes | Parts depend on each other, or the task is mostly coding | Research 30 suppliers in parallel |

## Quick test, in order

```mermaid
flowchart TD
  Q0{Fixed rule?} -- yes --> R0[Code]
  Q0 -- no --> Q1{One defined operation?}
  Q1 -- yes --> R1[Tool]
  Q1 -- no --> Q2{Steps known in advance?}
  Q2 -- yes --> R2[Workflow]
  Q2 -- no --> Q3{Is it know-how the agent needs sometimes?}
  Q3 -- yes --> R3[Skill]
  Q3 -- no --> Q4{Would it flood the main context, or need a clean view?}
  Q4 -- no --> R4[One agent + skills]
  Q4 -- yes --> Q5{Many independent jobs in parallel, read-mostly?}
  Q5 -- no --> R5[Subagent]
  Q5 -- yes --> R6[Multi-agent, single writer]
```

## Why (sources checked 2026-12-02)

| Point | Source |
|---|---|
| Start with the simplest solution; maybe no agent at all. Workflows for well-defined tasks, agents when flexibility is needed | [Anthropic, Building effective agents (Dec 2024)](https://www.anthropic.com/engineering/building-effective-agents) |
| Agents use ~4× and multi-agent systems ~15× the tokens of chat; most coding tasks have fewer truly parallel parts; shared-context work is a poor fit | [Anthropic, multi-agent research system (Jun 2025)](https://www.anthropic.com/engineering/multi-agent-research-system) |
| Share full context; parallel agents make conflicting hidden decisions | [Cognition, Don't build multi-agents (Jun 2025)](https://cognition.com/blog/dont-build-multi-agents) |
| What works now: extra agents add intelligence while writes stay single-threaded (clean-context review, "smart friend") | [Cognition, Multi-agents: what's actually working (Apr 2026)](https://cognition.com/blog/multi-agents-working) |
| Skills load in stages: ~100 tokens of name + description at start, body (< 5k tokens) only when used, files only when needed | [Agent Skills specification](https://agentskills.io/specification) |
| Subagents run in their own context and return a summary; use them when a side task would flood the main conversation | [Claude Code docs: subagents](https://code.claude.com/docs/en/sub-agents) |
