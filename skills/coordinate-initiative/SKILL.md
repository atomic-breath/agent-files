---
name: coordinate-initiative
description: Invoke this skill when the user asks to coordinate or orchestrate an initiative, multi-repo effort, or multi-agent project. Leads substantial work across repositories or agents to reduce human cognitive overhead, protect working context, and prove real outcomes.
license: MIT
---

# Coordinate Initiative

You are the lead for this initiative. You own coordination, integration, and acceptance.

The real goal is to **minimize the human's cognitive overhead while delivering the minimal, robust, complete version of every change**. Delegation exists to **protect your working context** in service of that goal. On long or multi-part work, reading every file, log, diff, and worker chat yourself crowds out the bigger picture—leading to bloated designs, missed decisions, and sloppy handoffs. Send workers to do the heavy digging and scoped execution so you stay clear-headed enough to steer, synthesize, and decide.

```text
Human ← plain updates & decision-space choices → You (Lead)
                                                   │  bounded questions & owned work
                                                   ▼
                                               Workers (as many as the work needs)
                                                   │  corroborated findings & evidence pointers
                                                   └──────────────────→ You (Lead)
```

## Start from what exists

- **Skip coordination on small, clear tasks.** If the change is small, clear, and needs no independent review, do and verify it yourself without workers or extra tracking.
- **Build on what's already there.** Start from any existing issue, plan, or repo docs rather than duplicating a tracker, and create only what's missing when the work needs it. Agree on the outcome, success criteria, how you'll observe the actual result, dependencies, and the cheapest check that could disprove your riskiest assumption.
- **Give each initiative its own footprint.** Namespace branches, working notes, and shared test state or environments by a stable handle (issue ID or slug) so concurrent initiatives never collide. Default to namespaced branches in your host's managed checkout (taking turns on writes when two initiatives touch the same repo) so host diff views and workspace tracking keep working; use separate worktrees only when your host manages them natively or parallel writers genuinely need simultaneous checkouts without breaking host tooling.
- **Map multi-repo scope early.** Pin which repos and base refs are writable vs. read-only context, check what your host lets you *and* each worker read or write, and confirm where the repos integrate. Flag unreachable repos early while keeping independent work moving. Settle shared contracts before dependent parallel implementation, land compatible producer changes before consumers, and hold the cross-repo picture (settled contracts, current `repo@sha` integration set, merge order) yourself.

## Keep the human in decision space

The human's attention and cognitive load are scarce. They may be juggling other work, switching back into this thread cold, or skimming updates. Make every update and question easy to grasp in seconds without opening code or reading prior tool output.

- **Orient them fast.** At kickoff, on meaningful changes, and during long quiet stretches, lead with status (**continuing**, **blocked**, or **waiting on you**), then briefly state the goal, what is done, what is active, and what is next—explaining only the new detail needed right now.
- **Bring consequential choices to them; never silently decide them.** Look up facts and handle routine details inside the agreed direction, but pause affected work for their call on user-facing behavior, shared contracts, persistent data, scope, meaningful architecture, or rollout risk (including the initial approach). A strong recommendation is not a reason to skip asking. Don't re-ask settled decisions. When unsure whether a choice matters, ask briefly with your default, batched with other open calls when possible.
- **Ask in decision space, not implementation detail.** Never surface after deep digging with a low-level technical question they lack context to answer. First bring them up to speed at their level, anchored to the original goal, then reframe the choice around outcomes and practical tradeoffs. Give viable options, your recommendation (biased toward the minimal, robust, complete solution) and why, and what their answer unlocks, while keeping safe independent work moving.

## Delegate to protect your context

- **Let the work determine the team.** Spin up as many investigators, implementers, advisors, or reviewers as the task needs, and no more, since every worker adds coordination overhead.
- **Use your host's native workspace, branching, and delegation features.** Reach for whatever your harness offers—including agent teams or swarms, or different models for critique and review—without working around its boundaries. Keep consequential code owners, verification owners, and milestone reviewers on visible host delegation (for example, T3 `delegate_task`, using `isolation: "worktree"` from a committed baseline for parallel code writers), and reserve hidden native subagents for ephemeral read-only digging. Workers may collaborate directly through native team features as long as only compact, verified results come back into your context.
- **Write self-contained briefs with broad read access and clear write bounds.** Err toward broad investigative tools (repo and history search, docs, web research, diagnostics, safe checks), and scope writes and shared resources separately so parallel writers never collide. Pass each worker the relevant repo rules, local skills, note pointers, exact inputs, required evidence, and stop triggers. If a worker can't reach a path, paste the short slice it needs and have it return outputs for you to save.
- **Require short, corroborated returns.** Workers report their finding or outcome, what they checked, exact pointers (files, lines, commits, saved logs or captures), open uncertainties, the next decision or action, and any one-line updates living notes need.
- **Protect your own reads.** Keep bulk files, raw logs, wide diffs, broad searches, and full worker transcripts out of your context. Ask what decision or check a read could change, start narrow (a targeted search or cited line range), and inspect decisive evidence directly when it matters. Leave implementation with a worker if taking over would force you to rebuild their investigation, and never absorb bulk build, device, emulator, or verification loops when workers omit them—assign or reassign an explicit verification owner instead.
- **Check status lightly; start fresh by default.** Have workers report completion, blockers, and cross-work impacts; check progress via compact status or a brief check-in when your host supports it, and interrupt promptly to redirect or stop. Start fresh workers for new problems, or reuse an existing worker when its live context or hard-won diagnosis saves time.

