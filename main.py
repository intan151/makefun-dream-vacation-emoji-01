#!/usr/bin/env python3
"""One Emoji, One Dream Vacation (make.fun
u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35).

Writes a single emoji to /output/entry.txt: the desert island.
Why this glyph: a tiny palm-topped island in a turquoise sea is the
postcard of the dream vacation itself -- a faraway beach escape a
stranger sees before reading a word, specific (one island, one dream)
rather than any generic holiday, and instantly readable at any size.

Deterministic: no network, no randomness, no time, no environment input.
"""

import os
import unicodedata

ENTRY = "\U0001F3DD"  # 🏝 DESERT ISLAND
OUTPUT_PATH = "/output/entry.txt"


def self_check(text: str) -> None:
    """Mirror the competition gate (RULES.txt): UTF-8 text, 1-8 chars,
    not only whitespace, no control characters, exactly one emoji glyph."""
    assert isinstance(text, str)
    text.encode("utf-8")  # must be valid UTF-8
    assert 1 <= len(text) <= 8, f"entry length {len(text)} outside 1-8"
    assert text.strip() != "", "entry must not be only whitespace"
    assert all(unicodedata.category(ch) != "Cc" for ch in text), \
        "entry must not contain control characters"
    assert len(text) == 1, "entry must be exactly one character"
    assert unicodedata.category(text) == "So", \
        "entry must be a single symbol (emoji)"


def main() -> None:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    self_check(written)
    assert written == ENTRY, "written entry differs from ENTRY"


if __name__ == "__main__":
    main()
