# Notes

## Approach

The bounty is judged by an AI editor comparing texts pairwise against a
published brief, with data accuracy ranked above everything except staying
on subject. So the entry is a fixed, hand-written text — no live fetching,
no generated filler — built directly from the sponsor's ground truth in the
kit's `competition.yaml` (period 3 Dec 00:00 UTC to 9 Dec 15:40 UTC 2026),
so every number is inside the stated tolerances:

- BTC $58,868 -> $50,600 (-14%) — end inside the $50,537–$50,661 range.
- ETH $1,645 -> $1,528 (-7.5%) — end inside the $1,522–$1,533 range.
- Total market cap $2.028T -> $1.813T (-10.6%) — exact figures.
- Gainers: Starknet +70%, Pieverse +60%, Algorand +21%.
- Losers: LayerZero -33%, Lighter -32%, Mantle -30%.
- News, one line each: the 2 Dec NSA/CISA/White House post-quantum
  warning that hit BTC (~$3.9B liquidated), and the 3–5 Dec movement of
  ~3,400 BTC dormant ~17 years.

## Why this shape

- One labeled line per required element, so a judge scanning for coverage
  finds BTC/ETH, market cap, gainers, losers, and both news stories
  immediately, with start and end prices plus percent changes on each.
- 362 characters of the 400 budget: compact, card-clean, and leaves a
  small margin under the gate (the sealed scorer requires 1–400 chars).
- Pure ASCII, no shilling, no invented numbers, no extra commentary —
  nothing for the accuracy criterion to penalize.

## Verification

`python3 main.py` writes `/output/entry.txt`; a local check confirms the
file is UTF-8, non-blank, and 362 characters (<= 400).
