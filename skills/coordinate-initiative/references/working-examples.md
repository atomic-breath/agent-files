# Working Examples

These examples illustrate the spirit of the workflow, not a fixed template. Adapt the format to whatever is clearest for the task.

## 1. Small-task bypass (no workers needed)

If the work is small, clear, and needs no independent review—like fixing a typo in a CLI help string—skip workers, living notes, and extra tracking:

> This is a single-line help-text fix in `cli/flags.py` with no behavioral or review risk, so I handled and verified it directly. Fixed line 48, ran `pytest tests/test_cli.py` (12 passed), and checked `--help` output.

## 2. Worker briefs (varied styles, always self-contained)

Keep every brief self-contained so parallel workers never depend on another worker's prompt (and sandboxed or worktree workers don't have to reach outside their checkout). Spin up as many workers as the task needs, and no more.

### Parallel investigators (plain prose + structured examples)

> **Investigator A (read-only, `billing-worker@main`):** Trace where failed renewal cancellation fires and how retries are currently scheduled for issue #412. Follow `billing-worker/AGENTS.md`. Use whatever search, docs, web research, or safe read-only checks you need without editing repos or shared state. Return a short, corroborated finding with exact file paths, line ranges, commit SHA, any open uncertainty, what decision it informs, and any one-line update our living notes need. Stop and report back if behavior depends on an external contract we can't inspect or crosses into `orders-api`.

```text
Role: Investigator B (read-only)
Question: Do legacy clients of orders-api tolerate a new subscription status value on GET /v1/subscriptions? Return a corroborated finding.
Inputs: orders-api@main, issue #412, orders-api/AGENTS.md.
Tools and bounds: Full investigative access (repo/history search, local docs, web research, diagnostics, safe read-only checks). Do not edit repos or shared state.
Return: Short finding, what you checked, exact file:line pointers and commit SHA, uncertainties, next decision, and any proposed one-line update to living notes.
Stop if: Compatibility depends on client repos outside our workspace.
```

### Implementer (scoped writes, citing the proof map)

> **Implementer (`orders-api@2c81f0a`, branch `feat/412-api`):** Add a nullable `grace_until` column on `subscriptions` and expose it on `GET /v1/subscriptions` while keeping `status: "active"` during grace (approved design for issue #412). Keep the migration backwards-compatible and leave public webhooks unchanged. Follow `orders-api/AGENTS.md`. Limit edits to migration and subscription API files on `feat/412-api` and use the `pg16-412` test database so you don't collide with other workers or initiatives.
>
> **Proof & return:** Run up/down migration against `pg16-412` (with a bounded lock timeout), run `pytest tests/test_v1_contract.py`, and hit local `GET /v1/subscriptions` to confirm the live JSON response. Save bulky logs to `<notes-root>/412-grace/artifacts/412-api/` (or return them for me to save if your sandbox restricts writes). Return your commit SHA, files changed, exact commands and log pointers, open uncertainties, and any gotcha to add to the proof map. Stop if the migration rewrites the table, exceeds the lock timeout on a hot table, or affects webhook payloads.

### Advisor (before recommending a consequential design)

> **Advisor (read-only, `orders-api@2c81f0a`):** We need to represent a 72-hour renewal grace period without breaking legacy API clients that require `status: "active"` (`orders-api/docs/client-compat.md:41-58`), keeping migrations backwards-compatible and public webhooks unchanged. Follow `orders-api/AGENTS.md`. I'm considering a separate `subscription_grace_windows` join table queried on every `GET /v1/subscriptions` call. Challenge this before I recommend it: what can we reuse or remove? Is there a simpler, smaller, more robust abstraction? What am I missing? Give me the strongest credible alternative with concrete evidence and tradeoffs.

### Correctness reviewer (fresh, read-only)

```text
Role: Correctness reviewer (read-only)
Approved outcome: Issue #412 — 72-hour grace period, daily retries, immediate client banner after first failed charge, unchanged public webhooks, nullable `grace_until` with `status: "active"` during grace.
Integrated commit set: `orders-api@8f1c209`, `billing-worker@9a3f118`, `client-web@4d20e7a`.
Inputs: `orders-api/AGENTS.md`, `billing-worker/AGENTS.md`, `client-web/AGENTS.md`, and each repo's local review skills.
Observed evidence: `<notes-root>/412-grace/artifacts/e2e-grace-v1.log`, `<notes-root>/412-grace/artifacts/grace-banner-staging.png`, `<notes-root>/412-grace/artifacts/412-api/`, migration diff.
Return: Pass/fail verdict per approved requirement, exact commits and logs checked, concrete defects or coverage gaps with file:line pointers, and residual risks.
Stop if: Observed logs don't match the stated commits or integration fixtures cannot be verified.
```

### Workflow-improvement worker (periodic)

> **Workflow-improvement worker (read-only on repos):** Milestone 1 (`orders-api` and `billing-worker`) just wrapped with `client-web` and integration still ahead. Review our accessible traces, `<notes-root>/412-grace/notes.md`, and `<notes-root>/412-grace/artifacts/` for where context, tokens, or time went—noisy reads, rework, or slow loops. Also check whether the living notes are stale or bloating, and tell me anything you couldn't work out cold from them. Propose small, reversible tweaks (or a pruned rewrite of the notes) for me to apply, or draft a proposed diff for this skill if you spot a recurring skill-level gap (don't edit installed or published skills). If things are running cleanly, say so.

