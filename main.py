#!/usr/bin/env python3
"""one-word-ex — One Word From Your Ex (make.fun bounty).

Writes exactly one word — the word an ex would use to describe you —
to /output/entry.txt. Pure standard library, deterministic, exit 0.

The winning word: "Placeholder".
Why it wins: you thought you were the one; you were keeping the seat
warm for the next person. It stings because it is true, and it is funny
because of the surprise — nobody expects to be filed under "placeholder".
"""

import os

WORD = "Placeholder"

MIN_LEN = 1
MAX_LEN = 24
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Strictly enforce the bounty gate for a single-word entry.

    Raises ValueError on anything that is not exactly one word:
    not a string, empty, only whitespace, containing any whitespace
    at all (multi-word), outside 1-24 characters, or containing no
    letter at all (a word an ex would use must have letters — a
    punctuation-only or digits-only string is not a word). The entry
    must also be valid UTF-8 (a str that encodes as UTF-8).
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    # Must be encodable as UTF-8 (the gate reads the file as UTF-8).
    word.encode("utf-8")
    if len(word) == 0:
        raise ValueError("entry must not be empty")
    if word.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if len(word) < MIN_LEN or len(word) > MAX_LEN:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_LEN, MAX_LEN, len(word))
        )
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word (no whitespace)")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not any(ch.isalpha() for ch in word):
        raise ValueError("entry must contain at least one letter")
    return word


def main():
    word = validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the word, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
