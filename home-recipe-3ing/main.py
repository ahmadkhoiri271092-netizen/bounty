#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

One line (<=160 chars): three cheap ingredients -- scallops, butter,
lemon -- plus the elevating trick (browning the butter, lemon at the
last second) for a fine-dining result.
"""

import os

LINE = (
    "Sear dry scallops in nutty brown butter, squeeze lemon over at the "
    "last second \u2014 crisp golden edges, sweet silky centers, tastes "
    "like a $38 restaurant starter."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
