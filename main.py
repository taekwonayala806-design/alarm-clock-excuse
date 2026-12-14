#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse Your Alarm Clock Gave
for Not Waking You.

Writes one line (1-200 characters, the gate) to /output/entry.txt, or to
$ENTRY_OUTPUT when set (for local verification).
"""

import os
import sys

LINE = (
    "I did ring at seven. You snoozed me nine times, then dreamed you "
    "got up, made coffee, and left on time. Who was I to ruin that?"
)


def main() -> int:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
