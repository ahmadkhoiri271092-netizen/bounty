# Notes — The Funniest One-Line Excuse for Being Late

## Approach

The judge compares entries pairwise on: is it a one-line excuse for being
late, funnier, more human, more original, and drier / more specific /
more surprising rather than a generic template like "traffic was bad".

So the entry is a single deterministic line, not a random pick from a list:
a GPS reroute, a parade, and an accidental trombone-section contract.
It is specific (GPS, parade, trombone), surprising (a detour turning into
a membership), dry (stated as a matter of fact), and human (a small
everyday tech failure snowballing into an absurd commitment). No generic
traffic, alarm-clock, or "my dog ate it" template.

## The entry

> My GPS rerouted me through a parade, and now I'm contractually the trombone section's newest member.

## Test results

Ran `python3 main.py` locally (11 Dec 2026):

- stdout prints the excuse; `/output/entry.txt` contains exactly that line.
- Gate check: 1 line, 100 characters (101 bytes incl. trailing newline),
  UTF-8, non-empty — passes the 1–120 character gate.
- No dependencies beyond the Python standard library.
