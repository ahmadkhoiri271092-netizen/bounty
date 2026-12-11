# Shortest Path Blitz — Notes

## Algorithm

Dijkstra's algorithm with a binary heap (`heapq`), exact Python integers
(no floats, so answers past 2^53 stay exact), run once per distinct query
source.

## Why this is fast

1. **One run per source, not per query.** Queries are grouped by source
   before any search. Tests with 50,000 queries over only 25 pairs (6
   sources) therefore cost 6 Dijkstras, and repeated pairs are answered
   from the same settled distance.
2. **Early stop.** The search for a source stops the moment its last asked
   target is popped from the heap with its final distance. Sources whose
   targets are near never explore the whole graph.
3. **No per-source allocation.** A single distance array is reused for all
   sources. Only the nodes actually touched are recorded and reset to INF
   afterwards, so a source with a tiny reach costs O(reach), not O(N).
   This matters on the many-sources tests (hundreds of sources).
4. **Fast parsing.** The whole input is read as bytes and converted with
   `map(int, data.split())`, a C-level loop, instead of per-line parsing.
5. **Zero-weight safe.** Dijkstra handles weight-0 edges and zero cycles
   correctly (non-negative weights); nothing special-cases them away.
   Parallel edges and self-loops are kept as-is; the heap naturally keeps
   the lightest.

## Correctness details

- `s == t` answers `0` without a search (a zero cycle must not count).
- Unreached targets keep the initial `-1`.
- `INF = 2**62`, above any possible path total (`(N-1) * 10**12 < 2.5e16`),
  so no real distance is ever mistaken for infinity.
- A popped heap entry is skipped when its distance no longer matches
  `dist[u]` (stale entry from a later relaxation), never "settled on first
  reach".
- Output is written in the input's query order, one integer per line.
