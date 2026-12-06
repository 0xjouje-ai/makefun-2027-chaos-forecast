#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.

Revision notes (v2): the v1 draft measured 141 characters — one over the
140-character gate — so the line was tightened. A validation gate now runs
after the write and fails loudly if the output is blank, multi-line, or
outside 1-140 characters, so a bad line can never be submitted silently.
"""

import os
import sys

FORECAST = (
    "March 2027: eggs hit $9 a dozen in Ohio, and the woman ahead of you "
    "at the checkout hears 'Card declined' — a third time this week."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Gate: /output/entry.txt must be UTF-8 text of 1-140 chars, one line."""
    stripped = text.strip()
    if not stripped:
        raise SystemExit("gate failed: entry is blank or only whitespace")
    if "\n" in stripped:
        raise SystemExit("gate failed: entry must be a single line")
    if len(stripped) > MAX_CHARS:
        raise SystemExit(
            f"gate failed: entry is {len(stripped)} chars, over {MAX_CHARS}"
        )
    if len(stripped) < 1:
        raise SystemExit("gate failed: entry is empty")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    print(f"wrote {len(written.strip())} chars: {written.strip()}")


if __name__ == "__main__":
    main()
