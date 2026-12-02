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
| T-004 | Write 10 eval cases for ai-project-architect (6 trigger, 4 no-trigger) + 2 output cases | M1 | S | AI | todo | 2026-12-03 | `evals/ai-project-architect/cases.md` has 12 cases | |
| T-012 | Test runner: `scripts/run_evals.py` runs each case headless in a clean temp folder | M2 | S | AI | todo | 2026-12-03 | one command runs all cases and prints pass/fail | |
| T-005 | Run evals; record pass/fail | M2 | M | AI | todo | 2026-12-03 | results table in `evals/.../results.md`, ≥ 10/12 pass | |
| T-006 | Fix skill wording from eval results; tag v0.1.0-rc | M2 | S | AI | todo | 2026-12-23 | validators pass, CHANGELOG updated | |
| T-007 | Dogfood: plan one real new project with the skill; write what broke | M3 | M | owner + AI | todo | 2027-01-13 | session notes + new tasks for each gap | |
| T-008 | Test the skill in one non-Claude agent (e.g. Codex or Copilot) | M3 | S | AI | todo | 2027-01-13 | note in research doc: works / changes needed | |
| T-009 | Repo public: description, topics, social preview, Discussions on | M4 | S | owner | todo | 2027-01-20 | repo is public, check_private passes | |
| T-010 | Release v0.1.0 with install guide (copy folder + plugin if verified) | M4 | S | AI | todo | 2027-01-20 | GitHub release exists | |

<details><summary>Archive</summary>

| id | task | milestone | finished |
|---|---|---|---|

</details>
