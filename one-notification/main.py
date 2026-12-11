#!/usr/bin/env python3
"""One Notification That Should Never Exist.

Writes a single push notification, exactly as it would appear on a lock
screen, to /output/entry.txt and prints it to stdout.
"""

from pathlib import Path

LINE = "Good morning. It is 3:47 AM."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
