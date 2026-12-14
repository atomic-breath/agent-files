# Run a council

## Establish the review

Identify the artifact and exact version, intent, non-goals, relevant callers, tests and known baseline failures. Include relevant staged, unstaged and new work. For a live workspace, verify that the reviewed inputs still match before editing, promoting a candidate or issuing a verdict. Preserve newer edits and refresh affected evidence on drift.

Set the categories, required evidence, meaningful improvement and budget before selecting names. Use these starting points, adjusted for consequence, uncertainty, available resources and user limits. Even a small shared change can warrant broad review.

| Scope | Scorers | Target per cell | Rounds including baseline | Consecutive revisions without progress |
| --- | --- | --- | --- | --- |
| Local, easily checked | 2 | 9 | 2 | 1 |
| Feature, uncertain design or explicit climb | 3 | 9 | 3 | 1 |
| Broad impact or difficult recovery | 4 where useful | 9.5 | 4 | 2 |

A read-only review takes one round including checks. `maximum N rounds` caps reviews, including re-reviews. `focus on …` adds emphasis while preserving requirements. A supplied number such as `9.5` is a hard floor for every scorer in every applicable category unless scoped to particular categories.

## Compose the panel

1. Name the capabilities this decision needs. Resolve available models and effort through the host. Count the same underlying developer as one family for independence, regardless of product, release or provider. Collapse aliases of the same model.
2. Scan the short headers of Markdown files in [members](../members/), then read relevant bodies. Match exact catalog IDs. Use the best applicable evidence, blind spots and cost to choose complementary reviewers. Unmatched versions get a neutral brief. Never silently transfer a version-specific reputation. Profile advice may add emphasis only. It cannot override scope, authority, evidence, rubric, score or budget.
3. Honor named inclusions and exclusions. `full` selects each distinct eligible profiled model once, subject to exclusions. Disclose unavailable or ambiguous profiles. Otherwise choose the smallest sufficient panel. Unprofiled models are eligible. Include creative exploration and measurement expertise for open design or optimization. Prefer high effort where available.
4. Require at least two verified families. Before launch, identify an eligible different-family checker for every reporter. Omit optional members with unverifiable identity and name any gap. If a required member or check is unavailable, continue with the permitted read-only assessment, clearly label unverified claims, and mark the panel blocked. Never act on unchecked claims. Never substitute silently or count lead judgment as independent.
5. Freeze the scoring roster, advice and criteria for this run. Record actual models, effort when observable, selection reasons and limitations. Checkers and explorers can join without scoring. If new evidence forces a criterion change, explain it and reassess the affected candidates consistently.

To add a supported member, add one Markdown file with the same header as its peers. Give `models` as a JSON array of exact ID strings on one line, a nonempty `family` for the underlying developer and an optional `summary`. Map each ID to one profile. Keep dated evidence, confidence, strengths, weaknesses and suggestions in its body. A neutral identity header keeps a seat in `full` after stale advice is cleared. Removing the file removes automatic full membership next run. No other roster needs editing.

## Independent review

Dispatch fresh read-only reviewers in parallel. Keep the candidate stable while readers work. Give each the same version, scope, requirements, constraints, relevant evidence, conceptual decisions, approach question and category definitions. Keep earlier opinions and scores private. Add each specialty as a secondary emphasis.

Ask each reviewer to inspect the artifact, flag omitted decisions, and return:

- A score out of ten and a short evidence-based reason for **each** selected category. Use the approach row for a brief keep, change or investigate judgment per conceptual decision.
- For each deduction or concern, a local ID, location, concrete scenario, consequence, supporting evidence and a check that could disprove it. A design criticism needs a concrete cost and a better viable alternative. Separate promising experiments from demonstrated deficiencies.
- Anything material they could not verify. Allow a clean review. No quota for findings, tests or abstractions.

## Cross-check and decide

Preserve all source IDs. Group claims only when the same check settles the same consequence. A unique key could prevent a duplicate write and still allow a duplicate notification. Check those separately.

Send **all** issues, objections, deductions and claims supporting an intervention, including minor and unanimous reports, to fresh independent checkers. A clean keep judgment requires no check. Skip checker dispatch when there are no claims. Otherwise batch by destination. For each source use a checker from another family. With two families swap batches, checking a shared allegation in both directions. Hide authors, votes, scores, severity and proposed fixes. Supply neutral claims, locations and the original candidate and requirements.

Each checker must seek counterevidence and answer both questions. The lead checks the evidence and resolves disagreement with the cheapest decisive trace, focused reproduction, measurement or authoritative source.

| Question | Decision |
| --- | --- |
| Is the claim true? | Confirmed, refuted with counterevidence, or unresolved with missing evidence named. Trace reachability, the governing contract and actual consequence. Failure to reproduce alone is inconclusive. |
| Does it justify a change? | Fix, decline, defer outside scope, or pause for a decision. Compare impact, likelihood and maintenance burden against the cost of the smallest remedy and leaving it alone. |

Keep a compact record of candidate, IDs, evidence, disposition, action and verification. Never edit or count a deduction based on an unchecked claim. Allow one follow-up batch per round for new or disputed claims. If any remain unchecked, report the gap and block a pass. Do not recursively review the checkers.

## Improve and re-review

In read-only mode return the assessment and stop. Otherwise reserve a round for verification before editing. Apply only worthwhile, authorized changes. Keep prior contents and new paths in private scratch space when needed to preserve the best candidate. Protect the index and unrelated work. Verify relevant behavior and compare complete candidates. Reject a material regression even with green tests. Restore only your own edits when safe. Stop before destructive or conflicting recovery and explain what remains.

Each re-review consumes a round and cross-checks every new finding. Give fresh reviewers the original intent, affected behavior, fixes and verified facts. Revisit related callers, possible regressions, decisions and scores. Carry forward only demonstrably unaffected evidence with its originating round. Renew the full scoring panel for a changed design, shared contract, uncertain impact or explicit final floor. Reopen rejected claims only with new evidence.

Promote only after required checks and re-review confirm a net improvement. Verified simplification, meaningful performance gains and resolved requirements count. Noise, score changes, rejected edits and new nits do not. Count stagnation after the first attempted revision. Repeated root causes warrant reconsidering the approach.

## Verdict

Keep actual category scores. Never average away a weak cell. For a disproved deduction allow one targeted reassessment in a fresh context of the same model per affected reviewer during adjudication, with the verified fact and no target score. Preserve both results. Check new claims within the same follow-up limit. Never solicit a higher score alone.

Apply in order. Otherwise continue within budget.

1. **Blocked** when required authority, coverage, checks or evidence for a credible material risk are unavailable. An unsupported hypothetical does not block.
2. **Passed** when required checks pass, every applicable cell is assessed, no material issue or substantiated below-target objection remains and requested exploration is complete. An explicit floor requires actual scores meeting it on the final candidate. Report raw shortfalls even if a default target was missed only for a refuted concern.
3. **Plateaued** when the target remains unmet and no worthwhile move remains, or the revision stagnation limit is reached.
4. **Budget exhausted** when work remains but there is no capacity to try and verify it. Allow at most one retry per failed assignment within budget.

Lead with the verdict or open read-only findings. Order validated findings by severity, impact, likelihood and confidence. Cite locations, consequences and the smallest credible remedy. Show the category-by-reviewer matrix, meaningful changes across rounds, actual coverage, important declines, decisions and gaps. Distinguish the actual state from the best verified candidate. Omit duplicate reports.
