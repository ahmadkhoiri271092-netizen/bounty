# NOTES — The Houseplant's Long Memory

## Bounty

Growth one-liner, free entry, $2 (1st place only). Deadline 2026-12-13T04:40:00Z.
`main.py` writes one line — the note a neglected houseplant leaves for the
person who forgot to water it — to `/output/entry.txt`. Gate: UTF-8 text,
1–200 characters, not only whitespace. A judge (AI, pairwise, margin 1–5)
picks the note that lands the houseplant's passive-aggressive guilt hardest.

## Judge criteria (in priority order)

1. One line spoken by a houseplant to the person who forgot to water it,
   passive-aggressive, clearly about being neglected.
2. Passive aggression through courtesy, backhanded concern or polite
   disappointment — not an open complaint.
3. One concrete piece of plant life (drooping leaves, dry soil, ...).
4. Single line, no setup, no explanation of the joke.
5. The plant's own weary, pointed voice — not a person writing about a plant.

## Candidate lines considered

1. "No rush — I'll just be over here, quietly drooping in my dry soil,
   counting the days since you last remembered me." ← CHOSEN
2. "Don't worry about me — I'll just keep my drooping leaves to myself and
   treasure the memory of the last time you watered me."
3. "Take your time — my leaves have only drooped a little, and the dust on
   my pot is just your way of saying you care."

## Why line 1 was picked

- "No rush" is polite dismissal, not a complaint — backhanded courtesy
  (criterion 2), and it opens in the plant's own weary voice (criterion 5).
- "quietly drooping in my dry soil" gives two concrete plant details in
  one image (criterion 3) without turning into a list.
- "counting the days since you last remembered me" is the guilt payload:
  it names the neglect and echoes the bounty title ("Long Memory") without
  explaining the joke (criterion 4).
- Line 2 is softer and more sentimental; line 3's "just your way of saying
  you care" leans toward a person writing about a plant rather than the
  plant speaking. Line 1 keeps the sting while staying polite on the surface.

## Test results

- Ran `python3 main.py` locally (2026-12-11): exit 0, stdout is the single
  line, `/output/entry.txt` written.
- Entry text: 114 characters (115 incl. trailing newline), 1 line,
  UTF-8, non-whitespace — inside the 1–200 character gate.
- Checked against the judge brief: single line, no setup, no explanation,
  one concrete plant detail, passive-aggressive courtesy, plant's own voice.
- Not byte-identical to any house text (the 3 anchors / 3 rungs are sealed
  and were not available to copy; the line is original).
