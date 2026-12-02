#!/usr/bin/env python3
"""UserPromptSubmit hook: warn when the session's context passes the limit (rule t1).

Every message re-sends the whole session, so a long session costs more on every turn.
This reads the size of the last answer's context from the session file and, past the
limit, asks the AI to hand over.

Limit: env var AIPA_CONTEXT_LIMIT (tokens), default 300000.

    python scripts/context_check.py        (reads the hook's JSON on stdin)
"""
import json
import os
import sys

LIMIT = int(os.environ.get("AIPA_CONTEXT_LIMIT", "300000"))


def context_tokens(transcript_path):
    """Context size of the last assistant turn: new input + cache written + cache read."""
    last = 0
    try:
        with open(transcript_path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 2_000_000))  # the tail is enough
            for line in f.read().decode("utf-8", "ignore").splitlines():
                if '"usage"' not in line:
                    continue
                try:
                    u = json.loads(line).get("message", {}).get("usage") or {}
                except ValueError:
                    continue
                n = (u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
                     + u.get("cache_read_input_tokens", 0))
                if n:
                    last = n
    except OSError:
        pass
    return last


def main():
    try:
        hook = json.load(sys.stdin)
    except ValueError:
        return
    n = context_tokens(hook.get("transcript_path", ""))
    if n < LIMIT:
        return
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": (
            "SESSION SIZE: context is about %dk tokens (limit %dk), so every turn now costs more. "
            "Finish the current step, then hand over: write project-journal/sessions/YYYY-MM-DD-HHMM-handoff.md "
            "(Done, Open, Next step), update tasks.md, commit, and tell the owner in one line to type /clear "
            "and say 'continue'." % (n // 1000, LIMIT // 1000)),
    }}))


if __name__ == "__main__":
    main()
