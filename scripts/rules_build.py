#!/usr/bin/env python3
"""Check rules/rules.md and print the AI's compact version.

    python scripts/rules_build.py           print the compact "me" version
    python scripts/rules_build.py --check   validate only (exit 1 on problems)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "rules", "rules.md")


class RuleError(ValueError):
    pass


def parse(path=SRC):
    """[(section_id, title, [(id, me, you, set), ...]), ...]"""
    sections, seen = [], set()
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for n, line in enumerate(lines, 1):
        m = re.match(r"^## (\w+) \| (.+)$", line)
        if m:
            sections.append((m.group(1), m.group(2).strip(), []))
            continue
        if not sections or not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[:2] == ["id", "me"]:
            continue
        if len(cells) != 4:
            raise RuleError("rules.md line %d: %d cells, want 4 (id | me | you | set); a stray | ?" % (n, len(cells)))
        rid, me, you, when = cells
        if not rid or not me or not you:
            raise RuleError("rules.md line %d: id, me and you must not be empty" % n)
        if rid in seen:
            raise RuleError("rules.md line %d: id %s used twice" % (n, rid))
        seen.add(rid)
        sections[-1][2].append((rid, me, you, when))
    if not seen:
        raise RuleError("rules.md: no rules found")
    return sections


def key_line(path=SRC):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"Key for \*\*me\*\*: (.+?)\n\n", text, re.S)
    return " ".join(m.group(1).split()) if m else ""


def compact(path=SRC):
    """The AI's version: one line per rule, grouped by section."""
    sections = parse(path)
    n = sum(len(r) for _, _, r in sections)
    out = ["Rules (%d, source rules/rules.md; a rule change goes there first, both columns). Key: %s"
           % (n, key_line(path))]
    for _, title, rows in sections:
        out.append("[%s]" % title)
        out += ["%s %s" % (rid, me) for rid, me, _, _ in rows]
    return "\n".join(out)


def main(argv):
    try:
        text = compact()
    except (RuleError, OSError) as e:
        print("FAIL %s" % e)
        return 1
    if "--check" in argv:
        print("OK   rules/rules.md (%d rules)" % (text.count("\n") - len(parse())))
        return 0
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
