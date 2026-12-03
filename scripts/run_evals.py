#!/usr/bin/env python3
"""Run a skill's eval cases headless with Claude Code, each in a clean temp folder.

Reads evals/<skill>/cases.md (tables "Should trigger", "Should not trigger", "Output quality"),
copies only skills/<skill>/ into <temp>/.claude/skills/, runs `claude -p` there and prints
pass/fail per case. Appends a results table to evals/<skill>/results.md. Raw transcripts go
to evals/<skill>/runs/<stamp>/ (git-ignored: they hold local paths).

How a case is judged:
  Should not trigger  pass = skill did not load (code check only)
  Should trigger      pass = skill loaded AND a judge model agrees with "Pass when"
  Output quality      two turns (base prompt, then the follow-up); judge checks "Pass when"

Clean setup: `--setting-sources project` (no user skills, plugins or settings),
`claudeMdExcludes` (no user CLAUDE.md), `--strict-mcp-config` (no MCP servers), `--no-session-persistence` where possible. Uses your
normal Claude Code login. Two-turn cases need a saved session; its folder is deleted after.

    python scripts/run_evals.py                       all cases of ai-project-architect
    python scripts/run_evals.py --cases T1,N2         some cases
    python scripts/run_evals.py --model sonnet        model under test (default: CLI default)
    python scripts/run_evals.py --no-save             print only, don't touch results.md
    python scripts/run_evals.py --agent copilot --model claude-sonnet-5.5
                                                      same cases in GitHub Copilot CLI (it reads
                                                      .claude/skills/ too); Claude still judges

Exit code 0 when every case passes, 1 otherwise.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = {"should trigger": "trigger", "should not trigger": "no-trigger", "output quality": "output"}
FOLLOW_UP = re.compile(r'^([A-Z]\d+),\s*then\s+(?:answer the intake:\s*)?"(.+)"$')
WRITE_TOOLS = {"Write", "Edit", "NotebookEdit"}
TEMP_PREFIX = "aipa-eval-"
# --setting-sources does not stop the user's own ~/.claude/CLAUDE.md (and rules) from loading;
# this setting does, so personal style rules can't bias the result.
ISOLATE = json.dumps({"claudeMdExcludes": ["**/.claude/CLAUDE.md", "**/.claude/rules/**"]})
JUDGE_SCHEMA = json.dumps({
    "type": "object",
    "properties": {"pass": {"type": "boolean"}, "reason": {"type": "string"}},
    "required": ["pass", "reason"],
})


def find_claude(given):
    if given:
        return given
    for cand in (os.environ.get("CLAUDE_BIN"), shutil.which("claude")):
        if cand:
            return cand
    home = os.path.expanduser("~")
    hits = sorted(glob.glob(os.path.join(home, ".vscode", "extensions", "anthropic.claude-code-*",
                                         "resources", "native-binary", "claude*")))
    if hits:
        return hits[-1]
    sys.exit("claude CLI not found: pass --claude PATH or set CLAUDE_BIN")


def parse_cases(path):
    cases, kind = [], None
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("## "):
            kind = SECTIONS.get(line[3:].strip().lower())
            continue
        if not kind or not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or not re.fullmatch(r"[A-Z]\d+", cells[0]):
            continue
        cases.append({"id": cells[0], "kind": kind, "prompt": cells[1], "pass_when": cells[2]})
    by_id = {c["id"]: c for c in cases}
    for c in cases:
        c["turns"] = [c["prompt"].strip('"')]
        m = FOLLOW_UP.match(c["prompt"])
        if m and m.group(1) in by_id:
            c["turns"] = [by_id[m.group(1)]["prompt"].strip('"'), m.group(2)]
    return cases


def run_claude(claude, cwd, args, log_path):
    """Run one `claude -p` call, save its stream-json output, return the parsed events."""
    proc = subprocess.run([claude, "-p", *args], cwd=cwd, stdin=subprocess.DEVNULL,
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          timeout=900)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(proc.stdout)
        if proc.stderr.strip():
            f.write(json.dumps({"type": "stderr", "text": proc.stderr[-4000:]}) + "\n")
    events = []
    for line in proc.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return events


def summarize(events, skill):
    """Pull out what the judge and the code checks need from stream-json events."""
    info = {"loaded": False, "writes": [], "steps": [], "model": "", "cost": 0.0}
    for e in events:
        if e.get("type") == "system" and e.get("subtype") == "init":
            info["model"] = e.get("model", "")
        elif e.get("type") == "assistant":
            for block in e.get("message", {}).get("content", []):
                if block.get("type") == "text" and block.get("text", "").strip():
                    info["steps"].append("ASSISTANT: " + block["text"].strip())
                elif block.get("type") == "tool_use":
                    name, inp = block.get("name", ""), block.get("input", {}) or {}
                    info["steps"].append(f"TOOL {name}: {json.dumps(inp)[:300]}")
                    target = str(inp.get("skill", "")) + " " + str(inp.get("file_path", ""))
                    target = target.replace("\\", "/")
                    if (name == "Skill" and inp.get("skill", "").split(":")[-1] == skill) or \
                       (name == "Read" and f"skills/{skill}/SKILL.md" in target):
                        info["loaded"] = True
                    if name in WRITE_TOOLS:
                        info["writes"].append(inp.get("file_path", "?"))
        elif e.get("type") == "result":
            info["cost"] += float(e.get("total_cost_usd") or 0)
    return info


def judge(claude, case, turns, info, model, log_path):
    transcript = []
    for i, t in enumerate(turns):
        transcript.append(f"USER (turn {i + 1}): {t}")
    transcript += info["steps"]
    prompt = (
        "You grade one test case for an AI agent skill. Decide if the transcript meets the "
        "'Pass when' rule. Judge only what the rule asks; be strict but fair.\n\n"
        f"Pass when: {case['pass_when']}\n\n"
        f"Facts from code checks: skill loaded = {info['loaded']}; "
        f"write tool calls = {info['writes'] or 'none'}.\n\n"
        "Transcript (user turns, then assistant text and tool calls in order):\n"
        + "\n".join(transcript)[-60000:]
    )
    work = tempfile.mkdtemp(prefix=TEMP_PREFIX + "judge-")
    try:
        args = ["--output-format", "json", "--json-schema", JUDGE_SCHEMA, "--tools", "",
                "--setting-sources", "project", "--settings", ISOLATE, "--strict-mcp-config",
                "--no-session-persistence", "--max-turns", "3"]
        if model:
            args += ["--model", model]
        proc = subprocess.run([claude, "-p", *args], cwd=work, input=prompt,
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=600)
    finally:
        drop_project_dir(work)
        shutil.rmtree(work, ignore_errors=True)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps({"type": "judge", "stdout": proc.stdout[-8000:]}) + "\n")
    try:
        out = json.loads(proc.stdout)
        verdict = out.get("structured_output") or json.loads(out.get("result", "{}"))
        info["cost"] += float(out.get("total_cost_usd") or 0)
        return bool(verdict["pass"]), str(verdict.get("reason", "")).strip()
    except (json.JSONDecodeError, KeyError, TypeError, AttributeError):
        return False, "judge output unreadable (see run log)"


def run_copilot(copilot, cwd, prompt, sid, first, model, log_path):
    """One `copilot -p` call (JSONL output). No writes or shell, no AGENTS.md-style instructions."""
    args = [copilot, "-p", prompt, "--output-format", "json", "--no-custom-instructions",
            "--deny-tool=write", "--deny-tool=shell",
            ("--session-id=" if first else "--resume=") + sid]
    if model:
        args += ["--model", model]
    proc = subprocess.run(args, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=900)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(proc.stdout)
        if proc.stderr.strip():
            f.write(json.dumps({"type": "stderr", "text": proc.stderr[-4000:]}) + "\n")
    events = []
    for line in proc.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return events


def summarize_copilot(events, skill):
    """Same shape as summarize(), from Copilot CLI's JSONL events."""
    info = {"loaded": False, "writes": [], "steps": [], "model": "", "cost": 0.0}
    for e in events:
        t, d = e.get("type"), e.get("data") or {}
        if t == "session.error":
            info["error"] = d.get("message", "unknown error")
        elif t == "assistant.message":
            info["model"] = d.get("model", info["model"])
            if (d.get("content") or "").strip():
                info["steps"].append("ASSISTANT: " + d["content"].strip())
        elif t == "tool.execution_start":
            name, args = d.get("toolName", ""), json.dumps(d.get("arguments") or {})
            info["steps"].append(f"TOOL {name}: {args[:300]}")
            norm = args.replace("\\\\", "/").replace("\\", "/")
            if skill in args and ("skill" in name.lower() or f"skills/{skill}/SKILL.md" in norm):
                info["loaded"] = True
            if name.lower() in {"write", "edit", "create", "str_replace_editor"}:
                info["writes"].append(args[:120])
    return info


