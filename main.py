"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads the batch of cases from the only file in /input and writes one
answer line per case to /output/<id>.out. Standard input is closed and
standard output is not read, so all I/O is through those files.

Input format: first line T, then per case a line "N W" followed by N
lines "weight value". Every case meets at least one of the four bounds
in the rules, so per case we pick the cheapest exact method:

  * every usable item fits in W  -> sum of values (O(n))
  * n <= 30                    -> meet in the middle (O(2^(n/2)))
  * n * W <= n * total value   -> DP over capacities (O(n * W))
  * otherwise                  -> DP over values (O(n * total value))

Both DPs run as list comprehensions over zipped slices, which is the
fastest pure-Python shape we measured (about 3x faster than max() with
indexing and about 10x faster than an explicit reversed loop on a
1.2M-cell case). Before a DP, items sharing a weight (resp. a value)
are grouped and only the best ones that could ever fit are kept:
at most floor(W / w) items of weight w, resp. floor(V / v) items of
value v, can appear in any feasible solution.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def _dp_capacity(items, W):
    """Max value with capacity W; items is a list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # New tail: max(old dp[i], old dp[i - w] + v). The slices are
        # copied before the comprehension runs, so every read sees the
        # previous item's table (0/1, never reuse of the same item).
        dp[w:] = [a if a >= b + v else b + v
                  for a, b in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(items, W, total_value):
    """Min weight for each achievable value; answer is the largest
    value whose min weight fits in W."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp)]
    for val in range(total_value, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(part, W):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def _mitm(items, W):
    """Meet in the middle: enumerate both halves, keep the Pareto
    frontier of the right half, binary-search it for each left sum."""
    half = len(items) // 2
    right = _subsets(items[half:], W)
    right.sort(key=lambda p: (p[0], -p[1]))
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in _subsets(items[:half], W):
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def _group_by_weight(items, W):
    """Keep, per weight w, only the floor(W / w) most valuable items:
    no feasible solution can hold more of that weight."""
    groups = {}
    for w, v in items:
        if w in groups:
            groups[w].append(v)
        else:
            groups[w] = [v]
    out = []
    for w, vals in groups.items():
        k = W // w
        if len(vals) > k:
            vals.sort(reverse=True)
            del vals[k:]
        out.extend((w, v) for v in vals)
    return out


def _group_by_value(items, total_value):
    """Keep, per value v, only the floor(V / v) lightest items."""
    groups = {}
    for w, v in items:
        if v in groups:
            groups[v].append(w)
        else:
            groups[v] = [w]
    out = []
    for v, wts in groups.items():
        k = total_value // v
        if len(wts) > k:
            wts.sort()
            del wts[k:]
        out.extend((w, v) for w in wts)
    return out


def solve_case(items, W):
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    if n == 1:
        return usable[0][1]
    if n <= 30:
        return _mitm(usable, W)
    if W <= total_v:
        return _dp_capacity(_group_by_weight(usable, W), W)
    return _dp_value(_group_by_value(usable, total_v), W, total_v)


def main():
    names = os.listdir('/input')
    # Deterministic pick: /input holds exactly one case file.
    name = sorted(names)[0]
    with open('/input/' + name, 'rb') as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = [(nums[pos + 2 * i], nums[pos + 2 * i + 1])
                 for i in range(n)]
        pos += 2 * n
        out.append(str(solve_case(items, W)))
    stem = name[:-3] if name.endswith('.in') else name
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + stem + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
