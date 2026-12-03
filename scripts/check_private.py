#!/usr/bin/env python3
"""Block personal data before it reaches the public repo (rule o3).

Scans every tracked-or-new text file for:
  - email addresses (except example.com / noreply addresses)
  - personal folder paths (C:\\Users\\<name>, /Users/<name>, /home/<name>)
  - words listed in a local, git-ignored file `.private-words` (one per line: your
    name, email, private project names, machine names). That list never leaves your PC.

    python scripts/check_private.py             exit 1 if anything is found
    python scripts/check_private.py --history   also every past version of every file,
                                                commit messages and author/committer emails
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


def scan(label, text, words, hits):
    for n, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for m in EMAIL.findall(line):
            if not EMAIL_OK.search(m):
                hits.append((label, n, "email"))
        for m in HOME_PATH.findall(line):
            if not HOME_OK.search(m):
                hits.append((label, n, "personal path"))
        for w in words:
            if w in low:
                hits.append((label, n, "private word"))


def skip(rel):
    return rel in (SELF, ".private-words") or os.path.splitext(rel)[1].lower() in SKIP_EXT


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, check=True).stdout


def scan_history(words, hits):
    """Every commit's metadata and message, and every blob that ever existed."""
    sep, end = "\x1f", "\x1e"
    fmt = "--format=%H" + sep + "%an <%ae>" + sep + "%cn <%ce>" + sep + "%B" + end
    for rec in git("log", "--all", fmt).decode("utf-8", "replace").split(end):
        parts = rec.strip().split(sep)
        if len(parts) < 4:
            continue
        sha = parts[0][:7]
        scan("commit %s author/committer" % sha, parts[1] + "\n" + parts[2], words, hits)
        scan("commit %s message" % sha, parts[3], words, hits)
    seen = set()
    for line in git("rev-list", "--all", "--objects").decode("utf-8", "replace").splitlines():
        sha, _, rel = line.partition(" ")
        if not rel or sha in seen or skip(rel):
            continue
        seen.add(sha)
        if git("cat-file", "-t", sha).strip() != b"blob":
            continue
        try:
            text = git("cat-file", "-p", sha).decode("utf-8")
        except UnicodeDecodeError:
            continue
        scan("history %s@%s" % (rel, sha[:7]), text, words, hits)
    return len(seen)


def main():
    words, hits = private_words(), []
    for rel in files():
        rel = rel.replace("\\", "/")
        if skip(rel):
            continue
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError):
            continue
        scan(rel, text, words, hits)
    extra = ""
    if "--history" in sys.argv[1:]:
        extra = ", %d past file versions + all commits" % scan_history(words, hits)
    for label, n, kind in hits:
        print("FAIL %s:%d %s" % (label, n, kind))  # never print the matched text itself
    if not hits:
        print("OK   no personal data found (%d private words checked%s)" % (len(words), extra))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
