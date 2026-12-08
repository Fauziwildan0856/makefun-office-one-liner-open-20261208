#!/usr/bin/env python3
"""The Office One-Liner Open — entry writer (stdlib only).

Writes one office one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt) and validates the 1-280 character gate.
"""

import os
import sys

ENTRY = (
    "Our meeting notes list 14 action items. "
    "Thirteen have my name on them. "
    "The fourteenth says 'Dave to consider synergy' "
    "\u2014 Dave just got promoted."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry length {len(ENTRY)} outside 1-280 gate", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification: the written file must match the entry exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch: written entry differs", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
