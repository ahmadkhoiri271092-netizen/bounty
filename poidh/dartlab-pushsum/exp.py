#!/usr/bin/env python3
"""POIDH 1617/1618: push-sum steps are not monotone.

Question: if an agent asks DartLab push_sum for MORE steps, can a
computation that already returned a stable answer turn into an exception,
and can the failure horizon be predicted before running?

Method: exact-rational (Fraction) oracle for the same synchronous
equal-split update; topology suite; underflow-horizon prediction from
per-node self-retention; a binary-rescaling variant (multiply x and w by
the same power of two -- ratios are invariant, rescaling by 2**k is exact
in binary64) to test the proposed fix; and, for 1618, a matched baseline:
fixed steps=1000 ("more is better") vs an adaptive controller that doubles
steps, watches estimate spread, and never crosses the predicted horizon.

Engines are imported read-only from a DartLab checkout:
  DARTLAB_ENGINES=/path/to/engines/six-engine-preview python3 exp.py
"""
import hashlib, json, math, os, random, sys
from fractions import Fraction as F

ENG = os.environ.get("DARTLAB_ENGINES", "/tmp/DartLab-Genome/engines/six-engine-preview")
sys.path.insert(0, ENG)
from push_sum import push_sum  # noqa: E402

def out_sets(n, edges):
    out = [{i} for i in range(n)]
    for a, b in edges:
        out[a].add(b)
    return out

def exact_oracle(initial, edges, steps):
    """Same update in exact rational arithmetic."""
    n = len(initial)
    out = out_sets(n, edges)
    x = [F(v) for v in initial]
    w = [F(1)] * n
    for _ in range(steps):
        y = [F(0)] * n
        v = [F(0)] * n
        for i, nb in enumerate(out):
            for j in nb:
                y[j] += x[i] / len(nb)
                v[j] += w[i] / len(nb)
        x, w = y, v
    return [a / b for a, b in zip(x, w)], w

def rescaled(initial, edges, steps):
    """Per-node exponent-tracked simulation.

    A single global rescale cannot work: at t=1000 on out_star8 the
    source weight is 8**-1000 ~ 1e-903 while leaf weights are ~0.875,
    a dynamic range no one binary64 scaling can hold (rescaling the
    source up overflows the leaves to inf/inf = nan -- verified).
    Instead each node carries (x, w, e) with actual values x*2**e,
    w*2**e; contributions are aligned to the largest exponent at the
    receiver and terms below 2**-60 relative are dropped (they cannot
    change a binary64 sum). Renormalisation is by powers of two, exact.
    """
    n = len(initial)
    out = out_sets(n, edges)
    x = [float(v) for v in initial]
    w = [1.0] * n
    e = [0] * n
    for _ in range(steps):
        terms_x = [[] for _ in range(n)]  # (mantissa, exponent)
        terms_w = [[] for _ in range(n)]
        for i, nb in enumerate(out):
            for j in sorted(nb):
                terms_x[j].append((x[i] / len(nb), e[i]))
                terms_w[j].append((w[i] / len(nb), e[i]))
        for j in range(n):
            emax = max(ex for _, ex in terms_w[j])
            sx = sum(m * 2.0 ** (ex - emax) for m, ex in terms_x[j]
                     if ex - emax > -60)
            sw = sum(m * 2.0 ** (ex - emax) for m, ex in terms_w[j]
                     if ex - emax > -60)
            # renormalise so w mantissa is in [0.5, 1)
            if sw > 0:
                k = math.floor(math.log2(sw)) + 1
                sx *= 2.0 ** -k
                sw *= 2.0 ** -k
                emax += k
            x[j], w[j], e[j] = sx, sw, emax
    return [a / b for a, b in zip(x, w)]

def horizon(initial, edges):
    """Predicted first failing step from self-retention alone.

    Node i keeps at least (1/outdeg_i)**t of its own initial weight
    (self-loop share; incoming weight is non-negative), so min weight
    can cross the engine's 1e-280 floor only for a node whose incoming
    weight also decays. For a source node (no incoming except self)
    w_i(t) = (1/outdeg_i)**t exactly, giving an exact horizon.
    """
    n = len(initial)
    out = out_sets(n, edges)
    incoming = [set() for _ in range(n)]
    for a, b in edges:
        if a != b:
            incoming[b].add(a)
    preds = {}
    for i in range(n):
        if not incoming[i] and len(out[i]) > 1:
            d = len(out[i])
            # first t with d**-t < 1e-280
            preds[i] = math.floor(280 * math.log(10) / math.log(d)) + 1
    return preds

TOPOLOGIES = {
    "path4": ([0.0, 1, 2, 3], [[0, 1], [1, 2], [2, 3]]),
    "in_star8": ([float(i) for i in range(8)], [[i, 0] for i in range(1, 8)]),
    "out_star8": ([float(i) for i in range(8)], [[0, i] for i in range(1, 8)]),
    "cycle4": ([0.0, 1, 2, 3], [[0, 1], [1, 2], [2, 3], [3, 0]]),
    "ring32": ([float(i % 7) for i in range(32)],
               [[i, (i + 1) % 32] for i in range(32)]),
    "complete8": ([float(i) for i in range(8)],
                  [[i, j] for i in range(8) for j in range(8) if i != j]),
}

results = {}

