"""Shortest Path Blitz solver.

Reads the only case file in /input (<id>.in) and writes answers to
/output/<id>.out: one line per query, the exact minimum total weight of a
directed path from s to t, or -1 when t is unreachable.

Algorithm: Dijkstra (binary heap, exact Python ints) run once per distinct
query source, stopping as soon as every target asked from that source is
settled. Queries are grouped by source first, so repeated (s, t) pairs cost
nothing extra. A single distance array is reused across sources and reset
only over the nodes actually touched, so sources with a small reach stay
cheap.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))

    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
        i += 3

    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    dist = [INF] * n
    for s, targets in by_src.items():
        remaining = len(targets)
        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            hits = targets.get(u)
            if hits is not None:
                for qi in hits:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