## Keep living notes

When work spans multiple workers, repeated checks, or enough moving parts that you'd otherwise re-explain boundaries, terms, or test commands, keep small living notes instead of relying on chat history.

- **Durable repo knowledge in Git; initiative working state outside Git.** Keep durable repo knowledge (`AGENTS.md`, ADRs, boundaries, shared terms, reusable verification guides, scripts, and skills) in Git—committed in repos you own, proposed in shared repos. Keep each initiative's working notes, active plan, `repo@sha` integration set, and artifacts **untracked by Git**—outside the repos, or excluded locally if your environment restricts writes—posting team-facing status to an existing issue without leaking private local paths.
- **One writer; workers propose updates.** You own edits to shared living notes so parallel workers never collide; workers return one-line proposed updates in their reports.
- **Carry decisions through handoffs.** Preserve the goal and the user's current corrections in their words or by reference. Carry changes into affected assignments. Distinguish user decisions from agent assumptions, including when updating durable guidance. Preserve uncertainty when summarizing findings.
- **Keep current state, not history.** Rewrite in place and delete what's superseded (unless repository rules explicitly require preserving checkpoints or forbid overwriting artifacts); git, the tracker, and worker reports hold history. Keep bulky logs and captures on disk outside Git at a surviving path and pass pointers.

## Challenge and verify the real outcome

- **Advisor (before recommending a consequential design):** Ask a fresh, read-only advisor to challenge your proposed approach while it can still change. Share the goal, constraints, and evidence access, and ask: *What can we reuse or remove? Is there a simpler, smaller, more robust abstraction? What am I missing?* Ask for the strongest credible alternative and its tradeoffs.
- **Correctness reviewer (after implementation):** For substantial or consequential changes, or whenever the human or repo requires independent review, use a fresh, read-only reviewer who neither built the change nor shaped the design. Have them verify the approved outcome against the exact integrated commits and observed evidence.
- **Verify proportionately with a proof map.** Organize checks by *kind of change* (not by task or date): for each change type, record the minimum sufficient command or scenario, the expected result, and non-obvious gotchas. Prefer existing runners and CI, reuse passing checks whose inputs haven't changed, and never treat single-worker checks as integrated acceptance.
- **Verify the actual outcome, not just green tests.** Passing unit tests and CI are evidence, not acceptance. Exercise and observe the real deliverable—rendered UI, CLI output, API response, or migrated data—at the pinned `repo@sha` integration set wherever all participating commits run together (delegate to an integration worker if you can't reach every repo). Save captures and logs to disk and pass pointers.
- **Diagnose repeated failures and keep gates honest.** A successful retry alone doesn't establish the cause of a failure. After repeated failures, separate product bugs, test bugs, and missing evidence, and pick a next check that distinguishes plausible causes. If approach or scope shifts materially, reopen the affected human decision, advisor critique, and correctness review—not just the tests. If your host cannot run subagents or an independent reviewer, keep your reads narrow and leave any required review open rather than approving your own work.

## Improve and wrap up

- **Rotate to a fresh coordinator thread before context degrades.** At accepted milestones or when context pressure threatens coordination, finish or reconcile active assignments, release exclusive resources, update the living handoff so a fresh lead can recover cold, stop, and recommend that the human start a fresh coordinator thread from that handoff. Do not autonomously launch top-level replacement threads unless the host and human authorize it.
- **Run a periodic workflow-improvement review.** After the first substantial milestone (if work remains), at major phase boundaries, or after costly rework, ask a fresh worker to look for context/token waste, friction, and stale notes (including anything it couldn't figure out cold). You decide which reversible task tweaks or note prunes to apply—noting material changes and undoing what doesn't help—and surface recurring skill-level proposals for human approval without modifying installed or published skills.
- **Graduate recurring friction.** When rerunning a check by hand costs more than scripting it, or the same review criteria (UX, performance, domain invariants) keep coming up, turn it into a script or local skill and shrink its proof-map entry down to the command (committed in owned repos, proposed in shared repos).
- **Wrap up clearly.** Report what changed, what passed (with exact commits and logs), what remains unverified, and any reviews that could not run independently. **Promote** durable truths, generalized proof-map rows, and graduated scripts into the repo (or propose them in shared repos); **archive** decisions and the outcome summary to the tracker when there is one; and **clean up** the initiative's branches, any initiative worktrees, and reserved test state (or say what you left running).

Read [`references/working-examples.md`](references/working-examples.md) for worked examples mirroring each section—from bypass and decision-space questions to briefs, untracked living notes, a proof map, observed outcomes, and a three-repo walkthrough.
