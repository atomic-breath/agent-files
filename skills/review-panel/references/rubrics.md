# Choose the questions that matter

Always evaluate the approach and whether the work satisfies the request. Add the categories that can change this decision. Agree on observable evidence and the target for each before reviewing. Separate different risks and combine questions that would measure exactly the same thing. Add task-specific criteria where needed.

Use 10 for no worthwhile improvement identified, 9–9.5 for minor tradeoffs, 8 for worthwhile work remaining and 7 or below for material deficiencies. A category outside the task is N/A. A relevant category lacking evidence is unassessed. Neither earns points. One problem affects multiple rows only for distinct demonstrated consequences. Hard requirements remain binding at any score.

## Approach and correctness

- **Approach suitability.** Group decisions by what can independently be kept, replaced or removed. A cache spread across six files may be one decision. A cache and retry policy in one file are two. Apply the entrypoint question to each, including missing requirements. Compare doing nothing, deleting work, reusing an existing capability and changing the approach. Show why the choice wins. Do not invent an alternative to fill a row.
- **Correctness.** Trace real callers, inputs, failure paths, lifecycle, ordering and externally visible behavior against the request. Distinguish existing defects from introduced regressions. For plans, examine whether following the steps can still miss the outcome.

## Design and economy

- **Coupling.** Name an independent change and trace what else must change with it. Look for duplicated knowledge, hidden assumptions and unnecessary dependencies. A model name embedded in generic scheduling makes a model upgrade a workflow edit. Extra indirection that merely hides imports earns no credit.
- **Separation of responsibilities.** Identify who owns each decision and invariant. Can policy, execution and verification change for their own reasons? Two independent places deciding whether a review passes create competing authority. Clear ownership can fit in one file. Splitting a file alone earns no credit.
- **Abstraction quality.** What complexity, invariant, lifecycle or boundary does the abstraction actually own? A single caller can justify it. Question pass-through layers, speculative extension points and leaky contracts.
- **Simplicity.** Could a maintainer explain a shorter complete solution? Examine the fundamental design before tuning individual expressions.
- **Minimal complexity.** Look for avoidable states, flags, branching, conversions, synchronization and special cases. Remove unnecessary work down to the statement level.
- **Readability.** Can a reader follow the ordinary path and recognize exceptional behavior? Prefer clear names and visible control flow. Keep explanations of surprising constraints. Remove narration and needless ceremony.
- **Minimal change.** Identify churn unrelated to the goal. Prefer the smallest sufficient change. A larger approved replacement may eliminate more complexity than repeated patches.
- **Reuse and repository fit.** Inspect nearby callers, conventions, helpers, configuration and dependencies. Explain a concrete mismatch before adding another mechanism. Avoid forcing unrelated concepts together to remove superficial duplication.
- **Build versus buy.** For significant new machinery compare existing capabilities, platform support, a library or service and custom code. Weigh fit, integration, ownership, upgrades, external dependencies, cost and exit burden. Verify consequential claims about candidate products.

## Performance and verification

- **Performance.** Optimize the user-relevant workload under behavior, resource and maintainability constraints. Split latency, throughput, memory or other independent objectives when they conflict. Check actual bottlenecks and regression limits. Use [exploration](exploration.md) for comparisons. An unmeasured speedup is a hypothesis.
- **Useful tests.** Choose the smallest observable system boundary where the failure is real. Would the test fail if the behavior broke and survive an equivalent refactor? Show that with a focused reproduction or controlled negative case where practical. A retry test should observe the outcome of a repeated request, including relevant side effects. Reject brittle mock choreography, assertions that duplicate the implementation, and redundant coverage. Narrow polish or an exotic edge can be sufficiently verified without a permanent new test.
