# NOTES — Baccarat Rouge 540: Write the Home Recipe

## Approach
- Growth one-liner (judged-artifact): `main.py` prints one recipe and writes it
  to `/output/entry.txt`. Python 3 stdlib only, no network, no dependencies.
- The recipe is an original inspired-by blend built from the public note list
  only: saffron + jasmine (top), amberwood + ambergris (heart), fir balsam,
  cedar, sugar cane, ambroxan, oakmoss (base). It is not a copy of the
  commercial formula, and the text says so.
- Judge criteria targeted, in order: (1) on-topic DIY recipe with ingredients,
  proportions, maceration and dilution; (2) proportions that add up;
  (3) saffron / amberwood / balsam spine handled knowingly; (4) practical
  finish (skin dilution, dose, storage, settled test); (5) compact wording a
  first-time blender can follow.

## The math (verified by test)
- Concentrate: 40 drops total = 2.0 ml at ~0.05 ml/drop.
  Base 19 (fir balsam 5, cedarwood 6, ambroxan 10% solution 4, sugar-cane
  accord 3, oakmoss 1) + heart 12 (amberwood 8, ambergris accord 4) +
  top 9 (jasmine 6, saffron 3) = 40 drops.
- Dilution: + 8.0 ml perfumer's alcohol = 10 ml at 20% — eau de parfum
  strength. Blend order is base first, then heart, then top, then alcohol.
- Maceration: 4 weeks, cool and dark, shaken daily in week 1 — suits a
  natural-absolute blend at 20%.
- Safety notes kept in-text: oakmoss capped at 1 drop (skin limit), patch
  test, never on broken skin, 12-month use-by.

## Test results
- `python3 main.py` runs clean, writes `/output/entry.txt`, prints the recipe.
- Gate check: 942 characters (1–1000 required), UTF-8, non-blank — PASS.
- All 9 public notes present in the text; maceration ("4 weeks") and
  dilution ("20%") present; drop totals re-added in the test (19 + 12 + 9
  = 40; 40 × 0.05 ml = 2.0 ml; 2.0 / 10.0 = 20%).
