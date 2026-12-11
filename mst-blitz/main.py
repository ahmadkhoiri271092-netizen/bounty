#!/usr/bin/env python3
"""Minimum Spanning Tree solver — Kruskal with union-find, fast I/O.

Reads the single graph file in /input and writes the MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.
Python 3.13, standard library only.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    in_path = INPUT_DIR + "/" + in_name
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"

    with open(in_path, "rb") as f:
        data = f.read()

    # Fast parse: bytes.split() + map(int, ...) are both C-speed.
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1 or m < n - 1:
        # One vertex is connected with weight 0; fewer than n-1 edges can
        # never connect n vertices.
        ans = 0 if n == 1 else -1
    else:
        # Edges as (weight, u, v) tuples; tuple sort orders by weight first.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue  # loops never belong to a spanning tree
            # find(u) with path halving, inlined (no call overhead)
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            # find(v) with path halving, inlined
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_DIR + "/" + out_name, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
