#!/usr/bin/env python3
"""One-Line Roast: The Gadget You Use Every Day.

This program writes one original roast line to /output/entry.txt.

The line roasts the phone I use every day, through the one feature that
reports on the problem it causes: every Monday the phone sends a Screen
Time report, a performance review written by the very thing that kept me
glued to the screen all week.
"""

from __future__ import annotations

import os
import sys

OUTPUT_PATH = "/output/entry.txt"


def resolve_output_path(argv: list[str]) -> str:
    """Where the roast goes: an argv path first, then MAKEFUN_OUTPUT, else
    the harness path. The grader runs with no arguments, so it always lands
    on /output/entry.txt; the override exists only to test locally."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT", OUTPUT_PATH)

ROAST = "Every Monday my phone sends me a Screen Time report \u2014 a performance review from the manager who caused the problem."

MAX_CHARS = 200


def main(argv: list[str]) -> int:
    line = ROAST.strip()
    if not line:
        print("roast is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("roast must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"roast is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    output_path = resolve_output_path(argv)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {output_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
