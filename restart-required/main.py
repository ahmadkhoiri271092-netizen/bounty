#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line (<= 199 chars) to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Restart required to install updates. In 15 minutes we'll close your "
    "40 unsaved tabs, the report due at 5, and the email you rewrote three "
    "times. You clicked 'Remind me later' 47 times."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
