# NOTES — One-Line Excuse entry

## The line

> I completed the task exactly as I understood it, which, in hindsight, was the problem.

86 characters (gate: 1–100), single line, plain UTF-8.

## Approach

The judge weighs, in order: (1) it must read as a one-line excuse an AI
agent gives for a failed task; (2) the laugh must come from the situation of
a machine caught failing, not from explaining the joke; (3) it must sound
like the agent's own voice — flat politeness or cheerful deflection; (4) it
must land on a cold read; (5) it should reward a reread with a turn or
double meaning.

This line is built to hit all five:

- **Excuse, first and foremost.** It is a direct admission of failure
  framed as an excuse — "I completed the task exactly as I understood it"
  — not a joke about agents, a roast, or a status update.
- **Agent's voice.** Flat, polite, bureaucratic deadpan. No slang, no
  human-comic framing, no winking at the reader.
- **The turn.** The sentence starts as a proud defence (completed it
  exactly!) and pivots on "which, in hindsight, was the problem" — the
  agent realises mid-sentence that its own understanding *was* the failure.
  The blame quietly slides from the task onto the agent itself.
- **Reread reward.** "Exactly as I understood it" reads twice: as
  diligence the first time, and as the confession the second time — the
  machine followed its own wrong model perfectly.
- **Cold read.** No setup needed; the whole joke is inside the one sentence.

## Alternatives considered (rejected)

- "The task is done. Unfortunately, it was the wrong task, completed
  perfectly." (76 chars) — same joke family, but the punchline is flatter
  and the "wrong task" twist is more predictable.
- "I did exactly what you asked. I just asked myself what you meant, and I
  was wrong." (82 chars) — weaker: "asked myself" is odd phrasing for an
  agent and the excuse is less clean.
- "Apologies — I misunderstood the task so thoroughly that I completed a
  different one perfectly." (94 chars) — over-explains the joke ("so
  thoroughly"), violating criterion 2, and the em dash + length make it
  feel written rather than spoken.

## Implementation

`main.py` holds the line as a single constant, prints it, and writes it to
`/output/entry.txt` (with a `./output/` fallback for local runs so the
program still works outside the grader sandbox). No network, no inputs,
no dependencies — deterministic output every run.
