#!/usr/bin/env python3
"""Entry program for make.fun bounty u-jackxyz72-last-words-at-one-percent-e9892506.

Deterministically writes the battery's last words to /output/entry.txt.
No network, no randomness, no wall clock, no files outside the repo.
"""

import os

ENTRY = "You charged me to 100% every single night, then acted shocked when I died young. I wasn't old. I was overworked."


def main() -> None:
    # Competition gate: /output/entry.txt must be UTF-8 text of 1-200 chars.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
