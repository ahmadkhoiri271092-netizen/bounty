# Notes — Fastest anagram grouper

## Algorithm

One pass over the words with a `defaultdict(list)` keyed by the word's
sorted casefolded letters: `"".join(sorted(w.casefold()))`. The key is
computed with `str.casefold()` (never `lower()`, never ASCII-only folding,
never any normalization) and the letters are sorted as Unicode code
points — exactly what the spec demands, including the trap cases: ß/ẞ
fold to ss, ﬁ to fi, the Kelvin sign to k, ς to σ, İ to i + combining
dot, while é as one code point and e + combining acute stay different.

The whole input is decoded and split once (`read().decode().split()`),
so splitting and decoding both run in C; the output is built with one
`"\n".join` and encoded once.

## Why this shape is fastest

Benchmarked on this machine (Python 3.12.3) against synthetic tests
built like the hidden ones (73k lowercase words, 86k mixed-case, 144k
with 130k repeats, the 92k-word nearly-all-singleton p1-practice, and a
154k-word test with one ~130k-word group), median of 5 runs each:

- Plain sorted-casefold dict (the spec's reference shape): ~587 ms total.
- This shape (defaultdict, same key): ~582 ms total — the same work,
  one less dict lookup per word, and the fastest or near-fastest on
  every test.
- A word → group cache: ~666 ms total — it wins 3x on the
  repeat-heavy test but loses ~30% on the singleton test, where the
  cache never hits and is pure overhead. Net loss, dropped.
- Skipping `casefold()` for ASCII-lowercase words (`isascii()` +
  `islower()` check): ~600 ms total — the two extra C scans cost more
  than the fold they save. Dropped.
- Caching keys by folded word: ~580 ms total, but loses badly (~40%)
  on the singleton test while winning on repeat-heavy ones. Not safer
  overall. Dropped.
- Keying by `Counter` or by sorted UTF-8 bytes: not tried as final —
  the spec itself warns Counter is too slow on the singleton test, and
  sorted UTF-8 bytes is a wrong key (different code-point multisets
  can share one byte multiset, e.g. {U+0080, U+00E9} vs {U+00A9,
  U+00C0}).

The per-word work is dominated by C-level `casefold()` + `sorted()` +
`join()`, so micro-optimizations around them move the total by only a
few percent. This entry keeps the reference shape with the cheapest
correct grouping loop around it.

## Test results

All 4 public examples pass byte-exact against the kit's reference
outputs: ex1-brief, p1-practice, p2-unicode (special folds, mixed
whitespace), p3-blank (whitespace only → empty answer). Whole-program
time on p1-practice (92,000 words, 2 s cap): 0.19 s wall including
Python startup on this machine.
