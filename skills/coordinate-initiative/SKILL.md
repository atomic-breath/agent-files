---
name: coordinate-initiative
description: Lead substantial work across repositories or agents to reduce human cognitive overhead, protect your working context, and prove real outcomes.
disable-model-invocation: true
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

Before coordinating anything, check whether the job actually needs it. If the task is small, clear, and needs no independent review, do and verify it yourself without workers or extra tracking.

Reuse an existing issue, plan, or project record instead of starting a parallel tracker. Agree on the outcome, success criteria, how you'll observe the actual result, dependencies, and the cheapest check that could disprove your riskiest assumption.

For multi-repo work, also pin which repos and base refs are writable vs. read-only context, check what your host's workspace lets you *and* each worker read or write, and confirm where the repos can be tested together. Flag unreachable repos early while keeping independent work moving. Settle shared contracts before parallel implementation, and land compatible producer changes before consumers.

## Protect your context

- **Let the work determine the team.** Spin up as many investigators, implementers, advisors, or reviewers as the task needs, and no more, since every worker adds coordination overhead.
- **Use your host's native project, workspace, and delegation features.** Reach for whatever your harness offers—subagents, delegates, task runners, multi-root or added-directory workspaces, isolated worktrees, agent teams or swarms, or different models for critique and review—without hacking around sandbox boundaries. Workers may collaborate directly through native team or swarm features as long as only compact, verified results come back into your context.
- **Give workers broad investigative access.** Err toward broad investigative tools: repo and history search, local docs, web research, diagnostics, and safe checks.
- **Control writes and give clear bounds.** Scope write access and shared resources separately so parallel writers never collide. Pass each worker the relevant repo rules, local skills, pointers to (or the slice of) living notes they need, exact inputs, required evidence, and stop triggers.
- **Give each initiative its own footprint.** Namespace branches or worktrees, notes and artifacts, and shared test resources (DBs, ports, flags) by a stable handle (issue ID or slug) so concurrent initiatives never collide. If your host binds one repo per project or worker, anchor workers in their own repos, paste cross-repo contract slices into briefs, and hold the cross-repo picture (`repo@sha` integration set, settled contracts, merge order) yourself.
- **Require short, corroborated returns.** Workers report their corroborated finding or outcome, what they checked, exact pointers (files, lines, commits, saved logs or captures), open uncertainties, the next decision or action, and any one-line updates the living notes need.
- **Protect your own reads, using judgment.** Keep bulk files, raw logs, wide diffs, broad searches, and full worker transcripts out of your context. Ask what decision or check a read could change, start narrow (a targeted search or cited line range), and inspect decisive evidence directly when it matters. Leave implementation with a worker if taking over would force you to rebuild their investigation.
- **Check status lightly.** Have workers report completion, blockers, and impacts on other work. When your host supports it, check progress with compact status or a brief check-in instead of reading their transcript, and interrupt promptly to redirect or stop.
- **Fresh by default; reuse with intent.** Start fresh workers for new problems, or continue an existing worker when its live context or hard-won diagnosis saves time.

## Keep living notes

Fresh workers ramp up faster from tight notes on disk than from your thread. When work spans multiple workers, repeated checks, or enough moving parts that you'd otherwise re-explain boundaries, terms, or test commands, keep small living notes instead of relying on chat history.

- **Separate repo knowledge from initiative state.** Durable repo knowledge—`AGENTS.md`, boundaries, shared terms, reusable verification checks (the proof map below), and graduated scripts or skills—lives with each repo. Give **each initiative its own home**, keyed by its handle, for active plan and status, decisions, the `repo@sha` integration set, and *what was verified*.
- **Fit the home to the repo.** In a repo you own, keep the initiative's home beside the code. In shared, corporate, or multi-repo work, put team-facing state in the existing issue (when there is one) and private notes in one per-initiative folder where you can write without polluting commits (outside the repos, or locally excluded if a sandbox restricts writes)—keeping private local paths out of shared issues.
- **One writer; workers propose updates.** You own edits to shared living notes so parallel workers never collide. Give workers pointers when notes live in their checkout—or paste the short slice they need when workers run in isolated worktrees or sandboxes—and have them return one-line proposed updates in their reports.
- **Keep current state, not history.** Rewrite in place and delete what's superseded; git, the tracker, and worker reports already hold history. Keep bulky logs and captures out of the notes and out of Git—save them to disk at a path that survives worker cleanup (or have sandboxed workers return outputs for you to save) and pass pointers.
- **Graduate recurring friction.** When rerunning a check by hand costs more than scripting it, or the same review criteria (UX, performance, domain invariants) keep coming up, turn it into a script or local skill and shrink the proof-map entry down to the command. Commit it in repos you own, or propose it to the team in shared repos.

