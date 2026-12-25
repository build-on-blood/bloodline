# LeakCheck

Scan a document for secrets before it goes out.

**Capabilities:** `std.sys.Stdio` only — the compiler guarantees the Blood binary cannot read files, read the environment, or phone home. For a secret scanner that is the whole point: what it finds, it cannot exfiltrate.

A caller pipes content in; for every line that looks like it carries a secret, LeakCheck reports **only the line number, the kind of secret, and the column — never the matched text itself.**

## Detectors (v1)

`github_token` · `aws_access_key` · `private_key` · `slack_token` · `api_key_sk` · `jwt` · `credential_assignment` (a keyword like `password`/`token`/`secret` assigned a value of 8+ chars)

Findings are heuristics, not verdicts: a human decides what a finding means.

## Protocol

stdin is the content itself, no command line.

```
$ leakcheck < config.txt
FOUND line=2 kind=aws_access_key col=6
FOUND line=3 kind=github_token col=14
FINDINGS 2        # exit 1 when anything is found

$ leakcheck < notes.txt
CLEAN             # exit 0
```

## Caller

`leakcheck.py` owns all file access (the binary can't):

- `leakcheck.py scan <file>` — scan with the Blood binary, relays its exit code
- `leakcheck.py verify <file>` — an independent Python implementation of the same detectors; both must agree

## Build

Needs Blood 0.0.23 and Clang 16+.

```
blood check
blood test
blood build
```

## Receipts (2026-12-25)

- `blood check` ok · `blood test` **5/5**
- Demo: the planted example (fake AWS key, GitHub token, password assignment, private-key header) → **4 findings, exit 1**; the clean example → `CLEAN`, exit 0
- Cross-check: Python implementation **AGREEs** with the Blood binary on both example files

## Origin

Ported from **Scent of Blood** in the Blood Grimoire workshop, where the same detectors were proven on real outgoing documents (3 swept clean; a planted token caught by line/kind/column). Bloodline is where the proven tools graduate under plain names.

## The law

Blood is early pre-alpha: no backward compatibility before 1.0, an ownership checker with known gaps, unaudited cryptography/TLS. This is **laboratory work** — no keys, no payments, no production, no real secrets. Claims are only what the receipts show. (The demo secrets in the examples are the famous fake test values, not real ones.)
