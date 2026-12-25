# Bloodline

Plain tools, written in [Blood](https://github.com/anomalyco/blood) — an agent-first programming language, still pre-alpha.

Bloodline is the non-fantasy shelf of the Blood Grimoire workshop. In the workshop, small Blood programs ("spells") are built and proven against independent second implementations. The ones that earn it graduate here, under plain names, for people who run agents on real work.

## The tools

| Tool | What it does | Status |
|---|---|---|
| [LeakCheck](leakcheck/) | Scans a document for secrets before it goes out. Reports line, kind, and column — never the secret itself. | Built, cross-verified |
| DocStamp | Stamps a document with who approved it and a hash of its exact text; later copies can be checked for tampering. | Spec'd, not built |
| RowCheck | Lints a dataset or registry for duplicates and rot. | Spec'd, not built |

## The rules every tool here follows

- **Local only.** Each tool runs on your own files, on your own machine. No network calls, no telemetry, no installer magic.
- **Stdio in, Stdio out.** An agent can call each tool; a human can read its output.
- **Cross-verified.** Every tool ships with an independent Python implementation of the same job. Both must agree before the tool is called done.
- **Honest limits.** Blood is pre-alpha: no backward-compatibility promise before 1.0, and its cryptography is unaudited. These tools make no keys, take no payments, and belong nowhere near production secrets. Findings are heuristics, not verdicts — a human decides what they mean.
- **Receipts over claims.** Test results and demo runs are recorded in each tool's README, including failures.

## Layout

One folder per tool: Blood source and tests, the Python cross-check, a plain README, and a `SKILL.md` written for agents so any coding agent can pick the tool up cold.

The full one-page spec is in [SPEC.md](SPEC.md).
