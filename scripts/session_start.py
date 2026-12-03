#!/usr/bin/env python3
"""SessionStart hook: put the compact rules, git state and due reminders in the AI's context.

Standard library only.
It must never block a session start: every failure is reported, not raised.

    python scripts/session_start.py        (reads the hook's JSON on stdin)
"""
import datetime
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REMINDERS = os.path.join(ROOT, "project-journal", "reminders.md")


def rules_text():
    try:
        import rules_build
        return rules_build.compact()
    except Exception as e:  # noqa: BLE001 - never block the start
        return "RULES FILE BROKEN (%s): read rules/rules.md yourself and fix it." % e


def git(*args, timeout=20):
    try:
        r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True,
                           timeout=timeout, encoding="utf-8", errors="replace")
        return r.returncode, r.stdout.strip()
    except Exception as e:  # noqa: BLE001 - no git, no network: report it
        return 1, str(e)


def git_state():
    if git("rev-parse", "--is-inside-work-tree")[0]:
        return "not a git repo"
    _, branch = git("branch", "--show-current")
    _, dirty = git("status", "--porcelain")
    n = len([line for line in dirty.splitlines() if line.strip()])
    if git("rev-parse", "--abbrev-ref", "@{upstream}")[0]:
        return "%s (no upstream yet), %d changed file%s" % (branch or "?", n, "s"[:n != 1])
    fetched = "" if git("fetch", "--quiet")[0] == 0 else " (fetch failed, offline?)"
    _, counts = git("rev-list", "--left-right", "--count", "HEAD...@{upstream}")
    ahead, behind = (counts.split() + ["?", "?"])[:2] if counts[:1].isdigit() else ("?", "?")
    return "%s: %s ahead, %s behind, %d changed file%s%s" % (branch or "?", ahead, behind, n, "s"[:n != 1], fetched)


def due_reminders(today):
    """Rows of reminders.md (| due | task | repeat | status |) that are due and not done."""
    out = []
    try:
        with open(REMINDERS, encoding="utf-8") as f:
            for line in f:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) < 4 or not re.match(r"\d{4}-\d{2}-\d{2}$", cells[0]):
                    continue
                due = datetime.date.fromisoformat(cells[0])
                if due <= today and "✅" not in cells[3] and cells[3].lower() != "done":
                    out.append("%s %s (%s)" % (cells[0], cells[1], cells[2]))
    except OSError:
        pass
    return out


def _json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def features_off():
    """Rule s7: Remote Control and Chrome are on by default.

    Remote Control: remoteControlAtStartup in the user's ~/.claude/settings.json (a project true is
    ignored, a project false wins). Chrome: claudeInChromeDefaultEnabled in ~/.claude.json.
    """
    home = os.path.expanduser("~")
    user = _json(os.path.join(home, ".claude", "settings.json")) or {}
    project_false = any((_json(os.path.join(ROOT, ".claude", n)) or {}).get("remoteControlAtStartup") is False
                        for n in ("settings.json", "settings.local.json"))
    off = []
    if user.get("remoteControlAtStartup") is not True or project_false:
        off.append('Remote Control (owner: /config -> "Enable Remote Control for all sessions" = on; this session: /remote-control)')
    if not (_json(os.path.join(home, ".claude.json")) or {}).get("claudeInChromeDefaultEnabled"):
        off.append('Chrome (owner: /chrome -> "Enabled by default")')
    return off


def main():
    try:
        json.load(sys.stdin)
    except Exception:  # noqa: BLE001
        pass
    today = datetime.date.today()
    state = git_state()
    due = due_reminders(today)
    off = features_off()
    lines = [rules_text(), "",
             "Today %s. Git: %s." % (today.isoformat(), state),
             "Due reminders: %s." % ("; ".join(due) if due else "none"),
             "Off by default (rule s7, ask the owner): %s." % ("; ".join(off) if off else "none"),
             "Resume from project-journal/README.md sections 8-9 and project-journal/tasks.md (rule t2)."]
    msg = "Start check: git %s; %d due reminder%s." % (state, len(due), "s"[:len(due) != 1])
    if off:
        msg += " Turn on: %s." % "; ".join(off)
    print(json.dumps({"systemMessage": msg,
                      "hookSpecificOutput": {"hookEventName": "SessionStart",
                                             "additionalContext": "\n".join(lines)}}))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # noqa: BLE001 - never block a session start
        print(json.dumps({"systemMessage": "Start check failed: %s" % e}))
