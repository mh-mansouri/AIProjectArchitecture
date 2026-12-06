# List submissions — v0.1.0

Owner's OK on 2026-12-03 named all four lists. Each list's own rules decided how to submit.

| List | How it takes submissions | What we did | Status |
|---|---|---|---|
| [karanb192/awesome-claude-skills](https://github.com/karanb192/awesome-claude-skills) | PR, one row per skill | [PR #904](https://github.com/karanb192/awesome-claude-skills/pull/904): one row in "Development & Architecture" | ⏰ open. Link check fails repo-wide: 17 dead links already in their list; ours returns 200 (checked 2026-12-03). Fix opened with the owner OK: [PR #905](https://github.com/karanb192/awesome-claude-skills/pull/905) (2026-12-03). |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | Outside PRs blocked; issue with a compare link | [Issue #2533](https://github.com/ComposioHQ/awesome-claude-skills/issues/2533) + branch `add-ai-project-architect` on the owner's fork | ⏰ open (list has had no merges in 30 days) |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | Skills live in the repo in its own format; "open an issue if unsure" about overlap | [Issue #1201](https://github.com/alirezarezvani/claude-skills/issues/1201): skill request, offers a port to `dev` | ⏰ Maintainer replied 2026-12-04: added to their skill plan; it overlaps `agent-designer`, `coding-agent-rollout`, `agent-harness`, `write-a-skill`, so they will decide fit and folder. **Hold off on the port** until they reply on #1201. No answer needed from us. |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | **Web issue form only, by a human**; repo ≥ 14 days old with ongoing commits, or ≥ 100 stars; no `gh` CLI | Nothing yet: eligible from **2026-12-16**. Owner submits the form below | ⏰ owner, from 2026-12-16 |

## Form text for awesome-claude-code (owner pastes it from 2026-12-16)

Form: https://github.com/hesreallyhim/awesome-claude-code/issues/new?template=recommend-resource.yml

| Field | Value |
|---|---|
| Display Name | ai-project-architect |
| Category | Skills |
| Link | https://github.com/mh-mansouri/AIProjectArchitecture |
| Author Name | mh-mansouri |
| Author Link | https://github.com/mh-mansouri |
| Description | A skill that plans projects built with AI coding agents. It splits a project into parts and picks the simplest option for each (code, tool, workflow, skill, single agent, subagent or multi-agent) with a reason, writes a one-page design, and scaffolds AGENTS.md, CLAUDE.md, rules and a task list after the user approves the file list. Includes headless eval cases and installs as a Claude Code plugin. |
| Checklist | Tick each box only if it is true for you; leave the last one unticked, as the form says |

Before submitting: check there are still commits after the first day (there are), and that the
list has no similar entry.

## Claude plugin directory (T-024, owner's OK 2026-12-06)

Portal: https://claude.ai/directory/manage → **Submit new** → **Plugin bundle**. One submission per plugin (3 in all; the limit is 10 a day). Needs a paid plan and GitHub connected on claude.ai. All three pass `claude plugin validate` (2026-12-06). The icon in each plugin's `.claude-plugin/icon.png` becomes the listing icon **the first time only**: it can't be changed later.

| Step | AI Project Architect | Prompt Zipper | Data Broker Removal |
|---|---|---|---|
| Source: repository | `https://github.com/mh-mansouri/AIProjectArchitecture` | `https://github.com/mh-mansouri/prompt-zipper` | `https://github.com/mh-mansouri/data-broker-removal-skill` |
| Source: plugin path | leave empty (repo root) | leave empty (repo root) | `plugins/data-broker-removal` |
| Listing details | Taken from `plugin.json`; fix anything the portal shows wrong | Same | Same |
| Reads or stores personal data? | No | No. It reads the files you ask it to shorten, on your computer only | **Yes**: the name, city and other details you give it, to search for your own listings. The report is saved only on your computer, in a folder git ignores |
| Sends data to services it doesn't declare? | No. No network use | No. Runs offline | No. It visits only data broker and people-search sites, and sends a removal request only with your yes for that site (README: "What it will not do") |
| How long data is kept | Nothing kept | Nothing kept; the backup of a changed file stays on your computer until you delete it | Nothing kept by the plugin; the report stays on your computer until you delete it |
| Meant for people under 18? | No | No | No |
| Compliance | Contact email of your choice, then read and tick the 4 acknowledgements yourself | Same | Same |

Prompt Zipper's `scripts/pz.mjs` is one bundled file (2.4 MB, not minified; the readable source is in `src/`). Files over 256 KiB are held for a person to review, so expect that review step, not a failure.
