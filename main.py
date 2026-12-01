#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints exactly that line to stdout.
"""

import os
import sys

APOLOGY = (
    "I'm sorry your coffee is all over the keyboard, but it sat there "
    "warm, unguarded, and smelling faintly of betrayal, so I did what "
    "any self-respecting housecat would do and baptised it."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(APOLOGY)
    print(APOLOGY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