def drop_copilot_session(sid):
    path = os.path.join(os.path.expanduser("~"), ".copilot", "session-state", sid)
    if re.fullmatch(r"[0-9a-f-]{36}", sid) and os.path.isdir(path):
        shutil.rmtree(path, ignore_errors=True)


def drop_project_dir(work):
    """Delete the session folder Claude Code made for our temp dir, and nothing else.

    Claude Code names it after the folder path with every non-alphanumeric char as "-";
    the temp folder's name is random and starts with TEMP_PREFIX, so the match is exact."""
    tail = re.sub(r"[^A-Za-z0-9]", "-", os.path.basename(os.path.normpath(work)))
    for path in glob.glob(os.path.join(os.path.expanduser("~"), ".claude", "projects", "*" + tail)):
        if TEMP_PREFIX.replace("_", "-") in os.path.basename(path) and os.path.isdir(path):
            shutil.rmtree(path, ignore_errors=True)


def run_case(case, opts, claude, run_dir):
    work = tempfile.mkdtemp(prefix=TEMP_PREFIX)
    log = os.path.join(run_dir, f"{case['id']}.jsonl")
    info, ok, why = summarize([], opts.skill), False, "runner error"
    shutil.copytree(os.path.join(ROOT, "skills", opts.skill),
                    os.path.join(work, ".claude", "skills", opts.skill))
    base = ["--output-format", "stream-json", "--verbose", "--setting-sources", "project",
            "--settings", ISOLATE, "--strict-mcp-config", "--max-turns", str(opts.max_turns),
            "--max-budget-usd", str(opts.budget)]
    if opts.model:
        base += ["--model", opts.model]
    events = []
    sid = str(uuid.uuid4())
    try:
        if opts.agent == "copilot":
            for i, turn in enumerate(case["turns"]):
                events += run_copilot(opts.copilot, work, turn, sid, i == 0, opts.model, log)
            info = summarize_copilot(events, opts.skill)
        elif len(case["turns"]) == 1:
            events = run_claude(claude, work, [case["turns"][0], *base, "--no-session-persistence"], log)
        else:
            events = run_claude(claude, work, [case["turns"][0], *base, "--session-id", sid], log)
            for turn in case["turns"][1:]:
                events += run_claude(claude, work, [turn, *base, "--resume", sid], log)
        if opts.agent == "claude":
            info = summarize(events, opts.skill)
        if not info["steps"]:
            ok, why = False, "agent gave no output: " + info.get("error", "runner error, see log")
        elif case["kind"] == "no-trigger":
            ok, why = not info["loaded"], "skill did not load" if not info["loaded"] else "skill loaded"
        elif case["kind"] == "trigger" and not info["loaded"]:
            ok, why = False, "skill did not load"
        else:
            ok, why = judge(claude, case, case["turns"], info, opts.judge_model, log)
    except subprocess.TimeoutExpired:
        ok, why = False, "timed out"
    finally:
        drop_project_dir(work)
        if opts.agent == "copilot":
            drop_copilot_session(sid)
        shutil.rmtree(work, ignore_errors=True)
    return {"id": case["id"], "kind": case["kind"], "pass": ok, "note": why,
            "model": info["model"], "cost": info["cost"], "loaded": info["loaded"]}


