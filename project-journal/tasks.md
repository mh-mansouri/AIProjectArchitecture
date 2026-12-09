# Tasks

One row per piece of work (rule s3). Add the row before starting.
Status: `todo` · `doing` · `review` · `done` · `dropped` · Size: S (< 1 session) · M (1–3) · L (split it)
Once the repo is public, each open row gets a GitHub issue link in "link".

| id | task | milestone | size | owner | status | due | done when | link |
|---|---|---|---|---|---|---|---|---|
| T-001 | Scaffold repo: rules, hooks, journal, skill draft, CI, templates | M0 | M | AI | done | 2026-12-02 | owner OKs the scaffold | |
| T-002 | First commit + push to GitHub (private) | M0 | S | owner OK → AI | done | 2026-12-03 | `git log origin/main` shows the commit | |
| T-003 | Read the research doc; agree or change the agency ladder | M1 | S | owner | done | 2026-12-09 | owner agreed 2026-12-02 | |
| T-011 | Two-weekly reference review: sources list, GitHub issue, reminder | M0 | S | AI | done | 2026-12-02 | `docs/sources.md` + `reference-review.yml` + reminder row exist | |
| T-004 | Write 10 eval cases for ai-project-architect (6 trigger, 4 no-trigger) + 2 output cases | M1 | S | AI | done | 2026-12-03 | `evals/ai-project-architect/cases.md` has 12 cases | |
| T-012 | Test runner: `scripts/run_evals.py` runs each case headless in a clean temp folder | M2 | S | AI | done | 2026-12-03 | one command runs all cases and prints pass/fail | |
| T-005 | Run evals; record pass/fail | M2 | M | AI | done | 2026-12-03 | results table in `evals/.../results.md`, ≥ 10/12 pass | |
| T-006 | Fix skill wording from eval results; version 0.1.0-rc | M2 | S | AI | done | 2026-12-03 | failed cases re-run, validators pass, CHANGELOG updated | |
| T-007 | Dogfood: plan one real new project with the skill; write what broke. Project (owner, 2026-12-02): small invoicing app for freelancers, built with Claude Code, no LLM at runtime | M3 | M | owner + AI | done | 2026-12-03 | plan saved in evals/.../dogfood/ + a task per gap | |
| T-008 | Test the skill in GitHub Copilot CLI (installed, supports skills) | M3 | S | AI | done | 2026-12-03 | Copilot rows in results.md + portability note in research doc | |
| T-013 | Privacy scan of the whole git history (files + author emails) | M4 | S | AI | done | 2026-12-03 | `check_private.py --history` clean | |
| T-009 | Prep public: README, description, topics, release notes; then owner's OK | M4 | S | AI → owner OK | done | 2026-12-03 | prep note written; owner's OK given 2026-12-02: "OK if scan is clean" (go public + release v0.1.0 only if T-013 scan is clean) | |
| T-010 | Go public + release v0.1.0 (tag, notes, skill zip); owner's OK 2026-12-03 | M4 | S | AI | done | 2026-12-03 | repo public, GitHub release exists | |
| T-014 | Wrap-up: journal, M5 backlog from dogfood gaps, final report | M4 | S | AI | done | 2026-12-03 | wrap-up session note + backlog rows | |
| T-015 | Dogfood G1: intake asks platform and stack | M3 | S | AI | done | 2026-12-03 | SKILL.md intake question 2 | |
| T-016 | Dogfood G2: AGENTS template points only to files the skill creates | M3 | S | AI | done | 2026-12-03 | template session start = tasks.md + newest session note | |
| T-017 | Dogfood G3: commands (`git init`) listed apart from files, own OK | M3 | S | AI | done | 2026-12-03 | SKILL.md Step 5 line | |
| T-018 | Dogfood G4: token-rules budget → session-limit table (needs sources) | M5 | S | AI | done | 2026-12-03 | table in `references/token-rules.md` with source links |[#1](https://github.com/mh-mansouri/AIProjectArchitecture/issues/1) |
| T-019 | Check interactive plugin install reads reference files without extra prompts | M5 | S | AI | done | 2026-12-03 | install from marketplace in a fresh session; note result in decision 0002 |[#2](https://github.com/mh-mansouri/AIProjectArchitecture/issues/2) |
| T-020 | Submit v0.1.0 to 4 skill lists (owner's OK 2026-12-03) | M4 | S | AI → owner | doing | 2026-12-16 | 3 submitted; awesome-claude-code by owner's web form from 2026-12-16 | [submissions.md](submissions.md) |
| T-021 | Rule s7: Remote Control + Chrome on in every session; start hook warns if off | M4 | S | AI | done | 2026-12-03 | Chrome already on by default; Remote Control needs the owner's /config toggle | rules/rules.md |
| T-022 | README image: a real run of the skill (owner's OK 2026-12-06, suggestion 8) | M5 | S | AI | done | 2026-12-06 | Image at the top of README, from the dogfood transcript | docs/images/skill-run.png |
| T-023 | Token rules: optional pointer to the Prompt Zipper skill for shortening a long instruction file (owner's OK 2026-12-06, suggestion 9) | M5 | S | AI | done | 2026-12-06 | Section in token-rules.md, source row 20; O1 still passes; the CLAUDE.md-too-long prompt is case N5 (should not trigger, owner's decision) | references/token-rules.md |
| T-024 | Official Claude plugin directory: plugin.json for this repo and Prompt Zipper, validate all 3 plugins, owner submits each at claude.ai/directory/manage (owner's OK 2026-12-06, suggestion 1) | M5 | S | AI → owner | doing | 2026-12-14 | 3 plugins pass `claude plugin validate`; 2 live in the directory, links in READMEs | 2026-12-07: both submitted, scans passed, owner requested publishing; waiting for an Anthropic reviewer (Data Broker needed v0.1.2 to clear a stale privacy link). Prompt Zipper can't be listed (its script needs a Verified organization). See [submissions.md](submissions.md). 2026-12-09: both still waiting for a reviewer. AI Project Architect's request is for 86eae6a; newest d9aac4f only changes one redirecting link, so the request stays (re-requesting would replace it). Avoid edits under `skills/` until it is live |
| T-025 | `npx skills add` install line in the 3 READMEs, so skills.sh lists them (owner's OK 2026-12-06, suggestion 2) | M5 | S | AI | done | 2026-12-06 | line in 3 READMEs, pushed | Prompt Zipper ea013b3, DataBroker 4d67e00, this repo 34ff82c. Checked against the skills CLI docs, not run (rule o4) |
| T-026 | Prompt Zipper on Microsoft Edge Add-ons: test in Edge, listing text + steps; owner registers and uploads (owner's OK 2026-12-06, suggestion 3) | M5 | S | AI → owner | done | 2026-12-08 | Edge test passed; owner uploaded | Tested in Edge 158 (popup, settings, menu, 4 sites); steps in Prompt Zipper `docs/store/edge.md` (5feeeae). 2026-12-07: owner registered and published 0.1.0-beta.5; Microsoft certification takes up to 7 business days (by ~2026-12-16). Live 2026-12-08: https://microsoftedge.microsoft.com/addons/detail/prompt-zipper/hcckafkdghoniebaglfiilkcjdllaoih (Prompt Zipper 863f591) |
| T-027 | Prompt Zipper skill: install error reported in a LinkedIn comment; unquoted `: ` in the SKILL.md description broke strict YAML | M5 | S | AI | done | 2026-12-09 | description quoted; test for unquoted `: `/` #` in frontmatter; CI green | Prompt Zipper d677c05 |

<details><summary>Archive</summary>

| id | task | milestone | finished |
|---|---|---|---|

</details>
