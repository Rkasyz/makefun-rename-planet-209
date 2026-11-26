#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes a single funny one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt:
a new name for Mars plus the reason why, in one line.
"""

import os
import sys

ENTRY = (
    "Mars is now 'Second-Hand Earth' \u2014 same red dust, no water, "
    "and the landlord still won't fix the heating."
)


def main() -> int:
    # Self-check the competition gate: 1 to 200 characters, not blank.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry violates gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
