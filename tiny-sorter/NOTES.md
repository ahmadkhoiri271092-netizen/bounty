# Notes

`main.py` is 151 bytes.

Approach: read the input as bytes, split on LF only, sort the raw byte
lines, then join with LF plus a trailing empty piece, so every line ends
with LF (and empty input still yields an empty file).

Why bytes: text mode and splitlines() would split on CR, U+0085, U+2028
and U+2029; sorting with LF attached misorders e.g. `a<TAB>b` vs `a`.
Python's bytes sort is raw UTF-8 byte order, exactly the spec.
