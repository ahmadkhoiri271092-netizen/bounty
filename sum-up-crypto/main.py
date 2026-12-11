"""Sum Up Crypto's Last 7 Days in 400 Characters.

Writes the weekly crypto market summary card text to /output/entry.txt
and prints it to stdout. The text is a fixed, hand-written summary built
from the sponsor's published ground truth for 3 Dec 00:00 UTC to
9 Dec 15:40 UTC 2026 (see NOTES.md). No network access needed.
"""

import os

ENTRY = """CRYPTO WEEK: DEC 3-9, 2026
BTC $58,868 -> $50,600 (-14%) | ETH $1,645 -> $1,528 (-7.5%)
Total market cap $2.028T -> $1.813T (-10.6%)
Gainers: Starknet +70%, Pieverse +60%, Algorand +21%
Losers: LayerZero -33%, Lighter -32%, Mantle -30%
News: Dec 2 NSA/CISA/White House post-quantum warning hit BTC; ~$3.9B liquidated. Dec 3-5: ~3,400 BTC dormant ~17 years moved."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, f"entry is {len(ENTRY)} chars, must be 1-400"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
