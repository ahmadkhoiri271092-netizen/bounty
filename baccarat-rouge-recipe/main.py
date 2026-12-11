#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes a short, original inspired-by DIY recipe to /output/entry.txt
and prints it. The recipe is built from the public note list only:
saffron and jasmine on top, amberwood and ambergris in the heart,
and fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
"""

import os

TEXT = """BACCARAT ROUGE 540 — HOME RECIPE (inspired-by, original blend)
Buy: perfumery suppliers (Perfumer's Apprentice, Eden Botanicals) for absolutes, accords and perfumer's alcohol; amber glass 10 ml spray bottle.
CONCENTRATE — 40 drops (2.0 ml), mix base first:
Base: fir balsam 5, cedarwood 6, ambroxan 10% solution 4, sugar-cane accord 3, oakmoss absolute 1 (never more — skin limit).
Heart: amberwood 8, ambergris accord 4.
Top: jasmine absolute 6, saffron absolute 3.
DILUTE: add 8.0 ml perfumer's alcohol (190-proof ethanol). That is 20% — eau de parfum strength. Stir, cap, label with the date.
MACERATE: 4 weeks, cool and dark. Shake gently once a day in week 1, then leave it alone.
READY WHEN: a paper strip smells warm, sweet-woody and amber, with no sharp alcohol edge; if still harsh, rest 1 more week.
WEAR & STORE: patch-test first; 1-2 sprays on pulse points, never on broken skin. Keep upright, cool and dark; use within 12 months."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
