#!/usr/bin/env python3
"""Count primes in ranges below 1e12 -- fastest-python entry.

Reads a batch of ranges from /input/<id>.in (the only file in /input) and
writes one prime count per line, in input order, to /output/<id>.out.
For local runs: `python3 main.py <input.in> <output.out>`.

Method
------
* One sieve of Eratosthenes builds every prime up to sqrt(max b) <= 1e6.
* Ranges are de-duplicated, sorted, and merged when they are close
  (gap <= 1e6 and merged span <= 6e6), so overlapping / repeated ranges
  are sieved once and answered from the same pass.
* A merged group whose span is wide is counted with an odd-only segmented
  sieve (bytearray + slice assignment, primes starting at their square so
  a sieving prime inside the range is never crossed out).
* A narrow group is counted per range by sieving with the small primes
  and running a deterministic Miller-Rabin test (bases 2, 3, 5, 7, 11 --
  exact for every n < 2,152,302,898,747 by Jaeschke 1993, hence for every
  n < 1e12) on the survivors.  Very small ranges skip the sieve and test
  directly.
"""

import glob
import os
import sys
from bisect import bisect_right
from itertools import compress
from math import isqrt

# --- tuning knobs (measured locally; see NOTES.md) -----------------------
MERGE_GAP = 1_000_000    # merge ranges closer than this (numbers between)
MERGE_SPAN = 6_000_000   # never sieve a merged span wider than this
WIDE_SPAN = 30_000       # span at/above this -> segmented sieve
NARROW_BOUND = 10_000    # widest small-prime bound used for narrow ranges
TINY_SPAN = 128          # span at/below this -> Miller-Rabin each odd directly

_MR_BASES = (2, 3, 5, 7, 11)
_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def _primes_upto(limit):
    """All primes <= limit (limit <= 1e6): odd-only sieve, list built with
    itertools.compress (about 3x faster than a list comprehension here)."""
    if limit < 2:
        return []
    size = (limit + 1) // 2
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0  # 1 is not prime
    for i in range(3, isqrt(limit) + 1, 2):
        if sieve[i // 2]:
            j = (i * i - 1) // 2
            sieve[j::i] = bytes((size - 1 - j) // i + 1)
    return [2] + list(compress(range(1, limit + 1, 2), sieve))


def _is_prime_mr(n):
    """Deterministic Miller-Rabin for n < 2,152,302,898,747 (Jaeschke);
    n odd, n > 37, and not divisible by any prime <= 37 (callers
    guarantee this)."""
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    nm1 = n - 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def _is_prime_small(n):
    """Exact primality for any n (trial division, then Miller-Rabin)."""
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    return _is_prime_mr(n)


def _sieve_odds(lo, hi, primes):
    """bytearray over the odds lo..hi (lo, hi odd): 1 == possibly prime.

    Crosses out multiples of each prime p starting at p*p, so a sieving
    prime that lies inside the range stays marked prime.
    """
    size = (hi - lo) // 2 + 1
    seg = bytearray(b"\x01") * size
    npr = bisect_right(primes, isqrt(hi))
    sz1 = size - 1
    for p in primes[:npr]:
        m = (lo + p - 1) // p * p
        pp = p * p
        if m < pp:
            m = pp
        if not m & 1:
            m += p
        k = (m - lo) // 2
        seg[k::p] = bytes((sz1 - k) // p + 1)
    return seg


def _count_narrow(a, b, primes):
    """Count primes in [a, b] (narrow): sieve by small primes, Miller-Rabin
    the survivors.  If sqrt(b) is within the small-prime bound the sieve
    alone is exact and no Miller-Rabin runs at all."""
    cnt = 1 if a <= 2 <= b else 0
    lo = a | 1
    if lo < 3:
        lo = 3
    if lo > b:
        return cnt
    hi = b if b & 1 else b - 1
    size = (hi - lo) // 2 + 1
    if size <= TINY_SPAN // 2:
        for i in range(size):
            if _is_prime_small(lo + 2 * i):
                cnt += 1
        return cnt
    seg = bytearray(b"\x01") * size
    # Small ranges: sieving to 1,000 is cheapest.  Wider narrow ranges
    # repay sieving to 10,000 with fewer Miller-Rabin calls.
    bound = NARROW_BOUND if size >= 7500 else 1000
    for p in primes:
        if p < 3:
            continue
        if p > bound:
            break
        pp = p * p
        if pp > hi:
            break
        m = (lo + p - 1) // p * p
        if m < pp:
            m = pp
        if not m & 1:
            m += p
        k = (m - lo) // 2
        seg[k::p] = bytes((size - 1 - k) // p + 1)
    if isqrt(hi) <= bound:
        return cnt + seg.count(1)
    i = seg.find(1)
    while i != -1:
        if _is_prime_mr(lo + 2 * i):
            cnt += 1
        i = seg.find(1, i + 1)
    return cnt


def solve(ranges):
    """ranges: list of (a, b). Returns list of counts, in input order."""
    if not ranges:
        return []
    # De-duplicate exact repeats (the batch may repeat a range).
    uniq = {}
    for a, b in ranges:
        uniq.setdefault((a, b), None)
    ordered = sorted(uniq)
    max_b = max(b for _, b in ordered)
    # Group close ranges first: grouping decides whether any wide sieve
    # is needed, so narrow-only batches never pay for primes up to 1e6.
    groups = []
    i = 0
    n = len(ordered)
    while i < n:
        ga, gb = ordered[i]
        j = i + 1
        while j < n:
            na, nb = ordered[j]
            if na - gb - 1 <= MERGE_GAP and nb - ga + 1 <= MERGE_SPAN:
                if nb > gb:
                    gb = nb
                j += 1
            else:
                break
        groups.append((ordered[i:j], ga, gb))
        i = j
    need_wide = any(gb - ga + 1 >= WIDE_SPAN for _, ga, gb in groups)
    limit = isqrt(max_b) if need_wide else min(isqrt(max_b), NARROW_BOUND)
    primes = _primes_upto(limit)
    # primes[0] is 2; the odd sieves start at 3.
    sieve_primes = primes[1:]

    answers = {}
    for group, ga, gb in groups:
        if gb - ga + 1 >= WIDE_SPAN:
            # One segmented sieve over the whole group; answer each range
            # from its slice of the odd array.
            lo = ga | 1
            if lo < 3:
                lo = 3
            if lo <= gb:
                hi = gb if gb & 1 else gb - 1
                seg = _sieve_odds(lo, hi, sieve_primes)
                for a, b in group:
                    c = 1 if a <= 2 <= b else 0
                    o1 = a | 1
                    if o1 < 3:
                        o1 = 3
                    if o1 > b:
                        answers[(a, b)] = c
                        continue
                    o2 = b if b & 1 else b - 1
                    k1 = (o1 - lo) // 2
                    k2 = (o2 - lo) // 2 + 1
                    answers[(a, b)] = c + seg.count(1, k1, k2)
            else:
                for a, b in group:
                    answers[(a, b)] = 1 if a <= 2 <= b else 0
        else:
            for a, b in group:
                answers[(a, b)] = _count_narrow(a, b, sieve_primes)
    return [answers[(a, b)] for a, b in ranges]


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        ins = sorted(glob.glob("/input/*.in"))
        if not ins:
            return 1
        in_path = ins[0]
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/" + os.path.basename(in_path)[:-3] + ".out"
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    ranges = [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
    results = solve(ranges)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, results)) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
