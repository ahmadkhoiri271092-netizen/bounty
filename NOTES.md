# Notes — algorithm and approach

## Problem

Exact 0/1 knapsack, batch of cases. Each case guarantees at least one
of four bounds (rules): n·W ≤ 2,000,000, n·(total value) ≤ 2,000,000,
n ≤ 30, or every usable item fits. N can reach 20,000 and W 10^18, so
no single DP works for all cases — the solver picks per case.

## Per-case method choice

1. **Filter.** Drop items heavier than W and items of value 0 (they
   can never improve the answer).
2. **All fit.** If the usable items' total weight ≤ W, the answer is
   their total value. This alone settles the 15,000-item hidden cases
   in O(n).
3. **Meet in the middle** (n ≤ 30). Split in half, enumerate each
   half's feasible subsets (≤ 2^15 each), keep the right half's Pareto
   frontier (increasing weight, strictly increasing value), and
   binary-search it for each left subset. Exact, and fast when W and
   values are huge (weights up to 10^12, values up to 10^9).
4. **DP over capacities** when W ≤ total value: `dp[c]` = max value
   with weight exactly ≤ c. Cost O(n·W).
5. **DP over values** otherwise: `dp[v]` = min weight achieving
   value v; answer is the largest v with `dp[v] ≤ W`. Cost
   O(n·total value).

## Speed tricks

- Both DPs are a single list comprehension per item over zipped
  slices: `dp[w:] = [a if a >= b+v else b+v for a, b in
  zip(dp[w:], dp)]`. The slices are copied before the comprehension
  runs, so reads always see the previous item's table (true 0/1
  semantics). Benchmarked on the 1.2M-cell case (N=150, W=8000):
  0.060 s, vs 0.178 s for `max()` with indexing and ~0.6 s for an
  explicit reversed loop.
- **Grouping before a DP.** Items sharing a weight w are grouped and
  only the floor(W/w) most valuable are kept (no feasible solution
  can hold more of that weight); likewise per value for the
  value-DP. This collapses the N=20,000, W=60 case from 20,000 items
  to ~280, and is always safe — unlike cross-weight dominance
  pruning, which is *not* valid for 0/1 knapsack (two items can both
  be optimal even when one dominates the other).
- Input is parsed in one shot with `map(int, data.split())`.

## Tests

- All 4 public examples pass byte-for-byte (ex1, ex2, ex3 edges,
  p1 practice: 0.19 s worst case locally).
- 400 random small cases cross-checked against brute-force subset
  enumeration: all match.
- Max-scale synthetic cases modelled on the hidden tests, each
  verified by an independent method (textbook-loop DP or Pareto
  frontier): N=150/W=8000 (0.10 s), N=20,000/W=60 (0.05 s),
  N=20,000/W=4000 with 250 usable (0.09 s), 2× N=500 value-DP
  (0.16 s), MITM n=30 with 10^12 weights (0.09 s), 1,500 small cases
  (0.04 s), N=15,000 all-fit (0.05 s). All well inside the 1–1.6 s
  per-case caps even at the grader's ~4–5× slower speed.
