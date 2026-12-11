#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun Growth one-liner.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt and prints it.
"""

LINE = "No rush \u2014 I'll just be over here, quietly drooping in my dry soil, counting the days since you last remembered me."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
