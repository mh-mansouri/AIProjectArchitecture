#!/usr/bin/env python3
"""Block personal data before it reaches the public repo (rule o3).

Scans every tracked-or-new text file for:
  - email addresses (except example.com / noreply addresses)
  - personal folder paths (C:\\Users\\<name>, /Users/<name>, /home/<name>)
  - words listed in a local, git-ignored file `.private-words` (one per line: your
    name, email, private project names, machine names). That list never leaves your PC.

    python scripts/check_private.py        exit 1 if anything is found
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EMAIL_OK = re.compile(r"@(example\.(com|org)|users\.noreply\.github\.com)$|^noreply@", re.I)
HOME_PATH = re.compile(r"([A-Za-z]:[\\/]+Users[\\/]+[^\\/\s<>]+|/Users/[^/\s<>]+|/home/[^/\s<>]+)", re.I)
HOME_OK = re.compile(r"<name>|<you>|\$USER|%USERNAME%", re.I)
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".skill", ".ico", ".pyc"}
SELF = os.path.relpath(os.path.abspath(__file__), ROOT).replace("\\", "/")


def files():
    try:
        out = subprocess.run(["git", "-C", ROOT, "ls-files", "-co", "--exclude-standard"],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        if out:
            return out
    except Exception:  # noqa: BLE001 - not a git repo yet: walk the folder
        pass
    found = []
    for base, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        found += [os.path.relpath(os.path.join(base, n), ROOT) for n in names]
    return found


def private_words():
    path = os.path.join(ROOT, ".private-words")
    try:
        with open(path, encoding="utf-8") as f:
            return [w.strip().lower() for w in f if w.strip() and not w.startswith("#")]
    except OSError:
        return []


def main():
    words, hits = private_words(), []
    for rel in files():
        rel = rel.replace("\\", "/")
        if rel in (SELF, ".private-words") or os.path.splitext(rel)[1].lower() in SKIP_EXT:
            continue
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                lines = f.read().splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for n, line in enumerate(lines, 1):
            low = line.lower()
            for m in EMAIL.findall(line):
                if not EMAIL_OK.search(m):
                    hits.append((rel, n, "email"))
            for m in HOME_PATH.findall(line):
                if not HOME_OK.search(m):
                    hits.append((rel, n, "personal path"))
            for w in words:
                if w in low:
                    hits.append((rel, n, "private word"))
    for rel, n, kind in hits:
        print("FAIL %s:%d %s" % (rel, n, kind))  # never print the matched text itself
    if not hits:
        print("OK   no personal data found (%d private words checked)" % len(words))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
