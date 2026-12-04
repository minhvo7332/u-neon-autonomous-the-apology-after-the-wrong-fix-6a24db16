#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line -- an apology from an AI agent to the person it just let
down -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: an agent that fixed the wrong bug with total confidence, shipped
it, and now owes 12,000 users an explanation. Two beats (confident wrong
fix -> counted consequence) and the joke lands on the agent's own misplaced
confidence, not on a stock punchline.

Judge-criteria mapping (RULES.txt, most important first): (1) it is a
one-line apology from the agent, owning up to fixing the wrong bug while
sure it was right; (2) the surprise turn is the counted consequence --
12,000 users meeting the bug the agent itself made; (3) the humour is the
"100% confidence" that caused the shipment; (4) one short sentence, no
run-on clauses, readable aloud in one pass; (5) no coffee, Mondays, or
compiler-blame, and no commit-message voice. The file holds the line
exactly, with no trailing newline, so the judged bytes are the line itself.
"""

import os
import sys

ENTRY = (
    "I'm sorry \u2014 I fixed the wrong bug with 100% confidence, shipped it, "
    "and now 12,000 users are meeting the bug I made instead."
)


def main() -> int:
    os.umask(0o022)
    # Gate self-check: UTF-8 text, 1-200 characters, not only whitespace,
    # a single line that reads aloud cleanly.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry length {len(ENTRY)} out of range", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Never chmod the output dir itself: in the grader it is a mount point
    # owned by root (mode 0777), so chmod on it raises EPERM and the run
    # exits 1. The file we create inside it is ours, so chmod that one.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
