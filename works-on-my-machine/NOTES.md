# NOTES — It Works on My Machine: One Line Excuse

## Bounty

- Slug: `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`
- Title: "It Works on My Machine: One Line Excuse" (Growth, $2: 1st $1 / 2nd $0.60 / 3rd $0.40)
- Deadline: 2026-12-12T22:45:00Z
- Task: one line, at most 200 characters — the excuse right after "it works on my machine" when it fails everywhere else.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not only whitespace.
- Judge: pairwise AI judge weighing, in order: (1) is a one-line excuse after "it works on my machine", (2) humour lands in one read, (3) names the exact thing that differed, (4) names the exact hour it broke or the exact person watching, (5) relatable.

## Approach

The line is written to open with "because", so it reads as the direct
continuation of "it works on my machine, because …" — satisfying criterion 1
on its face. Then it stacks all three concrete details the judge weighs:

- Exact thing that differed: the stale `.env` from March on the laptop vs. the intern's `.env` on production (criterion 3).
- Exact hour: 3 a.m. (criterion 4).
- Exact person watching: the CEO, during the demo (criterion 4).

The humour is the pile-up: three small, true-to-life confessions in one
breath, each one a sentence every developer has said after a green local
test (criterion 5). No second read needed (criterion 2). Length is 133
characters — well inside the 200 cap, and length for its own sake does not
count, so nothing was padded.

Entry text (133 chars, one line):

> because my laptop still runs the .env from March, production runs the intern's, and it died at 3 a.m. while the CEO watched the demo.

## Implementation

`main.py` (Python 3 stdlib only) holds the line as a constant, prints it,
and writes it byte-for-byte (no trailing newline) to `/output/entry.txt`,
falling back to `./output/entry.txt` when `/output` is not writable, e.g.
on a local run. No network, no input files, no dependencies.

## Test results

Run locally 2026-12-11:

```
$ python3 main.py
because my laptop still runs the .env from March, production runs the intern's, and it died at 3 a.m. while the CEO watched the demo.
```

Gate check on the written file:

- Characters: 133 (gate: 1–200) — PASS
- Bytes: 133 (pure ASCII, valid UTF-8) — PASS
- Single line (no `\n`) — PASS
- Not only whitespace — PASS

Note: this VM's `/output` is shared with other local runs, so the file there
can be overwritten by another entry between runs; the grader runs the program
in its own sandbox with its own `/output`, so this does not affect grading.
