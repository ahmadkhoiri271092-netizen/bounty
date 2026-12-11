# Notes — Minimum Spanning Tree Blitz

## Algorithm choice: Kruskal + union-find

Kruskal fits every hidden test shape in this bounty:

- **Sparse graphs (up to 50,000 vertices, 100,000 edges):** sorting 100k
  edges with Timsort is ~10–30 ms; the union-find scan is linear-ish.
- **Dense graph (390 vertices, ~78k edges):** sorting still dominates and
  is cheap; a heap-based Prim would push ~78k heap entries with
  Python-level per-edge work and lose.
- **Many equal weights / repeated edges / loops:** Kruskal is correct
  regardless of tie order (the MST total is unique even when the tree
  is not); loops are skipped with one cheap `u == v` check before the
  two finds; repeated edges are handled naturally.
- **Disconnected graphs:** if fewer than `n - 1` edges are taken, the
  answer is `-1` — including a vertex on no edge, which union-find
  catches because its component is never joined.
- **Huge weights (up to 2^62 - 1, totals past 2^63):** Python ints are
  exact — no float parsing, no 64-bit overflow. Weights are never
  converted to float and never truncated.

## Why it is fast (constant factors)

The score is CPU time, so the hot paths avoid Python-level overhead:

- **Parsing:** one `read()`, one C `bytes.split()`, one C `map(int, ...)`
  over all tokens. No per-line reads, no `sys.stdin` text decoding.
- **Edge build:** `list(zip(nums[4::3], nums[2::3], nums[3::3]))` builds
  `(weight, u, v)` tuples with C-speed slicing and zip — no Python loop.
- **Sort:** plain `edges.sort()` on tuples orders by weight first, all
  in C (Timsort).
- **Union-find:** `find` is inlined in the scan loop with path halving
  (no function-call overhead per edge); union by size keeps trees
  shallow. Local aliases (`par`, `sz`) avoid attribute/global lookups.
- **Early exits:** `n == 1` answers `0` at once; `m < n - 1` answers
  `-1` at once (a spanning tree needs `n - 1` edges); the scan stops
  the moment `n - 1` edges are taken, so the tail of a sorted edge
  list is never touched.
- **No waste:** single output write, no prints, no extra imports
  beyond `os`.

## Correctness checks

Tested against all 7 public examples shipped in the kit
(`ex1`–`ex6` plus the 17,600-vertex / 50,600-edge practice test):
all 7 answers match the reference outputs exactly, including the
loop/repeated-edge/big-weight case (answer past 2^63) and the
disconnected cases (`-1`).
