# NOTES — laptop-last-words

## Approach

The judge weighs, most important first: (1) clearly the last words of a dying
laptop at 1% battery, (2) funny on first read with an immediate punchline,
(3) a distinct laptop voice, (4) short and sharp, (5) fresh — not a stock
line about chargers, saving work, or the light at the end of the tunnel.

The chosen line:

> I have 1% left and I'm spending it judging your 47 open tabs.

Why this line:

- **Dying-laptop anchor up front:** "I have 1% left" makes it unmistakably
  the last words of a laptop at 1% battery — criterion 1 in the first words.
- **Immediate twist:** instead of begging for a charger or warning about
  unsaved work (the two stock lines the judge is told to discount), the laptop
  spends its final power on something petty and relatable: silently judging
  the owner's tab hoarding. The absurdity lands on first read.
- **Distinct laptop voice:** sarcastic and resigned, not a generic human
  voice. "Judging your 47 open tabs" is something only a laptop would say.
- **Short and sharp:** 61 characters, one sentence, no setup the punchline
  doesn't pay off.
- **Original:** written for this entry, not an existing quote or lyric.

Rejected alternatives: charger-begging lines ("You had one job: plug me in")
and save-your-work lines — both are exactly the stock lines criterion 5
penalises.

## Implementation

`main.py` is a fixed string: it creates `/output` if needed, writes the line
plus a trailing newline to `/output/entry.txt` (UTF-8), and prints it.
No input, no network, no randomness — deterministic, so both grader runs
produce the identical file.

## Test results (local, 11 Dec 2026)

- `python3 main.py` exit code 0, prints the line.
- `/output/entry.txt` content: the line + trailing newline.
- Character count of the line (without newline): 61 — within the 1–120 gate.
- File is valid UTF-8, not whitespace-only.
- Gate check (1–120 chars, non-blank): PASS.
