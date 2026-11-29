# Working Examples

These examples illustrate the spirit of the workflow, not a fixed template. They mirror the sections of `SKILL.md`; adapt the format to whatever is clearest for the task.

## 1. Start from what exists

### Small-task bypass (no workers needed)

> This is a single-line help-text fix in `cli/flags.py` with no behavioral or review risk, so I handled and verified it directly. Fixed line 48, ran `pytest tests/test_cli.py` (12 passed), and checked `--help` output.

### Building on what exists (bad vs. good)

- **Bad:** Write a new tracked `PLAN.md` in `orders-api` that copies issue #412's checklist and roadmap.
- **Good:** Anchor on issue #412 and each repo's `AGENTS.md`, and create only what's missing—here an untracked `<notes-root>/412-grace/notes.md` for the cross-repo map and proof notes.

### Concurrent initiatives overlapping on the same repo (bad vs. good)

Suppose issue #529 (invoice tax rounding) also touches `orders-api` while issue #412 (72-hour grace period) is active:
- **Bad:** #529 reuses #412's branch or working notes, spawns an ad-hoc git worktree outside the host's managed checkout (breaking host diff views), or runs migrations against `pg16-412`.
- **Good:** #529 uses its own `feat/529-invoice-tax` branch in the host's managed checkout (taking turns on writes with #412, or using a separate worktree only if host-managed or genuinely required for simultaneous writers without breaking host tooling), its own untracked `<notes-root>/529-invoice-tax/` home, and `pg16-529` (or takes turns on a shared staging DB). In a host that binds one repo per project or worker, anchor each worker in its repo and let the lead broker contract slices between them.

## 2. Keep the human in decision space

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

## 3. Delegate to protect your context

### Self-contained worker briefs (varied styles)

> **Investigator A (read-only, `billing-worker@main`):** Trace where failed renewal cancellation fires and how retries are currently scheduled for issue #412. Follow `billing-worker/AGENTS.md`. Use whatever search, docs, web research, or safe read-only checks you need without editing repos or shared state. Return a short, corroborated finding with exact file paths, line ranges, commit SHA, any open uncertainty, what decision it informs, and any one-line update our living notes need. Stop and report back if behavior depends on an external contract we can't inspect or crosses into `orders-api`.

```text
Role: Investigator B (read-only)
Question: Do legacy clients of orders-api tolerate a new subscription status value on GET /v1/subscriptions? Return a corroborated finding.
Inputs: orders-api@main, issue #412, orders-api/AGENTS.md.
Tools and bounds: Full investigative access (repo/history search, local docs, web research, diagnostics, safe read-only checks). Do not edit repos or shared state.
Return: Short finding, what you checked, exact file:line pointers and commit SHA, uncertainties, next decision, and any proposed one-line update to living notes.
Stop if: Compatibility depends on client repos outside our workspace.
```

