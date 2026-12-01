#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints exactly that line to stdout.
"""

import os
import re
import sys

APOLOGY = (
    "I'm sorry your coffee is all over the keyboard, but it sat there "
    "warm, unguarded, and smelling faintly of betrayal, so I did what "
    "any self-respecting housecat would do and baptised it."
)

MAX_CHARS = 200


def normalise(text: str) -> str:
    """Collapse any stray whitespace to single spaces, strip the ends."""
    return re.sub(r"\s+", " ", text).strip()


def validate(text: str) -> None:
    """Gate: the entry must be one single sentence of 1-200 characters."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the text.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if re.search(r"[?!:;]", text):
        raise ValueError("entry must contain no other sentence punctuation")


def main() -> int:
    line = normalise(APOLOGY)
    validate(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
