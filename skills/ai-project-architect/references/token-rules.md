# Token rules to add to a project

Each turn re-sends the whole session, so cost grows with session length. These rules keep
sessions short, context lean, and work resumable.

| # | Rule | Why |
|---|---|---|
| 1 | Set a session size limit (e.g. 300k tokens). Past it: hand-off note, commit, fresh session | A long session costs more on every message |
| 2 | Resume from the journal (status + next steps), never from old chat history | One small file instead of a long chat |
| 3 | Search first, then read only the needed lines; big outputs go to a file + short summary | Avoid filling context with text you will not use |
| 4 | Always-loaded instruction files stay short (< 150 lines): facts and hard rules only | They are paid for on every turn |
| 5 | Procedures and long know-how go into skills | A skill costs ~100 tokens until used ([spec](https://agentskills.io/specification)) |
| 6 | Subagents only for noisy side tasks or clean-context review | They keep noise out of the main context, but spend their own tokens |
| 7 | Multi-agent only for parallel, read-mostly, high-value work | ~15× chat tokens ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)) |
| 8 | Batch independent steps in one turn; do not re-read unchanged files | Fewer round-trips |
| 9 | Short answers: tables and diagrams over prose | Output tokens cost too, and get re-sent |
| 10 | Smallest model that does routine jobs; strongest for design | Cost per token differs a lot between models |

## Enforce, do not hope

Rules 1 and 2 work best as hooks (they run every time). Example for Claude Code:
`scripts/context_check.py` (UserPromptSubmit) and `scripts/session_start.py` (SessionStart)
in the [AIProjectArchitecture repo](https://github.com/mh-mansouri/AIProjectArchitecture).
