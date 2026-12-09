#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Lazy One-Liner".

Writes one joke about being lazy to /output/entry.txt (UTF-8, 1 to 200
characters, per the competition gate). Standard library only, no network,
deterministic output.
"""

import os

LINE = (
    "I put 'become a morning person' on my vision board in 2019. "
    "It fell off the wall in 2021, and I still haven't picked it up."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("entry.txt does not match the expected line")


if __name__ == "__main__":
    main()
