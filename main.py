#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

Writes a single word describing the boss to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

import os

ENTRY = "Overlord"
OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 30


def main() -> None:
    word = ENTRY.strip()
    assert MIN_LEN <= len(word) <= MAX_LEN, "entry must be 1-30 chars"
    assert word and not word.isspace(), "entry must not be whitespace-only"
    assert len(word.split()) == 1, "entry must be a single word"
    assert word.isalpha(), "entry must be letters only, no digits or punctuation"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    # Read-back verification: the file on disk must be exactly the word.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == word, "read-back mismatch"
    assert MIN_LEN <= len(written) <= MAX_LEN, "written entry out of range"
    print(word)


if __name__ == "__main__":
    main()
