# Notes

## Algorithm

Patience sorting with binary search: keep `s`, the smallest possible tail of
an increasing subsequence of each length. For each `x`, `bisect_left(s, x)`
finds the first tail `>= x` and replaces it (`s[j:j+1]=[x]`); if `x` is larger
than every tail it appends, growing the LIS by one. `bisect_left` (not
`bisect_right`) is what makes the subsequence *strictly* increasing: equal
values replace rather than extend. `len(s)` at the end is the LIS length.

Complexity: O(N log N) time, O(L) memory per case (L = LIS length).

## Why this shape

The bounty ranks by compressed size of the whole repo, so `main.py` is
golfed: `from ... import *` to drop module prefixes, one-letter names, slice
assignment doing both replace and append, and a single `split()` parse of the
whole input (whitespace-agnostic, so the N numbers need not sit on one line).
The harness runs one case per invocation with stdin closed and `/input`
holding only that case's `<id>.in`, so the program globs `/input` and writes
`/output/<id>.out`.
