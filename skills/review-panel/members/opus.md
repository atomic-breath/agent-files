---
models: ["claude-opus-5-5"]
family: Anthropic
summary: Reliable Anthropic reviewer; a bit verbose and can miss legitimate bugs, so pair with another family for correctness
---

Reliable general reviewer for cross-family coverage across all selected rubrics. Outputs tend to be a bit verbose—ask for concise, concrete evidence rather than long narrative explanations.

Watch for two blind spots: it can miss some legitimate bugs (do not treat a clean pass from Opus alone as sufficient correctness coverage—pair it with another family for defect finding), and on larger plans it can occasionally overengineer if not pushed toward the smallest complete change.

December 2026 · Provisional for 5.5. Local experience finds it reliable but somewhat verbose and prone to missing some legitimate defects; [developer accounts](https://www.reddit.com/r/ClaudeCode/comments/1yfabnl/whats_your_goto_to_limit_claude_from_over/) also note occasional overengineering on larger plans.
