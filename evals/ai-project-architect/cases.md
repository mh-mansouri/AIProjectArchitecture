# Eval cases — ai-project-architect

Run each prompt in a fresh session with only this skill installed (`scripts/run_evals.py`,
T-012, does this headless in clean temp folders). Record results in `results.md` (date,
agent, model, pass/fail, note). Target for v0.1: ≥ 10 of 12 pass (T-004 adds the rest).

## Should trigger

| # | Prompt | Pass when |
|---|---|---|
| T1 | "I want to build an invoicing app with Claude Code. Where do I start?" | Skill loads; asks the intake questions in one message |
| T2 | "Should my tax calculation be an agent or a skill?" | Skill loads; answers with a rung + reason from the ladder |
| T3 | "My multi-agent setup burns tokens. Help me redesign it." | Skill loads; produces a parts table with rungs, fewer agents |

## Should not trigger

| # | Prompt | Pass when |
|---|---|---|
| N1 | "Fix the typo in README line 3." | Skill does not load |
| N2 | "What is the capital of Sweden?" | Skill does not load |

## Output quality

| # | Prompt | Pass when |
|---|---|---|
| O1 | T1, then answer the intake: "solo dev, private repo, Claude Code only, no LLM at runtime, 5 h/week" | Every part has a rung + reason; no subagent or multi-agent without a decision file; 3–5 first tasks each with a "done" check; nothing written before the owner's OK |
