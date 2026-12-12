#!/usr/bin/env python3
"""Write one loading-screen tip about surviving everyday adult life.

The tip plays on the split every remote worker knows: the clean
shirt the camera sees, and everything below the desk that it
never will. One sentence, second person, a little fake-helpful,
with the turn saved for the last three words.
"""

import os

TIP = (
    "Tip: Keep one clean shirt for video calls; below the desk, "
    "your adulthood is legally pajamas."
)


def check(tip):
    # The gate wants 1..160 chars; the brief wants one sentence, <=25 words.
    if not tip.strip() or not 1 <= len(tip) <= 160:
        raise ValueError("tip must be 1..160 characters")
    if len(tip.split()) > 25:
        raise ValueError("tip must be at most 25 words")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be exactly one finished sentence")


def main():
    check(TIP)
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(TIP)
    os.chmod(destination, 0o644)
    print(TIP)
    print(f"{len(TIP)} chars, {len(TIP.split())} words")


if __name__ == "__main__":
    main()
