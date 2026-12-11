#!/usr/bin/env python3
"""64-Maze Blitz solver: exact shortest path (4-directional) for a batch of
grid mazes.

Reads the only file in /input (<id>.in) and writes /output/<id>.out: one line
per maze, the fewest steps from 'S' to 'E', or -1 if unreachable.

Method: bidirectional breadth-first search over a flat grid padded with
walls, expanding one level at a time and alternating sides. When a level
expansion first meets the other side, the smallest candidate found in that
whole level is the optimum (candidates only grow in later levels), so the
search stops there. That explores far less than a one-sided BFS on open
grids, long corridors and mazes where one end sits in a small pocket.
A maze with no walls at all is answered directly by Manhattan distance.
"""

import os
import sys

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _expand(q, d_own, d_other, depth, grid, w, _WALL=35):
    """Expand one BFS level (nodes in q are at distance `depth`).

    Returns (next_frontier, best): `best` is the shortest S-E path found
    while expanding this level, or -1 if the frontiers did not meet.
    """
    nd = depth + 1
    nq = []
    ap = nq.append
    best = -1
    for u in q:
        v = u - 1
        if d_own[v] < 0 and grid[v] != _WALL:
            dv = d_other[v]
            if dv < 0:
                d_own[v] = nd
                ap(v)
            elif best < 0 or nd + dv < best:
                best = nd + dv
        v = u + 1
        if d_own[v] < 0 and grid[v] != _WALL:
            dv = d_other[v]
            if dv < 0:
                d_own[v] = nd
                ap(v)
            elif best < 0 or nd + dv < best:
                best = nd + dv
        v = u - w
        if d_own[v] < 0 and grid[v] != _WALL:
            dv = d_other[v]
            if dv < 0:
                d_own[v] = nd
                ap(v)
            elif best < 0 or nd + dv < best:
                best = nd + dv
        v = u + w
        if d_own[v] < 0 and grid[v] != _WALL:
            dv = d_other[v]
            if dv < 0:
                d_own[v] = nd
                ap(v)
            elif best < 0 or nd + dv < best:
                best = nd + dv
    return nq, best


def _solve(grid, w, s, e):
    """Shortest S-E path length on the padded flat grid, or -1."""
    if s == e:
        return 0
    n = len(grid)
    d_s = [-1] * n
    d_e = [-1] * n
    d_s[s] = 0
    d_e[e] = 0
    q_s = [s]
    q_e = [e]
    a = 0
    b = 0
    while q_s and q_e:
        q_s, best = _expand(q_s, d_s, d_e, a, grid, w)
        if best >= 0:
            return best
        if not q_s:
            return -1
        a += 1
        q_e, best = _expand(q_e, d_e, d_s, b, grid, w)
        if best >= 0:
            return best
        if not q_e:
            return -1
        b += 1
    return -1


def _run(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        sp = lines[idx].find(b" ")
        r = int(lines[idx][:sp])
        c = int(lines[idx][sp + 1:])
        idx += 1
        w = c + 2
        parts = [b"#" * w]
        s = -1
        e = -1
        has_wall = False
        base = w
        for _ in range(r):
            row = lines[idx]
            idx += 1
            j = row.find(b"S")
            if j >= 0:
                s = base + 1 + j
            j = row.find(b"E")
            if j >= 0:
                e = base + 1 + j
            if not has_wall and row.find(b"#") >= 0:
                has_wall = True
            parts.append(b"#" + row + b"#")
            base += w
        parts.append(b"#" * w)
        if not has_wall:
            # Fully open maze: shortest path is the Manhattan distance.
            sr, sc = divmod(s, w)
            er, ec = divmod(e, w)
            out.append(str(abs(sr - er) + abs(sc - ec)))
            continue
        grid = b"".join(parts)
        out.append(str(_solve(grid, w, s, e)))
    return ("\n".join(out) + "\n").encode()


def _stdin_data():
    """Bytes already waiting on stdin, without ever blocking.

    The grader closes stdin, so this returns b"" there and the program uses
    /input. A piped sample (``python3 main.py < sample.txt``) is answered
    on stdout instead.
    """
    try:
        import select
        fd = sys.stdin.fileno()
        r, _, _ = select.select([fd], [], [], 0)
        if not r:
            return b""
        chunks = []
        while True:
            chunk = os.read(fd, 65536)
            if not chunk:
                break
            chunks.append(chunk)
            r, _, _ = select.select([fd], [], [], 0)
            if not r:
                break
        return b"".join(chunks)
    except Exception:
        return b""


def main():
    data = _stdin_data()
    if data:
        # Piped input (the listing's sample check): answer on stdout.
        sys.stdout.buffer.write(_run(data))
        return
    # Grading mode: read the only file in /input, write /output/<id>.out.
    names = sorted(os.listdir(INPUT_DIR))
    name = names[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    result = _run(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
