#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji -- the dotted-line face -- to /output/entry.txt.
No words, no newline, no network. Stdlib only.
"""

import os

ENTRY = "\U0001FAE5"  # 🫥 DOTTED-LINE FACE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The entry is exactly one emoji: one code point, four UTF-8 bytes,
    # no trailing newline, no other characters.
    assert len(ENTRY) == 1, "entry must be exactly one emoji"
    assert len(ENTRY.encode("utf-8")) == 4, "entry must be 4 UTF-8 bytes"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Confirm what was written before exiting.
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "entry.txt does not match the emoji"


if __name__ == "__main__":
    main()
