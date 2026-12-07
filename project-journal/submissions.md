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

Portal: https://claude.ai/directory/manage → **Submit new** → **Plugin bundle**. One submission per plugin. The icon in each plugin's `.claude-plugin/icon.png` becomes the listing icon **the first time only**.

What the portal checks (seen 2026-12-07): an account that isn't a Verified organization may submit only Markdown, text, JSON, YAML and images, at most 500 KiB of non-image files, and no `CLAUDE.md`, `AGENTS.md`, `.claude/` settings or scripts. So each plugin is a subfolder that holds only the skill.

| Step | AI Project Architect | Data Broker Removal | Prompt Zipper |
|---|---|---|---|
| Source | `https://github.com/mh-mansouri/AIProjectArchitecture/tree/main/skills/ai-project-architect` (the link fills in the path) | `https://github.com/mh-mansouri/data-broker-removal-skill/tree/main/plugins/data-broker-removal` | **Skipped (owner's decision 2026-12-07)**. The skill needs `scripts/pz.mjs` (2.4 MB of code), and only Verified organizations may ship scripts |
| Content, Listing | Check the links: privacy policy, support and documentation come from `plugin.json` | Same | |
| Reads or stores personal data? | No | Reads and stores (the report stays on the user's computer) | |
| Sends data to another service? | No | Yes — listed in README ("Where your data goes") | |
| How long your service keeps data | Not retained | Not retained | |
| For users under 18? | No | No | |
| Compliance (owner only) | Contact email, then read and tick the 4 statements yourself | Same | |

Status 2026-12-07: both drafts saved in the portal up to Compliance ("Nothing sent to Anthropic yet"). Data Broker passed 7 of 7 checks (3 warnings: the listing link fields, expected). AI Project Architect passed 7 of 7 (same 3, plus "may use a credential from the user's machine": nothing in the skill reads one; likely the "never commit secrets" rule text; doesn't block). AI Project Architect **submitted by the owner 2026-12-07** (v0.1.0 at 1faaf07; security scan passed, policy check and human review next; listing links correct). Data Broker Removal **submitted by the owner 2026-12-07**, but as v0.1.0 at 4d67e00: the draft froze the version and the listing links from its first validation, before the fix (privacy policy and documentation point to a third-party list, support to Anthropic's help page). Pushed v0.1.1 (9855446); owner clicks **Submit latest version** (auto mode blocks Claude from it). If the Listing tab still shows the old links after that, withdraw and submit again. Owner: open each remaining draft → **Continue submission** → check Data handling → Compliance (email + 4 statements) → Review and submit.

Status 2026-12-07 (later): **AI Project Architect: scan passed → "Request publishing"** (owner's click; then an Anthropic reviewer publishes). **Data Broker Removal: v0.1.1 "Needs changes"**, blocked by "Privacy link is another organisation's policy": the Listing tab still holds the frozen old links (privacy + docs → third-party list, support → Anthropic help); `plugin.json` in the repo is correct. Settings can't edit links, so the fix is **Withdraw submission → Submit new** with the same repo and path (owner does Compliance). An appeal is possible until 2027-06-07 but would keep the wrong links.

Status 2026-12-07 (end): owner clicked **Request publishing** for AI Project Architect (waiting for an Anthropic reviewer). With the owner's OK, Claude **withdrew** Data Broker Removal and saved a **new draft** (repo `mh-mansouri/data-broker-removal-skill`, path `plugins/data-broker-removal`, main @ 9855446, 7/7 checks, 3 known warnings); Listing now shows the repo's own PRIVACY.md, issues and README links; Data handling filled. Tip: type owner/repo in the Repository field and the path separately (a full `/tree/` URL failed validation). **Owner next:** Submissions → open the Data Broker draft → Compliance (email + 4 statements) → Review and submit.

Update 2026-12-07: resubmitting the same repo + path **reopened** the old entry: the Listing links are now correct, but the policy refusal is cached per commit (v0.1.1 · 9855446). The page says "Push a new version", so DataBroker v0.1.2 (dd79df7, version bump only) was pushed with the owner's OK. **Owner next:** Data Broker page → **Submit latest version** (or wait for the ~6-hour scan). Lesson: after fixing listing links, always ship a new commit; withdraw + resubmit alone doesn't re-run the policy check.

Update 2026-12-07 (later): **Data Broker v0.1.2 · dd79df7: scan passed**, policy warnings only (not blocking). **Owner next:** Data Broker page → **Request publishing**. The weekly links check had failed on the login-only portal URL (403); now excluded (323bd55), rerun green.