> **Implementer (`orders-api@2c81f0a`, branch `feat/412-api`):** Add a nullable `grace_until` column on `subscriptions` and expose it on `GET /v1/subscriptions` while keeping `status: "active"` during grace (approved design for issue #412). Keep the migration backwards-compatible and leave public webhooks unchanged. Follow `orders-api/AGENTS.md`. Limit edits to migration and subscription API files on `feat/412-api` and use the `pg16-412` test database so you don't collide with other workers or initiatives.
>
> **Proof & return:** Run up/down migration against `pg16-412` (with a bounded lock timeout), run `pytest tests/test_v1_contract.py`, and hit local `GET /v1/subscriptions` to confirm the live JSON response. Save bulky logs to `<notes-root>/412-grace/artifacts/412-api/` (or return them for me to save if your sandbox restricts writes). Return your commit SHA, files changed, exact commands and log pointers, open uncertainties, and any gotcha to add to the proof map. Stop if the migration rewrites the table, exceeds the lock timeout on a hot table, or affects webhook payloads.

### Compact worker returns (good vs. bad)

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

### Bounded reads & light status checks

- **Bad lead read:** Running `cat 412-grace/artifacts/e2e-grace-v1.log` (4,000 lines) or opening an implementer's full worker chat to see why a test failed.
- **Good targeted read:** Searching `412-grace/artifacts/e2e-grace-v1.log` for the failing request ID with a few lines of context, or reading just the 25 cited lines of `orders-api/migrations/042_grace_until.sql:12-36` when an implementer flags a table lock that directly informs your rollout call.
- **Fresh verifier instead of transcript reading:** When an implementer claims a flaky cross-repo race is fixed without explaining the root cause, search the saved log first; if still unclear, send a fresh read-only verifier to check it.
- **Light check-ins & narrow follow-ups:**
  - *Quiet worker:* "Status check: send your last verified fact, next step, and any blocker in three lines."
  - *Vague investigator reply:* "Confirm whether `retry_invoice` runs inside the billing transaction and cite the exact file and line range."

## 4. Keep living notes

### Durable Git repo docs vs. untracked initiative homes

- **Repo you own (greenfield or personal project):** Durable repo knowledge is git-tracked—`AGENTS.md`, ADRs, architecture/terms docs, a reusable proof map in `docs/verification.md`, and repo-local skills under `.agents/skills/`. Each initiative's working notes, active plan, and artifacts stay **untracked by Git**—outside the repo (`<notes-root>/412-grace/`), or locally excluded (`.git/info/exclude`) if your environment restricts writes—so working state never dirties commits or PR diffs.
- **Shared, corporate, or multi-repo initiative (like issue #412):** Put team-facing status and settled decisions in issue #412 (when a tracker exists), and keep private notes and artifacts in one untracked folder (`<notes-root>/412-grace/` with `notes.md` and `artifacts/`, or locally excluded via `.git/info/exclude` under a sandbox)—keeping private local paths out of shared issues.

### Compact cross-repo map inside `412-grace/notes.md`

```text
Handle: 412-grace   Home: <notes-root>/412-grace/   Tracker: issue #412
orders-api      base: main  branch: feat/412-api     SHA: 8f1c209  order: 1 (producer)
billing-worker  base: main  branch: feat/412-worker  SHA: 9a3f118  order: 2
client-web      base: main  branch: feat/412-web     SHA: 4d20e7a  order: 3 (consumer)
mobile-client   read-only contract (out of workspace)
Integration: e2e-grace CI + staging (CI deploys this exact commit set to staging)
```

### Current state vs. append-only bloat (bad vs. good)

**Bad (append-only diary—balloons across tasks and forces every worker to wade through dead history):**
> **Nov 3:** Considered a `subscription_grace_windows` join table. **Nov 4:** Advisor flagged extra join overhead on `GET /v1/subscriptions`; human approved nullable `grace_until`. Also tried `pg16-dev` DB but tests collided, so moved to `pg16-412`. **Nov 5:** Rebased `orders-api` after hotfix…

**Good (rewritten in place to present truth):**
> **Design:** Nullable `subscriptions.grace_until`; `status` stays `"active"` during grace (legacy v1 enum allowlist). Public webhooks unchanged. Warning banner shows immediately after first failed charge.
> **State:** `orders-api` (`8f1c209`) and `billing-worker` (`9a3f118`) done; `client-web` in progress; integrated review pending.

## 5. Challenge and verify the real outcome

### Advisor & correctness reviewer briefs

> **Advisor (read-only, `orders-api@2c81f0a`):** We need to represent a 72-hour renewal grace period without breaking legacy API clients that require `status: "active"` (`orders-api/docs/client-compat.md:41-58`), keeping migrations backwards-compatible and public webhooks unchanged. Follow `orders-api/AGENTS.md`. I'm considering a separate `subscription_grace_windows` join table queried on every `GET /v1/subscriptions` call. Challenge this before I recommend it: what can we reuse or remove? Is there a simpler, smaller, more robust abstraction? What am I missing? Give me the strongest credible alternative with concrete evidence and tradeoffs.

```text
Role: Correctness reviewer (read-only)
Approved outcome: Issue #412 — 72-hour grace period, daily retries, immediate client banner after first failed charge, unchanged public webhooks, nullable `grace_until` with `status: "active"` during grace.
Integrated commit set: `orders-api@8f1c209`, `billing-worker@9a3f118`, `client-web@4d20e7a`.
Inputs: `orders-api/AGENTS.md`, `billing-worker/AGENTS.md`, `client-web/AGENTS.md`, and each repo's local review skills.
Observed evidence: `<notes-root>/412-grace/artifacts/e2e-grace-v1.log`, `<notes-root>/412-grace/artifacts/grace-banner-staging.png`, `<notes-root>/412-grace/artifacts/412-api/`, migration diff.
Return: Pass/fail verdict per approved requirement, exact commits and logs checked, concrete defects or coverage gaps with file:line pointers, and residual risks.
Stop if: Observed logs don't match the stated commits or integration fixtures cannot be verified.
```

### Proof map by kind of change (illustration, not a template)

Reusable checks (*how to verify*) promote to the repo at wrap-up (generalized to drop initiative handles like `pg16-412` or `grace_until`); initiative-specific rows stay with the initiative.

| Kind of change | Minimum sufficient proof | Expected result | Gotchas | Scope |
|---|---|---|---|---|
| DB migration | Up + down migration on initiative's test DB (here `pg16-412`) with bounded lock timeout + verify `pg_class.relfilenode` unchanged | Metadata-only change; existing rows read back with `grace_until` null, no table rewrite | Test fixtures cache schema; reset DB first | Repo (promote) |
| Subscription API field | `pytest tests/test_v1_contract.py` + local `curl` on `GET /v1/subscriptions` | Contract tests pass; live JSON returns `status: "active"` + `grace_until` | Legacy v1 clients crash on any new `status` enum value | Repo (promote) |
| Retry scheduling | `billing-worker` retry suite | Failed charge queues 3 daily retries, cancels at 72h | Must set `TZ=UTC` or the 72h window flakes | Repo (promote) |
| Warning banner UI | `client-web` component tests + load staging app after failed charge | Banner visible in staging; screenshot saved to `412-grace/artifacts/` | Feature flag `grace_banner_v1` defaults off in staging | Initiative-only |
| Public webhooks (invariant) | Webhook payload snapshot diff | Zero diff on failed-charge and renewal events | Any new top-level field breaks partner parsers | Repo (promote) |

### Green CI vs. observed outcome (bad vs. good)

**Bad (treats passing tests as acceptance):**
> All 48 tests in `client-web` and the `e2e-grace` suite passed. Ready to merge.

**Good (observes the actual deliverable and catches what mocked tests missed):**
> `client-web` unit tests and `e2e-grace` passed, but loading the integrated staging build after a failed renewal showed **no warning banner** (`412-grace/artifacts/grace-banner-missing.png`) because `grace_banner_v1` was left off in staging config while the e2e fixture forced it on. Fixed the staging config oversight to match the approved rollout in `client-web@4d20e7a`, reran `e2e-grace` on the fixed set (`412-grace/artifacts/e2e-grace-v1.log`), re-verified the visible banner (`412-grace/artifacts/grace-banner-staging.png`), and updated the proof-map gotcha.

### Unavailable reviewer fallback

> **Correctness review open (merge held).** The `e2e-grace` suite passed across `orders-api@8f1c209`, `billing-worker@9a3f118`, and `client-web@4d20e7a` (`412-grace/artifacts/e2e-grace-v1.log`), and the staging banner was verified (`412-grace/artifacts/grace-banner-staging.png`), but no independent reviewer was available on this host. Holding merge until a fresh reviewer (human or separate session) verifies the approved outcome against these exact commits and evidence.

## 6. Improve and wrap up

### Periodic workflow-improvement brief

> **Workflow-improvement worker (read-only on repos):** Milestone 1 (`orders-api` and `billing-worker`) wrapped with `client-web` and integration ahead. Review accessible traces, `<notes-root>/412-grace/notes.md`, and `<notes-root>/412-grace/artifacts/` for context/token waste, friction, stale notes, and anything you couldn't work out cold. Propose reversible tweaks or a pruned rewrite of the notes for me to apply, or draft a proposed skill diff for human approval without editing installed skills. If things are running cleanly, say so.

### Graduating recurring friction

- **Manual check → script:** Once workers keep hand-assembling the failed-charge + `curl` + banner check, wrap it in `scripts/verify-grace.sh` and shrink the proof-map entry to that command (committed in an owned repo; kept in `412-grace/` and offered to the team in a shared repo).
- **Recurring review criteria → local skill or checklist:** Distill repeated UX, performance, or domain checks into a small repo-local skill or checklist (committed in an owned repo; proposed to a shared repo, keeping a working copy in `412-grace/` until accepted) and point reviewers at it.

## 7. End-to-end three-repo walkthrough

Issue #412 adds a 72-hour grace period across `client-web`, `orders-api`, and `billing-worker` (keeping public webhooks unchanged), tying §§1–6 together:

1. **Kickoff & investigation:** Start from issue #412's existing plan and each repo's `AGENTS.md`. Confirm writable repos (`orders-api`, `billing-worker`, `client-web` off `main`) vs. read-only (`mobile-client` contract), verify host reach, reserve `pg16-412`, and create untracked `<notes-root>/412-grace/` only for the cross-repo map and proof notes the issue lacks. Dispatch Investigators A and B in parallel and ask the human about banner timing (§2). Read just the 18 lines Investigator B cites (`orders-api/docs/client-compat.md:41-58`) and record the enum constraint in living notes.
2. **Advisor & decision:** Run the advisor (§5), which replaces the join-table idea with a single nullable `grace_until` column. Present both options in decision space; once the human approves `grace_until` and immediate banner display, pin the shared `GET /v1/subscriptions` contract and producer-first merge order (`orders-api` → `billing-worker` → `client-web`) in `412-grace/notes.md`.
3. **Scoped implementation:** Continue Investigator A into implementing `billing-worker` on branch `feat/412-worker` while starting a fresh implementer on `orders-api` (`feat/412-api`, `pg16-412`). When the `billing-worker` implementer hits the `TZ=UTC` flake, add its one-line notes update to the proof map.
4. **Milestone review:** After `orders-api` and `billing-worker` wrap, run the workflow-improvement worker (§6). It recommends a local package cache and flags investigation detail no longer tied to any open decision; try the cache on `client-web`, prune `412-grace/notes.md`, and note the change in your update.
5. **Rebase, integrated check, catch & re-verify:** `orders-api@main` takes an unrelated hotfix, so rebase `feat/412-api` onto `main` (new head `8f1c209`) and update the repo map. Rerun `orders-api` proof-map checks while reusing unchanged `billing-worker` results (`9a3f118`). Run `e2e-grace` via CI/staging across `orders-api@8f1c209`, `billing-worker@9a3f118`, and `client-web@4d20e7a`, verify the staging banner (`412-grace/artifacts/grace-banner-staging.png`), and send the commits and evidence to a fresh correctness reviewer (§5). The reviewer catches a manual-payment path failing to clear `grace_until`; an implementer fixes it in `orders-api@c4d9012`, you update the repo map, rerun `e2e-grace` (`412-grace/artifacts/e2e-grace-v2.log`) and re-verify both banner display and manual-payment clearing in staging (`412-grace/artifacts/grace-banner-v2.png`) against the final commit set, and the reviewer signs off.
6. **Mid-flight scope change:** If the human instead says mid-task *"Actually, emit a new `subscription.grace_started` webhook,"* reopen the advisor critique, human contract approval, implementation, living notes/proof map, and fresh correctness review.
7. **Wrap-up triage:** Propose promoting the generalized `TZ=UTC` gotcha, v1 enum invariant, and any graduated check (such as `scripts/verify-grace.sh` from §6) to the repos; archive the decisions and final commit set to issue #412; clean up merged `feat/412-*` branches (and any initiative worktrees) and release `pg16-412`; and tell the human where `412-grace/` lives if anything in it is worth keeping.
