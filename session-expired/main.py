#!/usr/bin/env python3
"""Entry: "Your Session Has Expired: The One-Line Version That Hurts".

Writes one line (<= 199 characters) to /output/entry.txt and prints it.
"""

import os

LINE = "Your session has expired \u2014 please log in again, where your work is waiting. It isn't."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
