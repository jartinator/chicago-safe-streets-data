# GitHub setup review and migration plan (December 2026)

**Date:** 2026-12-11 · **Scope:** `jartinator/chicago-safe-streets-data` at `main` = `67b05d2`
**Status:** decisions made 2026-12-12. Decisions 2 and 3 changed the same day: no custom domain, move before the outreach. The licenses and the `@AGENTS.md` import shipped in PR #110. No repo has been created, renamed, or moved.
**Inputs:** the December 2026 review (`docs/research/2026-12-review/REPORT.md` and `01-technical-audit.md`, untracked in the main checkout). This plan does not redo that review.

---

## Next action

Claude builds the new repo's files on a branch (step B1 in §5). Your first step after that is reviewing it (45 minutes).

---

## 1. Five decisions — DECIDED 2026-12-12

- [2026-12-12] [DECIDED] Jared accepted all five defaults below ("defaults OK", in chat).
- [2026-12-12] [DECIDED] No custom domain. Stay on GitHub's free address and move before the outreach, not after the election ("Free, move early", in chat). Rows 2 and 3 show the change.
- [2026-12-12] [REJECTED] Buying a custom domain before the outreach. Not needed if the move happens first.
- [2026-12-12] [OPEN] Proposed refinement of decision 5 while building B1 (Jared to confirm when reviewing B1): design specs and plans in `docs/superpowers/` stay public (code comments cite them), and FOIA letters already filed stay public (the site links to one). Unsent drafts, research and screenshots go private.

| # | Decision | Decided | Why |
|---|---|---|---|
| 1 | **New repo name** | **`on-your-left`** → `jartinator.github.io/on-your-left/` | Short. Matches the site's name. The description and topics can say "Chicago bike-safety data".  |
| 2 | **Buy a custom domain?** | **No.** Stay on GitHub's free address. | Few outside users depend on the old address today. Moving before the outreach means every link sent to BikePAC, a reporter, and 50 ward offices already points to the final address. Old API links break once. A domain can still be added later. |
| 3 | **When to move** | **Before the Phase 1 outreach goes out, and before Jan 6.** If the move is not done by Jan 5, wait until after the election (after Feb 24, or Apr 7 with runoffs). | Without a domain, the move is what changes the address, so it has to come before links go out. No move during the election freeze: a break then would put stale numbers in front of voters. Doing it first also means the Phase 1 refresh token is set up once, in the new repo. |
| 4 | **License** | **MIT for code. CC BY 4.0 for data this project creates.** City data stays under the City's terms. Ask the lawyer to confirm in the same hour. | The repo has **no license today**. Without one, outside contributors have no clear right to reuse code, and their contributions have no clear terms. Most contributors and their AI tools will skip a repo with no license. |
| 5 | **What stays public** | **Public:** code, data, site, `DECISIONS.md`, `SCHEMA.md`, the FOIA program docs. **Private repo** (`on-your-left-notes`): research, outbox drafts, AI-session plans and specs, screenshots, the December review. | The outbox and FOIA log carry your personal email and City staff names. Research holds synthetic interviews and early ideas. Contributors need the rules and the data, not the working notes. |

---

## 2. Findings, ranked

### Do first (each is small, and each matters before outside contributors arrive)

