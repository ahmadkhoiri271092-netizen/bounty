# Notes

One regex pass over the whole file. `/^\d+\n/` drops the `T` header line;
`(.)\1*` matches each maximal run (`.` never matches `\n`, so runs can't
cross lines) and rewrites it as `<length><letter>`. No per-line loop, no
string copying per run, so it stays linear on the 100 x 10000-letter tests.
