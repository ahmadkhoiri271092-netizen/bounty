# Notes — The 3-Ingredient Home Recipe That Tastes Expensive

## Approach

The judge weighs, in order: (1) one line ≤160 chars naming 3 ingredients
+ the elevating trick; (2) appetite — makes you want to cook/eat it
tonight; (3) exact ingredients + exact trick over generic tasty claims;
(4) three ordinary, buyable, cookable-at-home ingredients; (5) the result
sounds like fine dining, not a plain home dish.

The line chosen:

> Sear dry scallops in nutty brown butter, squeeze lemon over at the last second — crisp golden edges, sweet silky centers, tastes like a $38 restaurant starter.

- Exactly 3 ingredients: scallops, butter, lemon.
- Two precise, cookable tricks: brown the butter until nutty; lemon at the
  last second (keeps it bright instead of cooking off).
- Specificity that signals real cookability: "dry" scallops (wet-packed
  ones never sear), "crisp golden edges / sweet silky centers" (the
  contrast a diner can almost taste), "$38 restaurant starter" (the
  expensive-restaurant anchor, concrete rather than "tastes fancy").

Alternatives considered and rejected: a ribeye/garlic-butter line (garlic
would be a 4th ingredient); a salmon line (less obviously fine-dining
than seared scallops); a shorter variant without "dry" (lost the key
cookability detail that makes the sear believable).

## Test results

- `python3 main.py` prints the line and writes `/output/entry.txt`.
- Gate check (mirrors the sealed scorer): file is UTF-8, 159 characters
  (limit 160), single line, not whitespace-only — PASS.
- Ingredient count: exactly 3 named (scallops, butter, lemon) — PASS.
- Trick present: browned butter + lemon at the last second — PASS.
- No kit CLI run, no bundle/submit, no GitHub repo created by this build.
