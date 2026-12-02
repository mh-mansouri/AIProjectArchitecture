#!/usr/bin/env python3
"""Validate every skills/<name>/SKILL.md against the Agent Skills spec (agentskills.io/specification).

Checked 2026-12-02 against the spec:
  - required: name (1-64, lowercase letters/digits/hyphens, no leading/trailing/double hyphen,
    equals the folder name), description (1-1024 chars)
  - optional: license, compatibility (<= 500 chars), metadata, allowed-tools
  - body: recommended < 500 lines; file links one level deep and must exist
Fields outside the spec (e.g. Claude Code extras) are warnings, not errors, because they
reduce portability to other agents.

    python scripts/validate_skills.py      exit 1 on any error
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)")


def frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    fields, key = {}, None
    for line in text[3:end].strip("\n").splitlines():
        if line[:1] in (" ", "\t") and key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            fields[key] = value.strip().strip('"').strip("'")
    return fields, text[end + 4:]


def check(folder):
    errors, warnings = [], []
    path = os.path.join(SKILLS, folder, "SKILL.md")
    if not os.path.isfile(path):
        return ["missing SKILL.md"], warnings
    with open(path, encoding="utf-8") as f:
        text = f.read()
    fields, body = frontmatter(text)
    if fields is None:
        return ["no '---' frontmatter block"], warnings
    name, desc = fields.get("name", ""), fields.get("description", "")
    if not name:
        errors.append("missing name")
    elif len(name) > 64 or not NAME.match(name):
        errors.append("name '%s': 1-64 lowercase letters, digits, single hyphens" % name)
    elif name != folder:
        errors.append("name '%s' must equal folder '%s'" % (name, folder))
    if not 1 <= len(desc) <= 1024:
        errors.append("description is %d chars (want 1-1024)" % len(desc))
    if len(fields.get("compatibility", "")) > 500:
        errors.append("compatibility over 500 chars")
    extra = set(fields) - SPEC_FIELDS
    if extra:
        warnings.append("non-spec fields (less portable): %s" % ", ".join(sorted(extra)))
    lines = body.count("\n")
    if lines > 500:
        warnings.append("body is %d lines (spec recommends < 500)" % lines)
    for target in LINK.findall(body):
        target = target.split("#")[0]
        if target and not os.path.exists(os.path.join(SKILLS, folder, target)):
            errors.append("broken link: %s" % target)
    return errors, warnings


def main():
    if not os.path.isdir(SKILLS):
        print("FAIL no skills/ folder")
        return 1
    failed = False
    for folder in sorted(os.listdir(SKILLS)):
        if not os.path.isdir(os.path.join(SKILLS, folder)):
            continue
        errors, warnings = check(folder)
        print("%s skills/%s" % ("FAIL" if errors else "OK  ", folder))
        for e in errors:
            print("  - error: %s" % e)
        for w in warnings:
            print("  - warn:  %s" % w)
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
