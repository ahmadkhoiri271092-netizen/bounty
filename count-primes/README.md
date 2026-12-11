# Count Primes, Fast

Fastest-Python entry for the make.fun bounty **"Count Primes, Fast:
Fastest Python Program"**. Counts the primes in each range of a batch,
for ranges below one trillion.

## Run

The grader runs it once per test case with the batch mounted at
`/input/<id>.in`; the program writes one count per line to
`/output/<id>.out`:

```sh
python3 main.py
```

Locally, pass the files explicitly:

```sh
python3 main.py <input.in> <output.out>
```

Input: one range `a b` per line (inclusive, `1 <= a <= b < 10^12`,
each range at most 1,000,000 wide). Output: one prime count per line,
in input order.

## How it works

See [NOTES.md](NOTES.md). In short: one sieve builds the primes up to
sqrt(max b); close ranges are merged and sieved once with an odd-only
segmented sieve; narrow ranges are sieved by small primes and the
survivors are tested with a deterministic Miller-Rabin test
(bases 2, 3, 5, 7, 11 — exact below 2,152,302,898,747).
