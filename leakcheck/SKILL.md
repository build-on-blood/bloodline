# LeakCheck — agent skill

Use LeakCheck to scan a document, draft, or file for secrets (API keys, tokens, passwords, private-key headers) before it is sent, posted, or shared.

## What it does

Reads content on stdin and reports each suspected secret as `FOUND line=<n> kind=<kind> col=<c>`, then `FINDINGS <count>`. Clean input prints `CLEAN`. The report never contains the matched secret text — line, kind, and column only — so the report itself is safe to relay.

Detectors: `github_token`, `aws_access_key`, `private_key`, `slack_token`, `api_key_sk`, `jwt`, `credential_assignment` (keyword like `password`/`token`/`secret` assigned a value of 8+ chars).

Exit code: 0 = clean, 1 = findings.

## How to run it

The Blood binary is Stdio-only and cannot open files. Use the Python caller, which owns file access:

```
leakcheck.py scan <file>     # scan with the Blood binary
leakcheck.py verify <file>   # also run the independent Python implementation; prints AGREE or DISAGREE
```

Or pipe content directly: `leakcheck < file`.

## Rules for agents

- Run `verify` when the scan result will be relied on; a DISAGREE means stop and report, not pick a side.
- Findings are heuristics. Report them to the human as *possible* secrets with line/kind/column; never quote the matched line's secret value back — cite the line number and let the human look.
- Never scan a file that is itself a credential store (key files, seed files, vault exports) and relay findings about it — the scan is for outgoing documents, not for auditing someone's secrets.
- Do not "fix" a finding by editing the document unless the human asks. Report first.
