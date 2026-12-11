# Notes

## The line

> Password must contain exactly 8 characters, at least 12 of which must be numbers.

81 characters, one line, no exclamation mark, no wink.

## Approach

The judge rewards, in order: a rule written exactly as a signup form would
state it; a specific, recognizable absurdity; instant relatability for
anyone who has ever signed up for anything; a deadpan voice; compactness.

This line hits the judge's second criterion head-on with a contradictory
requirement: a part (12 numbers) that is bigger than the whole (8
characters). It is impossible to satisfy, yet it reads like a real form
rule — terse, official, and plausible as the kind of thing a broken signup
form would actually demand. No special-character twist, no explanation of
the joke, nothing a real form would never say.

## Alternatives considered

- "Password must be at least 12 characters and no more than 8 characters
  long." — also a contradiction, but the min/max clash is a more familiar
  trope; the 12-of-8 version is sharper because the impossibility is
  arithmetic, not just two limits disagreeing.
- "Must contain one uppercase letter, one lowercase letter, and one letter
  that is neither." — clever, but reads more like a riddle than a form rule.
- "Your password must include the answer to a security question you have
  not been asked yet." — good, but longer and the absurdity lands slower.

## Verification

Ran `python3 main.py` locally: it prints the line and writes
`/output/entry.txt`. The file is UTF-8, exactly one line, 81 characters,
so it passes the 1–160 character gate. There is no local scorer for this
bounty (the server grades every entry), so the check is the gate itself:
valid UTF-8, one line, 1–160 chars, not only whitespace.
