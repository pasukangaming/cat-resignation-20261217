#!/usr/bin/env python3
"""Leave the cat's one-line resignation letter in entry.txt.

The competition gate accepts UTF-8 text of 1-200 characters that is not
only white space, and the judge brief caps the letter at 25 words, so this
program checks both limits before writing anything.
"""

import os
from pathlib import Path

# The letter: formal register played straight, job-creep grievance, and the
# unpaid-tuna sting saved for last. 24 words by whitespace split (the dash
# is closed up so it cannot be counted as a 25th word), inside the cap.
LETTER = (
    "Dear Management, I resign effective immediately: hired as 'cat,' "
    "I've been promoted to 6 a.m. alarm, emotional support, and bathroom "
    "supervisor—no tuna raise."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check(letter: str) -> None:
    """Raise if the letter would fail the gate or the word cap."""
    if not letter.strip():
        raise ValueError("letter is empty or only white space")
    if letter != letter.strip():
        raise ValueError("letter must not start or end with white space")
    if "\n" in letter or "\r" in letter:
        raise ValueError("letter must be a single line")
    if len(letter) > MAX_CHARS:
        raise ValueError(f"letter is {len(letter)} characters, cap is {MAX_CHARS}")
    words = len(letter.split())
    if words > MAX_WORDS:
        raise ValueError(f"letter is {words} words, cap is {MAX_WORDS}")


def main() -> None:
    check(LETTER)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LETTER + "\n", encoding="utf-8")
    # Read it back so a silent short write cannot pass unnoticed.
    if out_file.read_text(encoding="utf-8").rstrip("\n") != LETTER:
        raise RuntimeError("entry.txt read-back does not match the letter")
    print(f"wrote {len(LETTER)} characters, {len(LETTER.split())} words to {out_file}")


if __name__ == "__main__":
    main()
