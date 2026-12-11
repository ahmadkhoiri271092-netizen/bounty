#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Prints the one-line excuse and writes it to /output/entry.txt (falling
back to ./output/entry.txt when /output is not writable, e.g. local runs).
Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os

LINE = (
    "because my laptop still runs the .env from March, production runs the "
    "intern's, and it died at 3 a.m. while the CEO watched the demo."
)


def main() -> None:
    print(LINE)
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