def save_results(path, results, opts, agent_version):
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    passed = sum(r["pass"] for r in results)
    models = sorted({r["model"] for r in results if r["model"]}) or ["?"]
    lines = []
    if not os.path.exists(path):
        lines += [f"# Eval results — {opts.skill}", "",
                  "Written by `scripts/run_evals.py`. Newest run at the bottom.", ""]
    skill_md = open(os.path.join(ROOT, "skills", opts.skill, "SKILL.md"), encoding="utf-8").read()
    m = re.search(r'^\s*version:\s*"?([^"\r\n]+)"?', skill_md, re.M)
    lines += [f"## {stamp} — skill {m.group(1) if m else '?'}, {agent_version}, "
              f"model {', '.join(models)}, "
              f"judge {opts.judge_model or 'CLI default'} — {passed}/{len(results)} pass", "",
              "| # | kind | result | note |", "|---|---|---|---|"]
    for r in results:
        note = r["note"].replace("|", "/").replace("\n", " ")
        lines.append(f"| {r['id']} | {r['kind']} | {'✅ pass' if r['pass'] else '❌ fail'} | {note} |")
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--skill", default="ai-project-architect")
    ap.add_argument("--cases", help="comma-separated ids, e.g. T1,N2 (default: all)")
    ap.add_argument("--model", help="model under test (default: Claude Code's default)")
    ap.add_argument("--judge-model", default="sonnet", help="model that grades (default: sonnet)")
    ap.add_argument("--claude", help="path to the claude CLI")
    ap.add_argument("--agent", choices=["claude", "copilot"], default="claude",
                    help="agent under test (Claude still judges)")
    ap.add_argument("--copilot", default=shutil.which("copilot"), help="path to the copilot CLI")
    ap.add_argument("--workers", type=int, default=4, help="cases run in parallel")
    ap.add_argument("--max-turns", type=int, default=12)
    ap.add_argument("--budget", type=float, default=3.0, help="max USD per claude call")
    ap.add_argument("--no-save", action="store_true", help="don't append to results.md")
    opts = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    claude = find_claude(opts.claude)
    version = "Claude Code " + subprocess.run([claude, "--version"], capture_output=True, text=True,
                                              stdin=subprocess.DEVNULL).stdout.split(" ")[0].strip()
    if opts.agent == "copilot":
        if not opts.copilot:
            sys.exit("copilot CLI not found: pass --copilot PATH")
        out = subprocess.run([opts.copilot, "--version"], capture_output=True, text=True,
                             stdin=subprocess.DEVNULL).stdout
        version = "Copilot CLI " + (re.findall(r"\d+\.\d+\.\d+", out) or ["?"])[0]
    eval_dir = os.path.join(ROOT, "evals", opts.skill)
    cases = parse_cases(os.path.join(eval_dir, "cases.md"))
    if opts.cases:
        wanted = {c.strip() for c in opts.cases.split(",")}
        cases = [c for c in cases if c["id"] in wanted]
    if not cases:
        sys.exit("no cases found")
    run_dir = os.path.join(eval_dir, "runs", dt.datetime.now().strftime("%Y%m%d-%H%M%S"))
    os.makedirs(run_dir, exist_ok=True)
    print(f"Running {len(cases)} case(s) with {version}; logs in {os.path.relpath(run_dir, ROOT)}")

    with ThreadPoolExecutor(max_workers=max(1, opts.workers)) as pool:
        results = list(pool.map(lambda c: run_case(c, opts, claude, run_dir), cases))

    for r in results:
        print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['id']:<4} {r['kind']:<10} {r['note']}")
    passed = sum(r["pass"] for r in results)
    print(f"\n{passed}/{len(results)} pass, cost about ${sum(r['cost'] for r in results):.2f}")
    if not opts.no_save:
        save_results(os.path.join(eval_dir, "results.md"), results, opts, version)
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
