#!/usr/bin/env python3
"""One-line excuse an AI agent gives after a task fails.

Prints the line and writes it to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. local runs).
"""

import os

LINE = "I completed the task exactly as I understood it, which, in hindsight, was the problem."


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
