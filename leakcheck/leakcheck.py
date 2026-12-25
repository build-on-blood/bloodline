#!/usr/bin/env python3
"""LeakCheck — Python caller and independent cross-check.

The Blood binary is Stdio-only: it cannot open files. This caller owns all
file access, pipes content into the binary, and relays its report.

    leakcheck.py scan <file>     scan a file with the Blood binary
    leakcheck.py verify <file>   scan with an independent Python implementation
                                 of the same detectors; both must agree

Exit codes: scan -> the binary's (0 clean, 1 findings).
verify -> 0 when both implementations agree, 3 when they disagree.
"""
import re
import subprocess
import sys
from pathlib import Path

BIN = Path(__file__).with_name("leakcheck")

PATTERNS = [
    ("github_token", re.compile(r"ghp_|gho_|ghu_|ghs_|ghr_|github_pat_")),
    ("aws_access_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private_key", re.compile(r"-----BEGIN.*PRIVATE KEY-----")),
    ("slack_token", re.compile(r"xox[bpars]-")),
    ("api_key_sk", re.compile(r"sk-[A-Za-z0-9_\-]{20,}")),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_\-.]{29,}")),
]
ASSIGN = re.compile(
    r"(password|passwd|api_key|apikey|secret|token)\s*[:=]\s*[\"']?\S{8,}",
    re.IGNORECASE,
)


def py_scan(text: str) -> list[str]:
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        for kind, pat in PATTERNS:
            m = pat.search(line)
            if m:
                if kind == "jwt" and "." not in m.group(0):
                    continue
                out.append(f"FOUND line={i} kind={kind}@{m.start()}")
        m = ASSIGN.search(line)
        if m:
            out.append(f"FOUND line={i} kind=credential_assignment@{m.start()}")
    if not out:
        return ["CLEAN"]
    return out + [f"FINDINGS {len(out)}"]


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in ("scan", "verify"):
        print(__doc__)
        return 64
    mode, path = sys.argv[1], Path(sys.argv[2])
    data = path.read_bytes()
    if mode == "scan":
        proc = subprocess.run([str(BIN)], input=data, capture_output=True)
        sys.stdout.write(proc.stdout.decode())
        return proc.returncode
    proc = subprocess.run([str(BIN)], input=data, capture_output=True)
    blood_lines = []
    for ln in proc.stdout.decode().splitlines():
        if ln.startswith("FOUND "):
            parts = dict(p.split("=", 1) for p in ln.split()[1:])
            blood_lines.append(
                f"FOUND line={parts['line']} kind={parts['kind']}@{parts['col']}"
            )
        else:
            blood_lines.append(ln)
    if not blood_lines:
        blood_lines = ["CLEAN"]
    mine = py_scan(data.decode(errors="replace"))
    if sorted(blood_lines) == sorted(mine):
        print(f"AGREE findings={0 if mine == ['CLEAN'] else len(mine) - 1}")
        return 0
    print("DISAGREE")
    print("blood:", blood_lines)
    print("python:", mine)
    return 3


if __name__ == "__main__":
    sys.exit(main())
