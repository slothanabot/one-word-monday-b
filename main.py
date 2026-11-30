#!/usr/bin/env python3
"""One Word for Monday — writes the entry word to /output/entry.txt.

Deterministic, self-contained, no network, no secrets.

Why "Kickoff" fits Monday: Monday is the weekly kickoff — the day
everything restarts and work begins, just as a kickoff starts a game.
It is a single brisk word, easy to say, and it slides into any
sentence where "Monday" would go ("See you on Kickoff", "Kickoff
morning", "I dread Kickoff"). The capital K mirrors how days of the
week are capitalized, and at 7 letters it reads like a proper day
name, not a description.
"""

import os
import sys

WORD = "Kickoff"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 20  # gate: /output/entry.txt must be UTF-8, 1-20 characters


def self_check(word: str) -> None:
    """Verify the gate limits before writing anything.

    Raises ValueError on any violation. Explicit checks (not asserts)
    are used so validation cannot be skipped with `python -O`.
    """
    if not isinstance(word, str):
        raise ValueError("word must be a string")
    if not 1 <= len(word) <= MAX_CHARS:
        raise ValueError("word must be 1-20 characters")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("must be a single word, no whitespace")
    if not word.isalpha():
        raise ValueError("must be letters only, no digits or punctuation")
    word.encode("utf-8")  # must be valid UTF-8


def write_word(path: str, word: str) -> None:
    """Write the word with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)


def main() -> int:
    self_check(WORD)

    out = OUTPUT_PATH
    try:
        write_word(out, WORD)
    except OSError:
        # Local runs without a writable /output: write beside the script.
        out = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        write_word(out, WORD)

    with open(out, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != WORD:
        raise ValueError("written bytes must match the word")
    print(f"Wrote {len(data)} bytes to {out}: {WORD!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
