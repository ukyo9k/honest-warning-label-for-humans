#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label — the line that should come printed on the box
of a human being — to /output/entry.txt.
"""

import os

ENTRY = (
    "WARNING: Runs on snacks, sleep and compliments. "
    "May shut down without warning, overheat at mild criticism, "
    "and take everything personally."
)


OUTPUT_PATH = "/output/entry.txt"


def normalise(text: str) -> str:
    """Collapse any stray whitespace to single spaces, one plain line."""
    return " ".join(text.split())


def main() -> None:
    entry = normalise(ENTRY)
    # Self-check the competition gate before writing: one plain line,
    # at most 25 words, 1-180 characters of UTF-8 text.
    words = entry.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} out of range"
    assert 1 <= len(entry) <= 180, f"char count {len(entry)} out of range"
    assert "\n" not in entry, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
