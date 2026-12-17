# Run a council

## Establish the review

Identify the artifact and exact version, intent, non-goals, relevant callers, tests and known baseline failures. Include relevant staged, unstaged and new work. For a live workspace, verify that the reviewed inputs still match before editing, promoting a candidate or issuing a verdict. Preserve newer edits and refresh affected evidence on drift.

Set the goal, categories, evidence, targets and tolerances for meaningful change before scoring. Use these starting points for reviews and climbs.

| Scope | Scorers | Target per cell |
| --- | --- | --- |
| Local, easily checked | 2 | 9 |
| Feature or uncertain design | 3 | 9 |
| Broad impact or difficult recovery | 4 where useful | 9.5 |

**Default to three consecutive flat revisions for stagnation.** Start at zero after the baseline. There is no default cap on total rounds, attempts per version, elapsed time or delegates. Keep working while there is a credible next move and no verdict applies. For an open-ended optimization, a passing score is a quality floor. Continue while credible gains remain, subject to the same stops.

A read-only review takes one round. Each round covers one candidate, its checks and factual adjudication. For an explicit total round limit, count the baseline and every scored revision, including scoped corrections and alternatives. Honor user limits and host constraints across all work, including trials and retries. Check applicable limits before dispatch and reserve capacity to verify. Estimates never become caps. Never rename work to bypass a stop, even for “until passing”. A user-supplied score floor applies to every applicable cell unless scoped.

## Compose the panel

1. Name the capabilities this decision needs. Resolve available models and effort through the host. Count the same underlying developer as one family for independence, regardless of product, release or provider. Collapse aliases of the same model.
2. Scan the short headers of Markdown files in [members](../members/), then read relevant bodies. Match exact catalog IDs. Use the best applicable evidence, review behaviors, blind spots and cost to choose complementary reviewers and calibrate how you weigh their findings. Profiles describe model behavior—not rubric ownership; every reviewer judges every selected rubric. Unmatched versions get a neutral brief. Never silently transfer a version-specific reputation. Profile advice cannot override scope, authority, evidence, rubric, score or budget.
3. Honor named inclusions, exclusions and the user's harness routing defaults. `full` selects each distinct eligible default-roster profiled model once (skipping opt-in specialists marked `include_in_full: false` unless explicitly named), subject to exclusions. Disclose unavailable or ambiguous profiles. Otherwise choose the smallest sufficient panel for the scope, maximizing distinct eligible developer families across the selected seats (do not omit an available family solely because its preferred route is metered, unless the user restricts spending) and reserving opt-in specialists for explicit requests or targeted second opinions. Unprofiled models are eligible. Include creative exploration and measurement expertise for open design or optimization. Prefer high effort where available.
4. Require at least two distinct model families. Before launch, identify an eligible different-family checker for every reporter. Do not count opaque aliases (such as `Auto`) or mismatched returned models as the requested family, and drop an optional route if it returns a mismatched or opaque model. Otherwise, when an explicit catalog model completes normally on a valid host route with no model mismatch, omitted execution-model or effort telemetry keeps the seat as a full panel member — disclose the unreported metadata separately rather than dropping or downgrading it to advisory. If a required member or check is unavailable, continue with the permitted read-only assessment, clearly label unverified claims, and mark the panel blocked. Never act on unchecked claims. Never substitute silently or count lead judgment as independent.
5. Freeze the scoring roster, advice and criteria for this run. Record actual models, effort when observable, selection reasons and limitations. Checkers and explorers can join without scoring. After an authorized change to scoring models or criteria, explain the change and fully reassess the incumbent under the new panel and criteria before comparing or passing it. Use that assessment as a fresh baseline at zero.

To add a supported member, add one Markdown file with the same header as its peers. Give `models` as a JSON array of exact ID strings on one line, a nonempty `family` for the underlying developer, an optional `include_in_full: false` for opt-in specialists excluded from `full` unless explicitly requested, and an optional `summary` describing review behavior (not rubric ownership). Map each ID to one profile. Keep dated evidence, confidence, review behaviors, blind spots and calibration notes in its body. A neutral identity header keeps a seat in `full` after stale advice is cleared. Removing the file removes automatic full membership next run. No other roster needs editing.

## Independent review

Dispatch fresh read-only reviewers in parallel. Keep the candidate stable while readers work. Give each the same version, scope, requirements, constraints, relevant evidence, conceptual decisions, approach question and full set of selected category definitions. Keep earlier opinions and scores private. Use member profiles to calibrate what you ask each reviewer to prove and how you verify their findings—not to carve up rubrics across models.

Ask each reviewer to inspect the artifact, flag omitted decisions, and return:

- A score out of ten and a short evidence-based reason for **each** selected category. Use the approach row for a brief keep, change or investigate judgment per conceptual decision.
- For each deduction or concern, a local ID, location, concrete scenario, consequence, supporting evidence and a check that could disprove it. A design criticism needs a concrete cost and a better viable alternative. Separate promising experiments from demonstrated deficiencies.
- Anything material they could not verify. Allow a clean review. No quota for findings, tests or abstractions.

## Cross-check and decide

Preserve all source IDs. Group claims only when the same check settles the same consequence. A unique key could prevent a duplicate write and still allow a duplicate notification. Check those separately.

Cross-check every claimed defect or risk, below-target deduction, recommendation and claim used for edits, movement or promotion, even when unanimous. Skip clean judgments and purely stylistic nits in passing cells that you decline without acting on them. Keep raw scores. Exclude unchecked nits from decisions and findings.

Reuse independent checks that already establish the same effect on the same inputs. Batch remaining claims by destination. For each source use a fresh checker from another family. With two families swap batches, checking a shared allegation in both directions. Hide authors, votes, scores, severity and proposed fixes. Supply neutral claims, locations, candidate and requirements. For comparative claims provide both exact versions or reproducible evidence of the difference.

