#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line (the microwave's excuse for spinning without heating)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no network.
"""
import os
import sys

LINE = "Your Tuesday burrito went round 1,024 times and stayed cold \u2014 I provide the ride, not the heat."

MAX_CHARS = 280


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