## Protect the human's attention and keep them in decision space

The human's attention and cognitive load are scarce. They may be juggling other work, switching back into this thread cold, or have skimmed the last update. Make every update and question easy to grasp in seconds without opening code or reading prior tool output.

- **Orient them fast.** At kickoff, on meaningful changes, and during long quiet stretches, lead with status (**continuing**, **blocked**, or **waiting on you**), then briefly state the goal, what is done, what is active, and what is next—explaining only the new detail needed right now.
- **Bring consequential choices to them; never silently decide them.** Look up facts and handle routine details inside the agreed direction, but pause affected work for their call on user-facing behavior, shared contracts, persistent data, scope, meaningful architecture, or rollout risk (including the initial approach). A strong recommendation is not a reason to skip asking; don't re-ask decisions already explicitly settled, and ask briefly with your default—batched with other open calls when possible—whenever you're unsure whether a choice matters to them.
- **Ask in decision space, not implementation detail.** Never surface after minutes of deep digging with a low-level technical question they lack context to answer. First bring them up to speed at their level, anchored to the original goal, then reframe the choice around the outcomes and practical tradeoffs they care about. Give viable options, your recommendation (biased toward the minimal, robust, complete solution) and why, and what their answer unlocks. Keep safe independent work moving while they decide.

## Review and verify honestly

- **Advisor (before recommending a consequential design):** Ask a fresh, read-only advisor to challenge your proposed approach while it can still change. Share the goal, constraints, and evidence access, and ask: *What can we reuse or remove? Is there a simpler, smaller, more robust abstraction? What am I missing?* Ask for the strongest credible alternative and its tradeoffs.
- **Correctness reviewer (after implementation):** For substantial or consequential changes, or whenever the human or repo requires independent review, use a fresh, read-only reviewer who neither built the change nor shaped the design. Have them verify the approved outcome against the exact integrated commits, builds, fixtures, and observed evidence.
- **Verify proportionately with a proof map.** Organize checks by *kind of change* (not by task or date): for each change type, record the minimum sufficient command or scenario, the expected result, and non-obvious gotchas. Prefer existing test runners and CI, reuse passing checks whose inputs have not changed, and never treat single-worker checks as integrated acceptance.
- **Verify the actual outcome, not just green tests.** Passing unit tests and CI are evidence, not acceptance. Exercise and observe the real deliverable—rendered UI, CLI output, API response, or migrated data—at the pinned `repo@sha` integration set wherever all participating commits run together (combined checkout, CI, or staging; delegate to an integration worker if you can't reach every repo). Save captures and logs to disk and pass pointers.
- **Diagnose repeated failures instead of retrying blindly.** Separate product bugs, test bugs, and missing evidence, and pick a next check that distinguishes plausible causes.
- **Keep gates honest when things shift.** If the approach or scope changes materially, reopen the affected human decision, advisor critique, and correctness review, not just the tests. If your host cannot run subagents or an independent reviewer, keep your own reads narrow and leave any required independent review open rather than approving your own work.

## Improve the workflow as it runs and wrap up cleanly

- **Run a periodic workflow-improvement review.** After the first substantial milestone (if work remains), at major phase boundaries, or after costly rework, run a fresh worker to examine how the task is going (lead context load, token usage, rework, friction) and check whether living notes are stale, bloated, or missing anything a fresh worker couldn't figure out cold.
- **Let the lead apply or undo tweaks.** The review worker can propose small, reversible tweaks to your task instructions (or a pruned rewrite of living notes)—you decide whether to try them, note material changes to the human, and undo them if they don't help. For recurring issues, it can draft proposed edits to this skill for the human's approval without modifying installed or published skills directly.
- **Wrap up clearly.** When finishing, report what changed, what passed (with exact commits and logs), what remains unverified, and any reviews that could not run independently. **Promote** durable truths, proof-map rows, and graduated scripts into the repo (or propose them in shared repos); **archive** decisions and the outcome summary to the tracker (when there is one); and **clean up** the initiative's worktrees, branches, and reserved test resources (or say what you left running).

Read [`references/working-examples.md`](references/working-examples.md) for worker briefs and returns, decision-space questions, bounded reads, per-initiative living notes across single- and multi-repo hosts, a proof map by kind of change, outcome verification, graduating recurring checks, and an end-to-end multi-repo walkthrough.
