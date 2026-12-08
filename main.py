#!/usr/bin/env python3
"""The Office One-Liner Open — entry writer.

Writes one office joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt) and validates the gate:
UTF-8 text, 1-280 characters, not only whitespace.
Standard library only.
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
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry is {len(text)} chars, over the 280 limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
