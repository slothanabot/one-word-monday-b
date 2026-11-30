#!/usr/bin/env python3
"""One Word for Monday — writes the entry word to /output/entry.txt.

Deterministic, self-contained, no network, no secrets. The word is a
single name-like word for Monday: brisk, easy to say, and it slides
into any sentence where "Monday" would go ("See you on Kickoff").
"""

import os
import sys

WORD = "Kickoff"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 20  # gate: /output/entry.txt must be UTF-8, 1-20 characters


def self_check(word: str) -> None:
    """Verify the gate limits before writing anything."""
    assert isinstance(word, str)
    assert 1 <= len(word) <= MAX_CHARS, "word must be 1-20 characters"
    assert word.strip(), "word must not be only whitespace"
    assert " " not in word and "\n" not in word, "must be a single word"
    word.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    self_check(WORD)

    out = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write(WORD)
    except OSError:
        # Local runs without a writable /output: write beside the script.
        out = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write(WORD)

    with open(out, "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == WORD, "written bytes must match the word"
    print(f"Wrote {len(data)} bytes to {out}: {WORD!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
