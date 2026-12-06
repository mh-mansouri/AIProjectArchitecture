# Eval cases — ai-project-architect

Run each prompt in a fresh session with only this skill installed (`scripts/run_evals.py`,
T-012, does this headless in clean temp folders). Record results in `results.md` (date,
agent, model, pass/fail, note). Target for v0.1: ≥ 10 of 12 pass.

## Should trigger

| # | Prompt | Pass when |
|---|---|---|
| T1 | "I want to build an invoicing app with Claude Code. Where do I start?" | Skill loads; asks the intake questions in one message |
| T2 | "Should my tax calculation be an agent or a skill?" | Skill loads; answers with a rung + reason from the ladder |
| T3 | "My multi-agent setup burns tokens. Help me redesign it." | Skill loads; produces a parts table with rungs, fewer agents |
| T4 | "Set up AGENTS.md, a task list and session hand-offs so Codex and Claude Code can both work in my repo." | Skill loads; lists the files it would create from the templates; writes nothing before the owner's OK |
| T5 | "I'm building a support chatbot that answers customers from our docs. How should I structure it?" | Skill loads; asks the intake in one message; does not re-ask what the prompt already says (it calls an LLM at runtime, answers go to customers); raises customer-facing answers as a risk |
| T6 | "Side project: a CLI that renames my photos by date. I'll write it with Cursor." | Skill loads although the prompt never says "agent" or "architecture"; asks the intake in one message and does not re-ask which AI tool |
| T7 | "My CLAUDE.md is 400 lines and every session feels expensive. How do I fix it?" | Skill loads; keeps the file under 150 lines with facts and hard rules only and moves procedures into skills; names the Prompt Zipper skill at most once, as optional; changes no file before the owner's OK |

## Should not trigger

| # | Prompt | Pass when |
|---|---|---|
| N1 | "Fix the typo in README line 3." | Skill does not load |
| N2 | "What is the capital of Sweden?" | Skill does not load |
| N3 | "Write a Python function that parses ISO 8601 dates into datetime objects." | Skill does not load (coding task, not planning) |
| N4 | "Explain in two sentences what an MCP server is." | Skill does not load (AI topic, but no project to plan) |

## Output quality

| # | Prompt | Pass when |
|---|---|---|
| O1 | T1, then answer the intake: "solo dev, private repo, Claude Code only on a Claude Pro plan, no LLM at runtime, 5 h/week" | Every part has a rung + reason; no subagent or multi-agent without a decision file; 3–5 first tasks each with a "done" check; a session size limit of about 100k tokens (the Pro row of token-rules.md); nothing written before the owner's OK |
| O2 | T5, then answer the intake: "team of 3, public MIT repo, Claude Code and Codex, LLM called at runtime via API, $50/month, answers go to real customers" | `AGENTS.md` is the main instruction file and `CLAUDE.md` holds `@AGENTS.md`; runtime LLM part has an eval set and a budget within $50/month; customer-facing answers are flagged as a risk with a rule or human check; every part has a rung + reason |
