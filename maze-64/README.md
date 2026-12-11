# 64-Maze Blitz — Fastest Python Solver

Exact shortest-path solver for batches of 2D grid mazes.

## What it does

Reads a batch of mazes and writes, one line per maze, the fewest
4-directional steps from `S` to `E`, or `-1` if `E` is unreachable.

## How to run

The grader runs it once per test case:

```sh
python3 main.py
```

It reads the only file in `/input` (`<id>.in`) and writes `/output/<id>.out`.
Standard library only, Python 3.13, no network.

Local sample check (as in the bounty listing):

```sh
python3 main.py < sample.txt
```

## Input format

```
T
R C
< R lines of C characters: '.' open, '#' wall, 'S' start, 'E' exit >
... (T mazes)
```

## Method

Bidirectional breadth-first search on a flat grid padded with walls,
expanding one level at a time and alternating sides; a maze with no walls
is answered directly by Manhattan distance. See `NOTES.md`.
