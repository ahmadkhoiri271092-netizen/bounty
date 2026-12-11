# Notes — Fastest Word Counter

## Approach

The program works on bytes for as long as possible and only decodes the
tokens that actually need Unicode handling:

1. **Split in C.** `bytes.translate` maps every ASCII separator (space,
   punctuation, `_`, `'`, `-`, control chars, …) to a space; ASCII letters
   and digits keep themselves, bytes ≥ 0x80 keep themselves. One
   `.lower()` over the whole buffer folds the ASCII bytes (for ASCII,
   `bytes.lower()` is exactly `str.casefold()`), then `.split()` yields
   the runs. No Python loop touches any character.
2. **Count ASCII runs as bytes.** Pure-ASCII runs are already whole,
   already folded tokens, so they are counted directly as `bytes` keys in
   a `Counter` — no decoding of ~500k tokens. The counting itself is the
   C `_count_elements` path.
3. **Non-ASCII runs go through `str` once.** A run holding bytes ≥ 0x80
   may mix letters with multi-byte separators (。、, emoji, BOM) or hold
   mixed-script tokens, so those runs are joined, decoded, casefolded
   once, and split with `[^\W_]+` — the regex the rules say splits
   exactly like `str.isalnum()` on these texts. Only distinct non-ASCII
   tokens are encoded back to UTF-8 bytes and merged into the same
   counter, so a token is never double-counted whichever path found it.
4. **Top 100 by cut-off, not by full sort.** The 100th-largest count is
   the cut-off; everything above it is in, everything at it is taken in
   code-point order (UTF-8 byte order *is* code-point order). This avoids
   sorting up to 200,000 distinct tokens — measured 6 ms vs 33 ms on the
   3 MB practice text, and 64 ms vs 156 ms on a synthetic 117k-distinct
   vocabulary.

## Why it is fast

- Tokenising, folding and splitting are all C loops over the buffer; the
  only Python loop is one pass over the runs to separate ASCII from
  non-ASCII, plus the merge over distinct non-ASCII tokens.
- Nothing is decoded, case-folded or regex-scanned per token; the
  expensive Unicode work happens once, on the joined non-ASCII runs.
- Output is built as bytes and written once.

## Correctness notes

- Real `str.casefold()` (never `lower()` or a hand table) handles ß/ẞ,
  ſ, µ, ﬁ, final ς vs σ, and Georgian capitals — each spelling folds to
  the same token and counts are added up.
- BOM, CRLF, tabs, emoji and long separator runs are separators; a token
  at the very end of the text with no separator after it is still counted.
- A text with no token writes an empty file.

## Measured (this machine, Python 3.12; grader runs 3.13)

- All 3 public examples pass (line-based compare vs reference outputs).
- p1-practice (3.0 MB): ~0.22 s wall including interpreter start
  (cap 2.3 s); ~0.15 s in-process vs ~0.25 s for the plain
  decode → casefold → regex → Counter program on the same input.
- p2-edges (0.6 MB): ~0.07 s wall (cap 1.0 s).
- ex1-small: ~0.04 s wall (cap 0.9 s).
- 300 random adversarial texts (mixed scripts, ß/ſ/µ/ﬁ, Georgian,
  Arabic-Indic digits, emoji, BOM, CRLF) plus 13 targeted edge cases
  (empty input, 50,000-digit token, 15,000-char token, ties across the
  100th place, token at end of file) all match a brute-force oracle.