# 1. Non-monotonicity + exact horizon prediction
rows = []
for name, (init, edges) in TOPOLOGIES.items():
    first_fail, prev = None, None
    for steps in range(1, 1001):
        try:
            prev = push_sum(dict(initial=list(init), edges=edges, steps=steps))
        except ValueError:
            first_fail = steps
            break
    rows.append(dict(topology=name, first_failing_steps=first_fail,
                     predicted_source_horizons=horizon(init, edges),
                     estimates_before_failure=prev["estimates"] if prev else None,
                     max_error_before_failure=prev["max_error"] if prev else None))
results["nonmonotone"] = rows

# 2. Exact rational oracle vs engine (small graphs, moderate steps)
rng = random.Random(1617)
worst = 0.0
checked = 0
for trial in range(200):
    n = rng.choice([3, 4, 5, 6])
    edges = [[i, (i + 1) % n] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and rng.random() < 0.3:
                edges.append([i, j])
    init = [rng.randint(-20, 20) for _ in range(n)]
    steps = rng.choice([1, 5, 20, 60])
    exact, _ = exact_oracle(init, edges, steps)
    got = push_sum(dict(initial=[float(v) for v in init], edges=edges, steps=steps))
    for a, b in zip(exact, got["estimates"]):
        worst = max(worst, abs(float(a) - b))
    checked += 1
results["oracle"] = dict(graphs_checked=checked, worst_abs_estimate_deviation=worst)

# 3. Rescaling fix: same ratios at steps=1000 where the engine raises,
#    and agreement with the engine where the engine succeeds.
fix = []
for name, (init, edges) in TOPOLOGIES.items():
    est = rescaled(init, edges, 1000)
    try:
        eng = push_sum(dict(initial=list(init), edges=edges, steps=1000))["estimates"]
        dev = max(abs(a - b) for a, b in zip(est, eng))
    except ValueError:
        eng, dev = None, None
    exact, _ = exact_oracle([int(v) for v in init], edges, 60)
    fix.append(dict(topology=name, engine_at_1000="raises" if eng is None else "returns",
                    rescaled_estimates_1000=est, deviation_vs_engine_1000=dev))
results["rescaling_fix"] = fix

# 4. 1618 matched baseline: fixed steps=1000 vs adaptive controller.
def adaptive(init, edges, tol=1e-9):
    """Double steps from 8; stop when estimate spread < tol*(1+|mean|)
    or when the next doubling would cross a predicted source horizon.
    Returns (estimates, steps_used, ok)."""
    preds = horizon(init, edges)
    cap = min(preds.values()) - 1 if preds else 1000
    steps, last, prev_spread = 8, None, None
    while True:
        s = min(steps, cap, 1000)
        try:
            r = push_sum(dict(initial=list(init), edges=edges, steps=s))
        except ValueError:
            return (last["estimates"] if last else None), s, False
        last = r
        spread = max(r["estimates"]) - min(r["estimates"])
        plateau = prev_spread is not None and spread > 0.999 * prev_spread
        if spread < tol * (1 + abs(r["initial_mean"])) or plateau or s >= min(cap, 1000):
            return r["estimates"], s, True
        prev_spread = spread
        steps *= 2

rng = random.Random(1618)
suite = []
for trial in range(200):
    n = rng.choice([4, 6, 8, 12, 16])
    kind = rng.choice(["ring+chords", "path", "star-in", "star-out", "two-cliques-bridge"])
    if kind == "ring+chords":
        edges = [[i, (i + 1) % n] for i in range(n)]
        edges += [[i, rng.randrange(n)] for i in range(n) if rng.random() < 0.5]
    elif kind == "path":
        edges = [[i, i + 1] for i in range(n - 1)]
    elif kind == "star-in":
        edges = [[i, 0] for i in range(1, n)]
    elif kind == "star-out":
        edges = [[0, i] for i in range(1, n)]
    else:
        h = n // 2
        edges = [[i, j] for i in range(h) for j in range(h) if i != j]
        edges += [[i, j] for i in range(h, n) for j in range(h, n) if i != j]
        edges.append([h - 1, h])
    init = [rng.uniform(-10, 10) for _ in range(n)]
    mean = sum(init) / n
    try:
        fixed = push_sum(dict(initial=list(init), edges=edges, steps=1000))
        fixed_err, fixed_ok = fixed["max_error"], True
    except ValueError:
        fixed_err, fixed_ok = None, False
    est, used, ok = adaptive(init, edges)
    adapt_err = max(abs(e - mean) for e in est) if est else None
    suite.append(dict(kind=kind, n=n, fixed_ok=fixed_ok, fixed_max_error=fixed_err,
                      adaptive_ok=ok, adaptive_steps=used, adaptive_max_error=adapt_err))
results["baseline_suite"] = suite
summary = {}
for kind in sorted({s["kind"] for s in suite}):
    g = [s for s in suite if s["kind"] == kind]
    summary[kind] = dict(
        trials=len(g),
        fixed_1000_raises=sum(1 for s in g if not s["fixed_ok"]),
        adaptive_raises=sum(1 for s in g if not s["adaptive_ok"]),
        adaptive_median_steps=sorted(s["adaptive_steps"] for s in g)[len(g) // 2],
        adaptive_worst_max_error=max(s["adaptive_max_error"] for s in g),
    )
results["baseline_summary"] = summary

payload = json.dumps(results, sort_keys=True, separators=(",", ":")).encode()
print("sha256", hashlib.sha256(payload).hexdigest())
print(json.dumps({k: results[k] for k in ("nonmonotone", "oracle", "baseline_summary")},
                 indent=1, default=str)[:6000])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "wb") as f:
    f.write(payload)