## 3. What a good worker report looks like (good vs. bad)

Compact, verifiable returns are what actually keep the lead's context clear.

**Good return (short, corroborated, actionable):**
> **Finding:** Legacy v1 clients crash on unknown subscription statuses, so `status` must stay `"active"` during grace.
> **Checked:** Inspected the v1 API compatibility contract, client deserialization tests, and git blame on the status enum (`orders-api@2c81f0a`).
> **Pointers:** `orders-api/docs/client-compat.md:41-58` (strict enum allowlist); `orders-api/tests/test_v1_contract.py:112-129` (fails on any value outside `active`/`past_due`/`canceled`).
> **Uncertainty:** One mobile client repo isn't in this workspace, though the server-side contract explicitly covers it.
> **Next decision:** Represent grace via a separate field (like `grace_until`) or a separate table instead of a new status value.
> **Notes update:** Add legacy v1 status allowlist to boundaries; add `pytest tests/test_v1_contract.py` to API field row in proof map.

**Bad return (vague, pointerless—forces the lead to re-investigate):**
> I looked through `orders-api` and retry handling looks mostly safe, though some older clients might be picky about status fields. Let me know if you want me to check anything else.

**Bad return (raw dump—floods the lead's context):**
> *(Pastes 300 lines of `git log`, full contents of `client-compat.md`, and entire pytest output into the reply.)*

## 4. Keeping the human in decision space

Write updates like a sharp colleague, not a rigid form. Lead with status (**continuing**, **blocked**, or **waiting on you**), orient fast, and reframe technical details into outcomes.

### Reframing an implementation question (bad vs. good)

**Bad (drops the human into raw implementation detail cold):**
> Do you want me to revise the tone mapping to use a full gradient curve or a two-point linear adjustment?

**Good (brings them up to speed in plain prose, asks in decision space):**
> **Waiting on you.** You asked to make dark portraits easier to see without ruining outdoor shots. On your test photos, lifting dark shadows strongly enough to brighten faces also washes out bright skies. I recommend protecting the sky, which brightens faces moderately while leaving the deepest shadows a bit darker; the alternative is prioritizing faces even when bright skies blow out. Which should the default favor? I'm holding the pipeline default until you choose.

### Kickoff orientation (respecting settled constraints)

When the human already said *"keep public webhooks unchanged unless I approve a change,"* carry that forward without re-asking it and surface only genuinely open calls:

> **Continuing investigation (one early call for `client-web`).** Issue #412 (72-hour grace period across `orders-api`, `billing-worker`, and `client-web`, keeping public webhooks unchanged). Two investigators are running in parallel on cancellation behavior in `billing-worker` and legacy client compatibility in `orders-api`. Before UI work starts, should the warning banner appear immediately after the first failed charge (recommended—gives customers the full 72 hours to update their card) or wait until 24 hours remain (quieter for transient declines, less time to act)?

### Partial block vs. full block

**Partial block (safe work keeps moving):**
> **Waiting on you for `portal-web` (other work continuing).** Issue #518 (trial-expiry banner): `accounts-api` (`c31d804`) is done and passing, and `notify-jobs` is moving ahead since reminder emails don't depend on banner UX. For `portal-web`, should the banner be dismissible for the current session (recommended—matches our other alerts) or pinned across pages until the trial converts (harder to ignore, more intrusive)? Once you pick, I'll kick off `portal-web`.

**Full block:**
> **Blocked.** Issue #603 (move invoice exports from Bucket A to Bucket B): all three export jobs read `EXPORT_BUCKET` (`infra/env.toml:14-29`), so the code change is small, but Bucket B doesn't exist in staging yet. Creating it depends on whether we backfill the last 90 days of PDFs (recommended—keeps old support links on one bucket) or send only new exports to Bucket B (zero backfill, requires dual-read fallback for 90 days). Everything else is paused until you choose.

## 5. Protecting your context in practice (bad vs. good reads)

- **Bad lead read:** Running `cat 412-grace/artifacts/e2e-grace-v1.log` (4,000 lines) or opening an implementer's full worker chat to see why a test failed.
- **Good targeted read:** Searching `412-grace/artifacts/e2e-grace-v1.log` for the failing request ID with a few lines of context, or reading just the 25 cited lines of `orders-api/migrations/042_grace_until.sql:12-36` when an implementer flags a table lock that directly informs your rollout call.
- **Fresh verifier instead of transcript reading:** When an implementer claims a flaky cross-repo race is fixed without explaining the root cause, don't audit its whole chat or take the summary on faith. Search the saved log for the failing request ID first; if the cause is still unclear, send a fresh read-only verifier to check it.
- **Light status checks & narrow follow-ups:**
  - *Quiet worker:* "Status check: send your last verified fact, next step, and any blocker in three lines."
  - *Vague investigator reply:* "Confirm whether `retry_invoice` runs inside the billing transaction and cite the exact file and line range."

## 6. Per-initiative living notes & multi-repo isolation

Only spin up living notes once work spans multiple workers, repeated checks, or enough details that you'd otherwise re-explain them. Keep **durable repo knowledge** separate from **per-initiative state** (keyed by a handle like `412-grace`):

- **Repo you own (greenfield or personal project):** Durable knowledge lives beside the code—`AGENTS.md`, architecture/terms docs, a durable proof map in `docs/verification.md`, and repo-local skills under `.agents/skills/`. Each initiative gets its own scoped folder—for example, `docs/initiatives/412-grace/` with a gitignored `artifacts/` subfolder inside it—so active initiatives never overwrite each other.
- **Shared, corporate, or multi-repo initiative (like issue #412):** Put team-visible status and settled decisions in issue #412 (when a tracker exists), and keep private working notes and artifacts in one handle-scoped folder outside the repos (for example, `<notes-root>/412-grace/` holding `notes.md` and `artifacts/`, or locally excluded via `.git/info/exclude` if a sandbox restricts writes)—keeping private local paths in your kickoff note rather than inside shared issues. Never split notes across repos or commit personal scratch docs to production history. Paste the short slice each worker needs into its brief, and if a sandboxed worker can't write outside its checkout, have it return the output for you to save in `412-grace/artifacts/`.

### Compact cross-repo map inside `412-grace/notes.md`

```text
Handle: 412-grace   Home: <notes-root>/412-grace/   Tracker: issue #412
orders-api      base: main  branch: feat/412-api     SHA: 8f1c209  order: 1 (producer)
billing-worker  base: main  branch: feat/412-worker  SHA: 9a3f118  order: 2
client-web      base: main  branch: feat/412-web     SHA: 4d20e7a  order: 3 (consumer)
mobile-client   read-only contract (out of workspace)
Integration: e2e-grace CI + staging (CI deploys this exact commit set to staging)
```

### Concurrent initiatives overlapping on the same repo (bad vs. good)

Suppose issue #529 (invoice tax rounding) also touches `orders-api` while #412 is active:
- **Bad:** #529 reuses #412's `orders-api` checkout, writes into the same notes file, and runs migrations against `pg16-412`.
- **Good:** #529 gets its own `feat/529-*` worktree, `<notes-root>/529-invoice-tax/` home, and `pg16-529` database (or takes turns on a shared staging DB). This works identically whether your host mounts all repos in a multi-root workspace or binds one repo per project/thread—in a single-repo host, anchor each worker in its repo and let the lead broker contract slices between them.

### Current state vs. append-only bloat (bad vs. good)

**Bad (append-only diary—balloons across tasks and forces every worker to wade through dead history):**
> **Nov 3:** Considered a `subscription_grace_windows` join table. **Nov 4:** Advisor flagged extra join overhead on `GET /v1/subscriptions`; human approved nullable `grace_until`. Also tried `pg16-dev` DB but tests collided, so moved to `pg16-412`. **Nov 5:** Rebased `orders-api` after hotfix…

**Good (rewritten in place to present truth):**
> **Design:** Nullable `subscriptions.grace_until`; `status` stays `"active"` during grace (legacy v1 enum allowlist). Public webhooks unchanged. Warning banner shows immediately after first failed charge.
> **State:** `orders-api` (`8f1c209`) and `billing-worker` (`9a3f118`) done; `client-web` in progress; integrated review pending.

## 7. Proof map by kind of change (illustration, not a template)

Organizing checks by *kind of change*—never by task or date—lets every worker pick the cheapest valid proof and lets entries get replaced instead of appended. Reusable checks (*how to verify*) promote to the repo at wrap-up (generalized to drop initiative handles like `pg16-412` or `grace_until`); initiative-specific entries stay with the initiative.

| Kind of change | Minimum sufficient proof | Expected result | Gotchas | Scope |
|---|---|---|---|---|
| DB migration | Up + down migration on initiative's test DB (here `pg16-412`) with bounded lock timeout | Metadata-only change; existing rows read back with `grace_until` null, no table rewrite | Test fixtures cache schema; reset DB first | Repo (promote) |
| Subscription API field | `pytest tests/test_v1_contract.py` + local `curl` on `GET /v1/subscriptions` | Contract tests pass; live JSON returns `status: "active"` + `grace_until` | Legacy v1 clients crash on any new `status` enum value | Repo (promote) |
| Retry scheduling | `billing-worker` retry suite | Failed charge queues 3 daily retries, cancels at 72h | Must set `TZ=UTC` or the 72h window flakes | Repo (promote) |
| Warning banner UI | `client-web` component tests + load staging app after failed charge | Banner visible in staging; screenshot saved to `412-grace/artifacts/` | Feature flag `grace_banner_v1` defaults off in staging | Initiative-only |
| Public webhooks (invariant) | Webhook payload snapshot diff | Zero diff on failed-charge and renewal events | Any new top-level field breaks partner parsers | Repo (promote) |

## 8. Green CI vs. observed outcome (bad vs. good)

**Bad (treats passing tests as acceptance):**
> All 48 tests in `client-web` and the `e2e-grace` suite passed. Ready to merge.

**Good (observes the actual deliverable and catches what mocked tests missed):**
> `client-web` unit tests and `e2e-grace` passed, but loading the integrated staging build after a failed renewal showed **no warning banner** (`412-grace/artifacts/grace-banner-missing.png`) because `grace_banner_v1` was left off in staging config while the e2e fixture forced it on. Fixed the staging config oversight to match the approved rollout in `client-web@4d20e7a`, re-verified the visible banner (`412-grace/artifacts/grace-banner-staging.png`), and updated the proof-map gotcha.

## 9. Graduating recurring friction into scripts and local skills

Once a manual check or review rule keeps repeating, graduate it so future runs are cheaper and the proof map shrinks:

- **Manual check → script:** Once workers keep hand-assembling the failed-charge + `curl` + banner check, have an implementer wrap it in `scripts/verify-grace.sh` and shrink the proof-map entry to that single command. In an owned repo, commit it; in a shared corporate repo, keep it in `412-grace/` and offer it to the team as a separate choice.
- **Recurring review criteria → local skill or checklist:** When the same UX, performance, or domain checks keep showing up in briefs (e.g., *"check enlarged text, cancellation recovery, and no unapproved webhook changes"*), distill them into a small repo-local skill (owned repo) or checklist in your living notes (shared repo) and point reviewers at it.

## 10. End-to-end three-repo walkthrough

Issue #412 adds a 72-hour grace period across `client-web`, `orders-api`, and `billing-worker` (keeping public webhooks unchanged).

1. **Kickoff, workspace reach & parallel investigation:** Confirm which repos are writable (`orders-api`, `billing-worker`, `client-web` from `main`) vs. read-only (`mobile-client` contract), verify whether your host exposes all three in one workspace or binds one repo per worker, and set up the `412-grace` home and `pg16-412` DB reservation (posting team-facing status in issue #412). Launch Investigators A and B in parallel (each anchored in its repo) and ask the human about banner timing. Investigator B returns the compact report above citing `orders-api/docs/client-compat.md:41-58`; you read just those 18 lines to confirm and add the enum constraint to living notes.
2. **Advisor before recommending:** Before recommending a join table, a fresh read-only advisor challenges it and proposes a single nullable `grace_until` column on `subscriptions`. You present both options in decision space—recommending the minimal, robust column—and once the human approves `grace_until` and immediate banner display, you pin the shared `GET /v1/subscriptions` contract and merge order (producer `orders-api` before consumer `client-web`) in `412-grace/notes.md`.
3. **Scoped implementation:** Continue Investigator A into implementing `billing-worker`—granting write scope on worktree branch `feat/412-worker` so it keeps its diagnosis—while starting a fresh implementer on `orders-api` (`feat/412-api`, `pg16-412`). Each brief carries the relevant proof-map row and contract slice; when the `billing-worker` implementer hits the `TZ=UTC` flake, it returns a one-line notes update and you add it to the proof map.
4. **Milestone workflow review & note distillation:** After `orders-api` and `billing-worker` wrap, run a fresh workflow-improvement worker while `client-web` and integration remain ahead. It spots slow, repeated cold dependency installs (proposing a local package cache) and flags investigation detail that no longer informs any open decision; you try the cache on `client-web`, prune `412-grace/notes.md`, note the change in your update, and undo the cache if it stops helping. (If it spots a recurring skill-level gap instead, it returns a proposed diff for this skill for human approval.)
5. **Rebase, selective reuse, observed outcome & independent review:** `orders-api@main` takes an unrelated hotfix, so you rebase `feat/412-api` onto `main` (new head `8f1c209`) and update the repo map. Using the proof map, you rerun `orders-api` migration/API checks while reusing unchanged `billing-worker` results (`9a3f118`). An integration worker (or `e2e-grace` CI deploying this exact commit set to staging) runs `e2e-grace` across `orders-api@8f1c209`, `billing-worker@9a3f118`, and `client-web@4d20e7a` and verifies the actual rendered banner in staging (`412-grace/artifacts/grace-banner-staging.png`). Hand the pinned commit set, `412-grace/artifacts/e2e-grace-v1.log`, and screenshot to a fresh read-only correctness reviewer.
6. **Catch, narrow fix & verified sign-off:** The reviewer catches a manual-payment path in `orders-api` that fails to clear `grace_until`. An implementer fixes it in `orders-api@c4d9012` with a regression test, you update the repo map to `orders-api@c4d9012`, rerun `e2e-grace` (`412-grace/artifacts/e2e-grace-v2.log`, all green) and re-verify in staging that the banner appears after a failed charge and clears after manual payment against the final commit set (`orders-api@c4d9012`, `billing-worker@9a3f118`, `client-web@4d20e7a`), and the same reviewer verifies the new commit and evidence and signs off.
7. **Mid-flight scope change:** If the human instead says mid-task *"Actually, emit a new `subscription.grace_started` webhook"*, don't just patch tests—reopen the advisor critique, human contract approval, implementation, living notes/proof map, and fresh correctness review.
8. **Unavailable reviewer fallback:** If your host cannot run a fresh correctness reviewer after step 5, leave the required review open instead of approving it yourself:

> **Correctness review open (merge held).** The `e2e-grace` suite passed across `orders-api@8f1c209`, `billing-worker@9a3f118`, and `client-web@4d20e7a` (`412-grace/artifacts/e2e-grace-v1.log`), and the staging banner was verified (`412-grace/artifacts/grace-banner-staging.png`), but no independent reviewer was available on this host. Holding merge until a fresh reviewer (human or separate session) verifies the approved outcome against these exact commits and evidence.

9. **Wrap-up triage & teardown:** Propose promoting the `TZ=UTC` gotcha, v1 enum invariant, and any graduated check (such as `scripts/verify-grace.sh` from section 9) to the repos; archive the final decisions and commit set to issue #412; remove the `feat/412-*` worktrees and release `pg16-412`; and tell the human where `412-grace/` lives if anything in it is worth keeping.
