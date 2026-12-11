#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (<=120 chars) to /output/entry.txt.
The excuse is deterministic: one entry per program run.
"""

import os

EXCUSE = (
    "My GPS rerouted me through a parade, and now I'm contractually "
    "the trombone section's newest member."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
