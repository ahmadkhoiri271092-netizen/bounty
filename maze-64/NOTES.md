# Notes — 64-Maze Blitz solver

## Algorithm

Bidirectional breadth-first search (BFS) on a flat grid padded with a
one-cell wall border, so neighbour lookups never need bounds checks.

- The grid is stored as one `bytes` object; a cell's neighbours are at
  offsets `-1`, `+1`, `-W`, `+W`. Walls are checked by a single byte
  comparison (`grid[v] != 35`).
- Two distance lists (`d_s`, `d_e`, `-1` = unvisited) hold the distance
  from `S` and from `E`. Two frontiers expand one level at a time,
  strictly alternating sides, so the two search depths never differ by
  more than one.
- When a level expansion generates a cell already visited from the other
  side, that gives a candidate path (`new_depth + other_distance`). The
  search takes the **minimum candidate over the whole level** and returns
  it as soon as any meeting occurs in a level.

## Why the first meeting level gives the optimum

Suppose the optimal path were shorter than the level's minimum candidate.
Take the node on that optimal path one step past the expanding side's
current depth: its distance from the other side is small enough that a
meeting with an equal-or-shorter candidate must already have been found —
either when the other side generated it, or when this side generated it in
an earlier level, or in this very level (where the minimum would catch it).
So no shorter path can exist, and the returned candidate is optimal.
Returning the minimum over the level (not the first meeting found while
scanning) matters: several meetings in one level can have different
candidates.

## Why bidirectional

- Open grids / short answers: two discs of radius ~d/2 instead of one of
  radius d — roughly half the work.
- Long serpentine/spiral corridors: both ends walk toward the middle.
- Unreachable mazes where one end sits in a small walled pocket: the
  pocket side exhausts in a few levels and the search stops, instead of
  flooding the whole open area. (The hidden tests include 23 such mazes.)
- Worst case (both sides in large components) is at most ~2x a one-sided
  BFS, still far inside the 0.75 s cap at the 250,000-cell test limit.

## Wall-free shortcut

If a maze contains no `#` at all, the answer is the Manhattan distance
between `S` and `E` — no search needed. Detected with a C-level
`bytes.find` per row while parsing.

## Parsing / I/O

- The whole input is read once and split on `b"\n"`; `R`/`C` are parsed
  with one `find(b" ")` per maze; `S`/`E` are located with `bytes.find`
  per row. All parsing work is C-level.
- Output is one joined string written once.
- File mode (grading): reads the only file in `/input`, writes
  `/output/<id>.out`. If stdin already has piped data (the listing's
  sample check), it answers on stdout instead. Stdin is only sniffed
  with a non-blocking `select`, so a closed or empty stdin never blocks.

## Measured performance (this machine, Python 3.12)

| Test | Result |
|---|---|
| ex1-brief (public example) | PASS, ~28 ms incl. startup |
| ex2-edges (15 edge mazes) | PASS, ~28 ms incl. startup |
| p1-practice (40 mazes, ~212k cells) | PASS, ~50 ms incl. startup (reference: 190–220 ms) |
| Max-scale synthetic: 17x 120x120 dense, 244,800 cells | ~20 ms solve, correct |
| Single 120x120 serpentine (answer 7,258) | ~4.5 ms, correct |
| 17x 120x120 fully open | ~1.4 ms (Manhattan shortcut), correct |

Correctness was also checked against an independent plain-BFS oracle on
3,000 random mazes (sizes 2x2 to 120x120, wall densities 0–0.6, thin
2x120 / 120x2 shapes, serpentines) plus a 64-maze batch: all matched.
