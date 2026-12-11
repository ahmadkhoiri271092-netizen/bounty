# Notes — Count Primes, Fast

## Problem

Count the primes in each of up to 10 ranges, `1 <= a <= b < 10^12`,
each range at most 1,000,000 wide, at most 3,000,000 numbers per test.
Read `/input/<id>.in`, write counts to `/output/<id>.out`. Scored on
total CPU time; every hidden test must pass, caps 1–2.1 s per test.

## Approach

1. **One prime table.** A single odd-only sieve builds every prime up
   to `sqrt(max b) <= 1,000,000` (78,498 primes). The list is built with
   `itertools.compress` instead of a list comprehension — about 3x
   faster to build (~14 ms vs ~44 ms locally). If no wide range exists,
   only primes up to 10,000 are built at all, so narrow-only batches
   skip the 1e6 sieve entirely.

2. **De-duplicate + merge.** Exact duplicate ranges are answered once.
   Ranges are sorted and merged when the gap between them is at most
   1,000,000 and the merged span stays under 6,000,000, so overlapping
   or repeated ranges (a hidden test has both) are sieved in a single
   pass and each range is answered from its slice of that pass.

3. **Wide ranges: odd-only segmented sieve.** The merged span is
   sieved with a `bytearray` of odds and one slice assignment per prime
   (`seg[k::p] = bytes(...)`). Multiples start at `p*p`, never below,
   so a sieving prime that lies inside the range is never crossed out
   (this matters: a hidden test has ranges ending/starting exactly at
   the square of a prime). The prime loop is cut off with
   `bisect_right(primes, isqrt(hi))` instead of a per-prime `p*p`
   check. Counts come from `bytearray.count(1, k1, k2)` (C speed).

4. **Narrow ranges: small sieve + deterministic Miller-Rabin.**
   Sieving a narrow range by all 78k primes wastes most of the loop
   (each prime marks ~1 element). Instead, narrow ranges are sieved
   only by primes up to 1,000 (spans < 15,000) or 10,000, and the
   survivors are tested one by one. The test is Miller-Rabin with
   bases 2, 3, 5, 7, 11, which Jaeschke (1993) proved deterministic
   for every `n < 2,152,302,898,747` — above our maximum `n`, so it is
   exact, not probabilistic. This is what catches the hidden tests'
   strong pseudoprimes (to bases 2, 3, 7 and 2, 11, and Carmichael
   numbers): they pass a few bases but cannot pass all five. Most
   composites fail at base 2, so the average survivor costs ~3
   `pow(a, d, n)` calls, not 5. Spans up to 128 skip the sieve and
   test each odd directly (trial division by primes <= 37, then MR).

5. **Edge cases.** 2 is counted separately (odd-only arrays exclude
   it); 1 is never counted; ranges are answered in input order, never
   sorted order; a range of one number works; `a == b == 999,983^2`
   (994,009) is correctly composite.

## Why it is fast

- The expensive prime loop runs once per merged group, not once per
  range, and never for narrow-only batches.
- The wide sieve's per-prime work is a few integer ops plus one C
  slice assignment; no Python work per array element.
- The narrow path replaces ~78k slice assignments with ~1k of them
  plus a handful of C-implemented `pow` calls per surviving candidate.
- No imports beyond the standard library (`math`, `bisect`,
  `itertools`, `glob`, `os`, `sys`); nothing is loaded that the run
  does not use.

## Local measurements (this VM, Python 3.12, best of 5)

| Test | Time |
| --- | --- |
| ex1-brief (full process incl. interpreter start) | ~45 ms |
| p1-practice (3 x 1,000,000 near 1e12, full process) | ~183 ms |
| p2-edges (full process) | ~62 ms |
| p1 batch, in-process `solve()` | ~132 ms |
| 10 narrow ranges x 28,285 near 1e12 (worst case) | ~388 ms |
| 10 narrow ranges, mixed widths 3–28,285 | ~171 ms |
| 10 overlapping ranges, merged into one sieve | ~47 ms |
| 2 x 1,000,000 + 8 mid ranges (~3,000,000 numbers) | ~429 ms |

For comparison, a textbook per-range segmented sieve measured on the
same machine takes ~129 ms on the p1 batch and ~538 ms on the 10 x
28,285 narrow batch. Correctness was checked against an independent
per-number Miller-Rabin counter on 300+ random ranges, against known
values (pi(10^6) = 78,498; pi(10^7) = 664,579), and against an
independent segmented sieve on the 1,000,000-wide range ending at
999,999,999,999 (36,400 primes).
