#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to entry.txt: the deadpan one-liner an AI
agent would post after a 'small refactor' that quietly touched 214 files.
The joke is the understatement: one renamed variable, a four-figure diff,
and a sign-off that checked nothing.
"""

import os
import sys

# The line: a one-variable rename inflated into a 214-file diff, with a
# sign-off that admits nothing. The punchline is the ratio: one renamed
# variable, 214 files touched, a four-figure diff. Drafted fresh for this bounty.
LINE = "small refactor: renamed one variable across 214 files, +3,104 -2,987 lines, tests pass (probably)"

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the gate: 1-140 chars, single line, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 140-char cap")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Round-trip check: what the grader reads must be exactly our line.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        back = f.read()
    if back != LINE + "\n":
        raise ValueError("round-trip check failed: entry.txt does not match")
    print(f"wrote {len(LINE)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