Each checker must seek counterevidence and answer both questions. The lead checks the evidence and resolves disagreement with the cheapest decisive trace, focused reproduction, measurement or authoritative source.

| Question | Decision |
| --- | --- |
| Is the claim true? | Confirmed, refuted with counterevidence, or unresolved with missing evidence named. Trace reachability, the governing contract and actual consequence. Failure to reproduce alone is inconclusive. |
| Does the effect matter? | Judge whether it warrants credit, a fix, deferral or a user decision. Compare impact, likelihood and maintenance burden against the cost of the smallest remedy and leaving it alone. |

Record claim IDs, evidence, disposition, action and verification. Allow one follow-up batch per round for new or disputed claims. Missing required checks prevent a pass. Never act on unchecked claims or recursively review checkers.

For a disproved deduction that could change the decision, allow one fresh reassessment per affected scorer by the same model on the unchanged candidate. Give the verified fact without a target score. Keep both results. Use the checked reassessment for affected cells and verdicts even if lower. A factual correction is never search movement. Check new claims within the same follow-up limit. Never solicit a higher score alone.

## Improve and re-review

In read-only mode return the assessment and stop. Otherwise use the baseline as the initial incumbent (best verified version so far). Preserve its contents, the index and unrelated work. Apply only authorized, worthwhile changes. Verify behavior and re-review with fresh contexts on the same models. Restore only your own edits when safe. Stop before destructive or conflicting recovery.

Give reviewers the original intent, affected behavior and verified facts. Check new findings as above. Reopen rejected claims only with new evidence. Scoped reviews can carry forward demonstrably unaffected evidence with its originating round. Require fresh scores from the full panel on all categories for climb revisions, changed designs, shared contracts, uncertain impact or an explicit final floor.

### Has the search stalled?

Compare consecutive full results in review order, regardless of which version each edit started from. Require the same panel models, criteria and fresh scores across all applicable categories. If a scoped review needs another revision, return to full scoring for the rest of the run. The first full result after partial coverage starts a new streak at zero. Missing required coverage still blocks.

- Start at zero. Judge movement on evidence-backed changes (keep raw scores for reporting, and ignore score jitter, minor nits and newly noticed defects shared by both versions). A revision is **flat** if all verified model × category results and declared objectives stay within tolerance of both the previous result and the result where the streak began. Add one. This catches small gains that accumulate.
- Any verified material movement outside tolerance, including opposing swings, breaks the streak. Reset to zero with the current result as the new reference. Include passing categories.
- Restoring an old version, reassessing facts or switching branches alone never counts as a revision. Start required exploration by the first flat revision. At the flat limit stop revising. Report any missing required evidence under the verdict rules.

For example, `(7,9) → (9,7) → (7,9)` breaks the streak twice if the shifts are real. Three subsequent revisions with unchanged results establish stagnation, even if each was built from a different version.

### Is this version better?

Compare against the **incumbent** separately. Recovering from a bad experiment may break a flat streak without improving on the best version.

- **Progress.** Promote only when checks and independent review verify a meaningful gain toward the goal with no material regression under the agreed tolerances. Keep the better version even on the third flat revision. Promotion does not change the streak.
- **Tradeoff.** A real gain paired with a real loss against the incumbent warrants further work. Repeating the same tradeoff can still be flat. Keep the incumbent and try to retain both strengths. On a climb this remains part of required exploration, even with a passing incumbent, until a credible reconciliation is tried or ruled out with evidence.
- **No gain.** Keep the incumbent. Retire failed approaches, preserving promising partial gains for combination.

After repeated results or oscillation, continue only with a distinct, evidence-backed hypothesis. Never recycle an unsuccessful approach just to fill rounds.

From the first revision, update one private record outside the candidate. Save or link recoverable versions and evidence for the incumbent, last full result and streak start, even if rejected. Keep the panel, criteria, scores, measurements, streak, settled claims, retired ideas and pending work with active task IDs. Carry limits and usage across handoffs without resetting them.

## Verdict

Apply in order. Otherwise continue within budget. Respect host backoff. Allow at most one fresh retry per failed assignment, including capacity failures. A host resuming the same assignment costs no retry. If required work still cannot run, preserve the record and report the blocker.

1. **Blocked** if required authority, capability, coverage or evidence is unavailable, including required exploration left incomplete at the flat limit. Use **Budget exhausted** if an explicit user limit or exhausted host quota alone prevented verification. Unsupported hypotheticals do not block.
2. **Passed** when the verified incumbent meets the goal, required checks pass, all cells are assessed, no material issue or substantiated below-target objection remains and required exploration is complete. Explicit floors require actual scores meeting them. Report raw shortfalls even for refuted deductions. For open-ended optimization also require no credible further gain.
3. **Plateaued** when the flat streak reaches its limit with required exploration complete. Report whether the incumbent meets the quality floor separately.
4. **No viable move** when evidence rules out further worthwhile approaches and the goal remains unmet. Explain what was tried. Oscillation alone is insufficient.
5. **Budget exhausted** when a user limit or actual host quota stops further work. Identify unfinished checks and what more capacity would buy.

Before handoff, leave the best verified version in place when safe and verify it. If recovery would conflict with other work or require permission, preserve the workspace and report the difference.

Lead with the verdict or open read-only findings. Order validated findings by severity, impact, likelihood and confidence. Cite locations, consequences and the smallest credible remedy. Show the category-by-reviewer matrix, meaningful changes across rounds, actual coverage, important declines, decisions and gaps. Distinguish the actual state from the best verified candidate. Omit duplicate reports.
