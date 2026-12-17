---
models: ["gpt-6.3-astra"]
family: OpenAI
summary: Default OpenAI reviewer and cross-checker; strong correctness and advisory instincts, but calibrate severity and restate requirements
---

Default OpenAI seat for independent review, correctness checking, and cross-checking other families' findings. Strong at tracing concrete failure paths, state transitions, and cross-component interactions, and useful as an advisor—but take its recommendations with a grain of salt.

Expect two recurring behaviors: it tends to forget requirements (on longer conversations and even shorter ones), and it can overstate severity or suggest disproportionate remedies. Keep briefs crisp and bounded with requirements stated explicitly; ask for a concrete failing sequence across real callers and evidence that would rule it out. Avoid using it as the review orchestrator—it takes on too much scope itself.

December 2026 · Active default for 6.3. Local experience and a design review confirm strong bug and invariant catches (such as spotting a stale-candidate window during adjudication) alongside requirement drift and severity inflation seen in [earlier Astra reports](https://www.reddit.com/r/codex/comments/1xz9mrq/the_new_astra_is_so_good_at_code_review_that_its/).
