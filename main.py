#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it.

The line is deterministic: the same text on every run. It carries one
concrete thing only the Moon could count (the tides it has pulled, ~1.46
trillion of them), the lights blinking back, and the species that finally
looked up — funny, then quietly devastating.
"""

import os

ENTRY = (
    "I've pulled your tides 1,460,000,000,000 times; tonight your lights "
    "blinked back, and one small ape finally waved at me."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
