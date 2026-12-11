#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line (at most MAX_CHARS chars, currently 184) to /output/entry.txt
and prints it.
"""

import os

MAX_CHARS = 199

LINE = (
    "Restart required to install updates. In 15 minutes we'll close your "
    "40 unsaved tabs, the report due at 5, and the email you rewrote three "
    "times. You clicked 'Remind me later' 47 times."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
