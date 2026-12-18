---
models: ["gpt-6.3-astra"]
family: OpenAI
summary: Default OpenAI reviewer and cross-checker. Strong on bounded tasks with written context. Watch for lost requirements and inflated severity.
---

Default OpenAI seat for independent review, correctness checking, and cross-checking other families' findings. Extremely competent within crisp bounds—strong at tracing concrete failure paths, state transitions, and cross-component interactions, and useful as an advisor if taken with a grain of salt.

Astra can lose requirements even in short threads, and aggressive compaction compounds the problem. Give it bounded, self-contained briefs with requirements and current state in persistent files or explicit inputs. When leading a review, Astra tends to take on too much itself. Keep assignments bounded and leave independent checks to reviewers.

Watch for **severity inflation** and disproportionate remedies. Ask for a concrete failing sequence across real callers and evidence that would rule it out.

December 2026 · Active default for 6.3. Local experience and a design review confirm strong bug and invariant catches (such as spotting a stale-candidate window during adjudication) alongside short conversational memory/requirement drift and severity inflation seen in [earlier Astra reports](https://www.reddit.com/r/codex/comments/1xz9mrq/the_new_astra_is_so_good_at_code_review_that_its/).
