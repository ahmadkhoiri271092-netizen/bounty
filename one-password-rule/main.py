#!/usr/bin/env python3
"""One Password Rule That Makes No Sense -- make.fun entry.

Prints the one-liner and writes it to /output/entry.txt.
"""

import os

LINE = "Password must contain exactly 8 characters, at least 12 of which must be numbers."

def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
