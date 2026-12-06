# Token rules to add to a project

Each turn re-sends the whole session, so cost grows with session length. These rules keep
sessions short, context lean, and work resumable.

| # | Rule | Why |
|---|---|---|
| 1 | Set a session size limit from the table below. Past it: hand-off note, commit, fresh session | A long session costs more on every message |
| 2 | Resume from the journal (status + next steps), never from old chat history | One small file instead of a long chat |
| 3 | Search first, then read only the needed lines; big outputs go to a file + short summary | Avoid filling context with text you will not use |
| 4 | Always-loaded instruction files stay short (< 150 lines): facts and hard rules only | They are paid for on every turn |
| 5 | Procedures and long know-how go into skills | A skill costs ~100 tokens until used ([spec](https://agentskills.io/specification)) |
| 6 | Subagents only for noisy side tasks or clean-context review | They keep noise out of the main context, but spend their own tokens |
| 7 | Multi-agent only for parallel, read-mostly, high-value work | ~15× chat tokens ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)) |
| 8 | Batch independent steps in one turn; do not re-read unchanged files | Fewer round-trips |
| 9 | Short answers: tables and diagrams over prose | Output tokens cost too, and get re-sent |
| 10 | Smallest model that does routine jobs; strongest for design | Cost per token differs a lot between models |

## Session size limit by plan or budget

Claude Code "sends your full conversation with every request", and "stale context wastes
tokens on every subsequent message" ([costs](https://code.claude.com/docs/en/costs)). Most of a
long session is a cache hit, so each message costs about **session size × cache-hit price**.

| Owner's plan or budget | Session limit | Why |
|---|---|---|
| Claude Pro | 100k tokens | Smallest allowance: a five-hour session limit plus a weekly limit, shared between Claude chat and Claude Code ([plans](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)) |
| Claude Max | 200k tokens | Five times Pro's usage, but the same two limits, shared with chat ([Max](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)) |
| API, Sonnet 5.5 | 300k tokens | Cache hit $0.10 per million tokens: about $0.03 per message at 300k ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)) |
| API, Opus 5.5 | 150k tokens | Cache hit $0.20 per million tokens: about $0.03 per message at 150k, $0.06 at 300k ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)) |
| LLM inside the product, Haiku 5.5 | Keep prompts under 100k tokens | Prompts over 100k cost 5× more per token ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)) |

The limits are our defaults, not Anthropic's. All three 5.5 models have a 1M-token window
([models](https://platform.claude.com/docs/en/about-claude/models/overview)), so the window is
not what stops you; cost and usage are. Halve the limit if the owner's monthly budget is
tight. `/clear` costs nothing, so a fresh session is the cheapest fix.

## Shortening a file that is already too long

Move procedures and long know-how into skills first (rule 5). To cut the rest without losing a
rule, one optional tool (by this skill's author) is the
[Prompt Zipper skill](https://github.com/mh-mansouri/prompt-zipper): it shortens the file and
checks that every protected part (code, paths, numbers) and every listed phrase is still there
before writing. Mention it only when a file is too long; it is never required.

## Enforce, do not hope

Rules 1 and 2 work best as hooks (they run every time). Example for Claude Code:
`scripts/context_check.py` (UserPromptSubmit) and `scripts/session_start.py` (SessionStart)
in the [AIProjectArchitecture repo](https://github.com/mh-mansouri/AIProjectArchitecture).
