# Bloodline — plain tools, written in Blood

**One-page spec · Dec 25, 2026 · Home: the build-on-blood org (Mike, contributor)**

## What it is

The non-fantasy shelf. The Blood Grimoire is the lab: small tools written in Blood (the agent-first language from Anomaly), each one proven against an independent second implementation. Bloodline is where the proven ones graduate — same code discipline, plain names, written for people who run agents on real work and need tools they can say out loud in a meeting.

## The law (carried over from the Grimoire, unchanged)

- Blood is pre-alpha. These are local tools, run on your own files. No keys, no payments, no production claims.
- Every tool is cross-verified: a Blood implementation and an independent Python implementation must agree, on randomized tests where state is involved.
- Claims only what the receipts show. Failures get logged, not hidden.
- Stdio in, Stdio out. An agent can call each tool; a human can read its output.

## The first three ports

1. **LeakCheck** (from Scent of Blood) — scans a document for secrets before it goes out: keys, tokens, passwords. Reports line, kind, and column — never echoes the secret itself. *Proven in the lab:* swept 3 real outgoing documents clean; caught a planted token exactly.
2. **DocStamp** (from Mark of Blood) — stamps a document with who approved it and a hash of its exact text. Any later copy can be checked: unchanged, or tampered. *Proven in the lab:* stamped the Diariu5 #75 approved draft (handler=mike); a tampered copy was caught.
3. **RowCheck** (from Bloodworms) — lints a dataset or registry for duplicates and rot: same entry under two spellings, dead links, stale rows. *Proven in the lab:* ran the TrustLink trust database (26 rows) and found the 2 bad rows — the same listing filed under two name spellings.

## Shape of each tool

- A folder in this repo: Blood source and tests, the independent Python cross-check, a plain README (what it does, how to run it, what it refuses to do), and a SKILL.md written for agents.
- No installer magic, no network calls, no telemetry.

## Not in scope

- The other eleven Grimoire spells — they port only after these three land and earn it.
- Hookcraft — stays in the Grimoire lane on its own staging.
- Anything public — no posts, no announcements — without Mike's word.

## Staging

1. This spec → Mike's read. *(Done Dec 25.)*
2. Build LeakCheck first (it guards everything else we send).
3. Cross-verify, log receipts, then DocStamp, then RowCheck.
4. After three: Mike decides whether Bloodline becomes a public shelf or stays a working drawer.
