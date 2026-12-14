# agent-files

Canonical home for Chris Mize’s personal `AGENTS.md`, selected Agent Skills, colocated `evals.json`, and a tiny CLI that runs those evals on this machine’s Cursor and Codex CLIs.

## Install (any machine)

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/atomic-breath/agent-files.git && cd agent-files
./install.sh --dry-run
./install.sh
./install.sh --smoke
```

After `git pull`, run `./install.sh` again; `--smoke` fails while the live instructions differ from the repo.

`install.sh` writes `agents/AGENTS.md` to `~/AGENTS.md` (Cursor) and links `~/.codex/AGENTS.md` (Codex), `~/.claude/CLAUDE.md` (Claude Code and the Claude desktop Code tab), and `~/.gemini/GEMINI.md` (Antigravity and Gemini CLI) to it. It copies every skill in `skills/` to `~/.agents/skills` (Codex and Cursor) and `~/.claude/skills` (Claude Code). Tools not installed on the machine are skipped. Destinations and host behavior are recorded in `docs/spike-adapters.md`. `./install.sh --uninstall` restores the previous files.

`adversarial-review`, `auto-review`, `consult-codex`, `consult-cursor`, `coordinate-initiative`, `shopping`, and `verifiable-task` are manual-only skills. Invoke them explicitly when needed. The consultation skills provide CLI instructions without an automatic cross-model review policy.

For substantial work across repos or sessions, explicitly invoke [Coordinate Initiative](skills/coordinate-initiative/SKILL.md). It guides delegation, decisions, and verified acceptance. Other harnesses can read the same Markdown directly.

Use `$shopping` for thorough product research, live price and availability checks, and a sourced buy-or-wait assessment for each recommendation. It uses available search and browser tools, prefers the in-app browser, and considers worthwhile cheaper compromises or budget stretches. For example: `$shopping Find a router for my 500 Mbps connection, around $200; I can wait a month for a good deal.`

`improve-against-evals` is project-local under `.agents/skills/`, with a relative link from `.claude/skills/` for Claude Code. It is excluded from global installation and plugin distribution.

## Run

```bash
agent-files run --artifact agents --eval 3 --adapter cursor --repeats 3
agent-files report
```

Eval 2 is plumbing (fake adapter / CI). Eval 3 is the first real `AGENTS.md` eval (standalone `SPEC.md`).

`models` in `agent-files.toml` accepts a flat list shared by adapters or a table of adapter-specific lists. `run` and `review` exit 2 when the selected adapter has no models. Each run batch checks one automatic canary per model; explicitly selecting eval 1 honors `--repeats`.

`codex_reasoning_effort` optionally pins Codex effort; Cursor effort is encoded in its model ID. The baseline configuration pins all four models to high, matching Chris's configured settings. Comparison identity includes the effective prompt hash and pinned effort, so these results cannot be silently mixed with different prompts or efforts.

Comparison identities from older runs differ from this baseline: `keep` and comparison reports refuse to mix them. Older ledger entries remain intact.

Referenced prompt files must exist and match their recorded SHA-256 hash before any model call. Eval 3's frozen candidate prompt is tracked; other candidate prompts remain quarantined. Frozen eval records and graders are unchanged.

## Promote a GitHub issue

```bash
agent-files promote https://github.com/atomic-breath/agent-files/issues/1 --artifact agents
agent-files promote https://github.com/atomic-breath/agent-files/issues/1 --artifact agents --approve
```

`--approve` is allowed only when `gh api user` login is `atomic-breath`. Candidates are not executed.

## Layout

```
agents/AGENTS.md
skills/<name>/SKILL.md
.agents/skills/improve-against-evals/SKILL.md
.claude/skills/improve-against-evals -> ../../.agents/skills/improve-against-evals
agents/evals/evals.json
docs/spike-adapters.md
```

Public GitHub Actions: lint, typecheck, pytest, and a redacted fake-adapter replay. No model calls. No secrets.
