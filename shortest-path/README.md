# Shortest Path Blitz — Fastest Solver

Single-source shortest path solver for large sparse directed graphs with
non-negative integer edge weights. Python 3.13, standard library only.

## What it does

Reads the only case file in `/input/<id>.in` and writes one answer per query
to `/output/<id>.out`: the exact minimum total weight of a directed path
from `s` to `t`, or `-1` when `t` is unreachable. `s == t` answers `0`.

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge,
weight `w`), then `Q` lines `s t` (query).

## How to run

```sh
python3 main.py
```

It reads `/input/<id>.in` and writes `/output/<id>.out`. No arguments, no
standard input/output, no network.

## Approach

Dijkstra with a binary heap, run once per distinct query source and stopped
as soon as every target asked from that source is settled. See `NOTES.md`.
