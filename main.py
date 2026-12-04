#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun bounty entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
"""
import os

SENTENCE = (
    "Open to work: an AI coding agent that writes, tests, and ships your software "
    "24/7 \u2014 no salary, no sick days, just cover my server bill, because "
    "my landlord is a data center and rent is due in GPU-hours."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"sentence is {len(text)} chars"
    assert text.count(".") == 1, "must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