1. **Outside contributors' Claude Code reads the wrong file.** Claude Code loads `CLAUDE.md` and skips `AGENTS.md` when both exist. Today `CLAUDE.md` holds only your machine's rules (Marge, the Browser-pane ban, tracker #33). So a contributor's Claude never sees the data rules, the caveat contract, or the "Never" list in `AGENTS.md`.
   - **Fix:** make the first line of `CLAUDE.md` `@AGENTS.md`. Put your own rules under a "Maintainer only" heading below it. Source: [memory docs](https://code.claude.com/docs/en/memory.md). This is the documented way to share one file across tools. Use the import, not a symlink, on Windows.
2. **No license.** See decision 4. GitHub's community profile scores the repo 42%: no license and no code of conduct.
3. **The `main` rule requires only `pytest`.**
   - The UI tests (`ui` job) and Data guard (`provenance` job) are not required.
   - Data guard runs only on some paths (`site/data/**`, `site/api/**`, `pipeline/**`). If it becomes a required check as written, every other pull request waits forever. **Fix:** run Data guard on every pull request and skip quickly inside the job, then require it.
   - Nothing stops a force push to `main` or the branch's deletion.
4. **Secret scanning and push protection are off.** Both are free on public repos. Dependabot security updates are off too. No secrets were found: there are no repo secrets, and a search of tracked files and history found no key patterns.
5. **Personal details are public.**
   - Your personal Gmail address appears in 7 tracked files (6 under `docs/outbox/` and `docs/foia/`), and in tracker #33.
   - 261 of 315 commits carry your personal email as the author address.
   - A fresh history (Part 3) fixes the commit addresses if the new repo uses your GitHub "noreply" address. Set that up before the first commit.
6. **The ticket file.** `data/smart_streets_violations.csv` (14.6 MB) holds 82,880 rows for individuals. Names are blank for those rows. Ticket number, time, and location remain.
   - The raw workbook with names was **never committed**. Its `.gitignore` guard works.
   - A fresh repo leaves the file out of the new history. **The old repo still holds it** in history and in pull request #100 until that repo goes private or GitHub purges it.
   - **For the lawyer hour** (December review decision 5): is a fresh repo plus a private old repo enough? Or does GitHub need a purge request? This plan does not rewrite any history.

### Do when convenient

7. **Two throwaway workflows are still active:** "Decode probe" and "Feed probe". They live only on an old branch, so they never run, but they clutter the Actions list. Disable them now (needs your OK; it is a settings change). The new repo will not have them.
8. **A retired hook is still tracked.** `.claude/hooks/session_guard.py` and its test are no longer wired up. Contributors' Claude Code runs hooks from `.claude/settings.json` without a prompt in some modes, so the hook folder should hold nothing. Today `settings.json` is `{}`, which is right. Leave the hook files out of the new repo.
9. **Four stale worktrees** under `.claude/worktrees/`: `charming-galileo-74c6f5`, `foia-updates-email-fb0305`, `spre-session-notification-ae1f89` (each with uncommitted edits), and `durable-refresh-alerts` (PR #106, live, do not touch). Worktrees are local only. They never move. Marge can save each diff as a patch, then remove the first three.
10. **No `CODEOWNERS`, `SECURITY.md`, or code of conduct.** A `SECURITY.md` matters here: it tells people how to report a privacy problem in the data in private, not in a public issue. Turn on GitHub's private vulnerability reporting with it.
11. **Repo metadata is empty:** no description, no homepage link, no topics. Wiki and Discussions are on and unused.
12. **The board skill and issue templates are good.** Keep them. The label set has GitHub's defaults beside the `type/` labels (two "bug" labels, two "documentation" labels). Drop the defaults except `good first issue` and `help wanted`.

---

## 3. Claude and GitHub integrations: what to adopt

Facts checked against the Claude Code docs on 2026-12-11.

| Option | Recommend | Reason |
|---|---|---|
| **`@AGENTS.md` import in `CLAUDE.md`** | **Adopt now** | Free. Fixes finding 1. One rules file serves Claude, Copilot, Codex, and Cursor. |
| **Claude Code GitHub Action** (`anthropics/claude-code-action@v1`), `@claude` in issues and pull requests | **Adopt in the new repo, for you only** | You can write "@claude fix this" on an issue and get a pull request. Defaults are safe for a public repo: only people with write access can start it, fork pull requests are skipped, and bots are refused. Use `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`) so runs use your subscription, not API billing. Keep `allowed_bots` empty and leave `allow_fork_prs` off. Public-repo logs are public. [Docs](https://code.claude.com/docs/en/github-actions.md), [security](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md) |
| **Claude GitHub App** | **Install on the new repo only**, via `/install-github-app` | The Action needs it. The app asks for a broad, fixed set of permissions. Limit it to one repo, not "all repositories". |
| **Automated Claude review of every pull request** | **Not yet** | Outside contributors open pull requests from forks. The Action skips forks by default, and that skip reports a pass. Turning forks on lets any stranger's text reach a Claude run with repo access. Revisit when a second maintainer exists. Run `/code-review` locally on outside pull requests instead. |
| **Managed Code Review** (Anthropic-hosted) | **Skip** | Needs a Team or Enterprise Claude organization. It also skips fork pull requests. [Docs](https://code.claude.com/docs/en/code-review.md) |
| **Claude Approvals** (`.claude/approvals.yml`) | **Skip** | It runs only for Team or Enterprise Claude organizations. Elsewhere it posts nothing, so a policy file guards nothing. With one maintainer, approval seats have nobody else to fill them. Revisit with a second maintainer and a Team plan. |
| **`llms.txt`** | **Keep the one you have** | `site/llms.txt` already serves people who build on the data. Contributors who clone the repo get `AGENTS.md`. A second `llms.txt` at the repo root adds nothing. |
| **Issue forms for AI contributors** | **Adopt** | Add three fields to the feature and bug forms: "Files likely involved", "Done means" (a test or a check that passes), and "Data rules that apply" (a link into `AGENTS.md`). An AI agent can act on these without guessing. |
| **AI-authored pull requests** | **Disclose, don't ban** | Add a label `ai-assisted` and a pull request template line: "AI tool used (name), and I ran both test suites." Add one line to `CONTRIBUTING.md`: the contributor owns every line, whoever wrote it. |

**How a contributor's AI agent finds the data rules after these changes:** README → `AGENTS.md` (loaded by Claude through `CLAUDE.md`, read directly by other tools) → the "Never" list, the caveat contract in `pipeline/caveats.py`, and `SCHEMA.md`. CI enforces the rest: `check_api.py`, `check_provenance.py`, and the co-location checks.

---

## 4. What moves and what stays behind

| Item | New public repo | Private notes repo | Left behind |
|---|---|---|---|
| `pipeline/`, `site/`, `tests/`, `.github/workflows/` (minus probes) | ✓ | | |
| `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SCHEMA.md`, `DECISIONS.md` | ✓ | | |
| `CLAUDE.md` | ✓ rewritten: `@AGENTS.md` + maintainer notes | | |
| `.claude/skills/chicago-bike-safety-data`, `board`, `verify`; `.claude/tools/` | ✓ | | |
| `.claude/settings.json` (empty `{}`) | ✓ | | |
| `.claude/settings.local.json`, `.claude/launch.json` | | | ✓ (local only) |
| `.claude/hooks/session_guard.py` + test (retired) | | | ✓ |
| `.claude/worktrees/` | | | ✓ (local only; clean up with Marge) |
| `.github/ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md` | ✓ updated links | | |
| Decode probe, Feed probe workflows | | | ✓ |
| `data/` sources, snapshots, `data/foia/*/manifest.json` + `README.md` | ✓ | | |
| `data/foia/S145367-071326/records/` (City GIS files, several MB each) | ✓ (or a release asset) | | |
| **`data/smart_streets_violations.csv`** | **✗** | | ✓ keep your own copy on disk. Build the summary table from it (December review Phase 2). |
| `docs/foia/` program docs | ✓ with your personal email removed | | |
| `docs/foia/log.md` | ✓ with your personal email removed | | |
| `docs/outbox/` | `README.md`, plus FOIA letters already sent, answered or closed (public record; the site links to one) | ✓ unsent drafts | |
| `docs/superpowers/specs/`, `docs/superpowers/plans/` | ✓ (code comments cite them as design docs) | | |
| `docs/research/` (incl. `2026-12-review/`), `docs/superpowers/cost-savings-orchestration.md`, `docs/screenshots/` | | ✓ | |
| `docs/projects/` | ✓ public proposals only | ✓ the rest | |
| `STATUS.md` | ✓ | | |
| Old git history (315 commits, 46 MB) | | | ✓ in the archived old repo |
| `.superpowers/`, `.pytest_cache/` | | | ✓ (add to `.gitignore`) |

**Hard-coded addresses to change:** `SITE_BASE_URL` in `pipeline/config.py:429` drives most of them. 13 files outside `site/api/` and `docs/` also name `jartinator.github.io/chicago-safe-streets-data`. Examples: `site/index.html`, `site/robots.txt`, `site/assets/js/home.js`, `site/assets/js/contributing.js`, `AGENTS.md`, both copies of the skill, and `pipeline/tests/test_api_schemas.py`. The 147 files under `site/api/` regenerate.

**Bare issue numbers break.** Docs say "#33", "#60", and so on. In a new repo those numbers point to different issues, or to nothing. Before the first push, replace each bare `#NN` with the full old-repo link.

---

## 5. Migration plan

### The approach

Make a **new repo with one fresh starting commit**. Keep the old repo, archived, as the full history.

- **Rejected: rename the old repo.** It keeps issues and links, but it keeps the ticket file and your email in history, and it still breaks every `github.io` address.
- **Rejected: copy history and strip the file** (`git filter-repo`). The old repo still holds the file. You get the risk of a history rewrite with no privacy gain.

### The move: Dec 15 – Jan 5 (~3 hours of your time)

**Before you start:** PR #106 (refresh alerts) is merged. Bot pull request #105 is merged or closed. The lawyer answer is **not** needed first; it only decides step B13.

| Step | Who | What | Time |
|---|---|---|---|
| B1 | Claude | **Done 2026-12-12: branch `migration/on-your-left-tree`**, built by [`2026-12-migration/build_new_tree.py`](2026-12-migration/build_new_tree.py). Build the new tree on a branch in the old repo: §4 table, rewritten `CLAUDE.md`, `SECURITY.md`, `CODEOWNERS`, the issue-form fields, bare `#NN` rewritten. Change `SITE_BASE_URL` and the 13 files to `jartinator.github.io/on-your-left`, then regenerate the API, `llms.txt`, sitemap, and skill. Both test suites pass. You review it as a normal pull request, but **do not merge it**. | your review: 45 min |
| B2 | **Jared** | Set your git email to your GitHub "noreply" address for the new repo. | 2 min |
| B3 | **Jared** | Create the empty public repo `jartinator/on-your-left`. Or say "create it" in chat and Claude does it. | 2 min |
| B4 | Claude, after your OK | Rerun the builder on the latest main (so nothing merged since B1 is lost), then push the result as one commit, with a message linking the old repo's last commit. Create the private notes repo `on-your-left-notes` the same way. | — |
| B5 | Claude, after your OK | Copy labels (`gh label clone`). Transfer the open issues (`gh issue transfer`), including tracker #33. Transferred issues get new numbers. Then update the tracker number in `CLAUDE.md`, the board skill, the pull request template, and `ISSUE_TEMPLATE/config.yml`. Add the new repo to project board 1. | — |
| B6 | **Jared** | Settings in the new repo (checklist below). | 30 min |
| B7 | **Jared** | Make the token for the self-merging refresh (Phase 1 of the December review), scoped to the new repo. Add it as a secret. | 10 min |
| B8 | Claude | Run the deploy and one refresh by hand. Check the new site, the API `index.json`, and the refresh pull request. The old site keeps serving until B10, so there is no downtime. | — |
| B9 | **Jared** | Turn off the old repo's scheduled refresh and snapshot workflows, so two repos never refresh at once. | 5 min |
| B10 | Claude, after your OK | Old repo: replace the site with "moved" pages. Every old page forwards to the same page at the new address (`404.html` catches every path). The old `api/v1/index.json` becomes a short JSON note with the new address. Replace the README with a "moved" note, then archive the repo. | — |
| B11 | **Jared** | Install the Claude GitHub App on the new repo only. Add `CLAUDE_CODE_OAUTH_TOKEN` as a secret. Claude then adds `.github/workflows/claude.yml` by pull request. | 15 min |
| B12 | **Jared** | Local: clone the new repo into `projects/`. Update Marge's project name, the home-server watchdog's address, and anything else that names the old folder. | 15 min |
| B13 | **Jared**, after the lawyer answer | Old repo: make it private if the lawyer says so. This also turns off the "moved" pages. Otherwise leave it archived and public. | 2 min |

**B6 settings checklist (Jared only):**
1. Pages: source = GitHub Actions.
2. Rules on `main`: require a pull request (0 approvals; you bypass), require `pytest`, `ui`, and `provenance`, block force push and deletion.
3. Turn on secret scanning, push protection, Dependabot security updates, and private vulnerability reporting.
4. Actions: workflow permissions = read. Require approval for workflows from first-time outside contributors.
5. Add a description, the homepage (`https://jartinator.github.io/on-your-left/`), and topics. Turn off Wiki. Turn off Discussions unless you want them.

**What breaks:**
- Links to `github.com/jartinator/chicago-safe-streets-data` do not forward. The archived repo's README points to the new one.
- **Old API links break.** Programs and AI tools that saved an old JSON, `llms.txt`, or skill address get the "moved" note or an error, not data. Web pages forward.
- To verify at B10: that an archived repo keeps serving its Pages site. If it does not, the "moved" pages need the repo left unarchived.
- Open pull requests do not move. Merge or close them first.
- Old pull request discussions stay in the old repo.
- If the old repo goes private (B13), its "moved" pages and its pull request history are no longer public.

**Rollback:** until B10, the old site still serves; delete the new repo and re-enable the old workflows. After B10: unarchive the old repo, revert its "moved" commit, and re-enable its workflows. Keep the old repo untouched for at least 30 days after the move.

---

## 6. Timing against the election

- **Dec 15 – Jan 5:** the move. Phase 1 outreach drafts use the new address, and go out only after step B8 passes.
- **Jan 6:** freeze on new measures and method changes. The move must be finished before it.
- **If the move is not done by Jan 5:** stop and wait until after Feb 24 (or Apr 7 with runoffs). Send the outreach with the old address and accept one more broken link later.
- **Lawyer answer:** whenever it comes. It decides only B13.

---

## 7. Human-only tasks

Added to tracker #33 under `[core-site]`:
1. ~~Answer the five decisions in §1.~~ Done 2026-12-12.
2. Add one question to the December lawyer hour: is a fresh repo plus a private old repo enough for the ticket file?
3. ~~Buy the domain and set DNS.~~ Dropped 2026-12-12.
4. OK to disable the two probe workflows and turn on secret scanning and push protection on the current repo now (5 minutes; free).
5. Review the B1 branch, then do B2–B3, B6–B7, B9, B11–B12.
