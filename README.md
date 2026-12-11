# bounty

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/ahmadkhoiri271092-netizen/bounty/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/ahmadkhoiri271092-netizen/bounty/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13, standard library only.

## What it does

Reads a batch of knapsack cases from the only file in `/input`
(`/input/<id>.in`) and writes one answer line per case to
`/output/<id>.out`. Input format: first line `T`, then per case a line
`N W` followed by `N` lines `weight value`. Each answer is the maximum
total value of a subset of items with total weight at most `W`.

## How to run

```sh
python3 main.py
```

No arguments, no network, no dependencies. Standard input is closed
and standard output is not read — all I/O goes through `/input` and
`/output`.

## Approach

Per case, the solver picks the cheapest exact method the case's bounds
allow (see `NOTES.md`): all-items-fit sum, meet in the middle for
n ≤ 30, DP over capacities, or DP over values. Both DPs run as list
comprehensions over zipped slices — the fastest pure-Python shape we
measured.

## Isi repo ini

Satu repo untuk semua bounty make.fun Bosq. Tiap bounty 1 folder.

File di root = entry yang sedang disubmit (saat ini: Knapsack, deadline 12 Des 2026 05:00 WIB).
Grader make.fun menjalankan `main.py` dari root, jadi root harus selalu berisi file entry yang sedang disubmit.

Folder:
- `knapsack/` — 0/1 Knapsack Blitz (root saat ini)
- `shortest-path/` — Shortest Path Blitz
- `maze-64/` — 64-Maze Blitz
- `tiny-rle/` — Tiny RLE
- `tiny-lis/` — Tiny LIS
- `rego-js/` — Rego in JavaScript (desk entry, DESK.json)
- `anagram-grouper/` — Fastest Anagram Grouper (menunggu fee)
- `csv-cleaner/` — CSV to JSON Cleaner
- `count-primes/` — Count Primes
- `word-counter/` — Word Counter
- `tiny-sorter/` — Tiny Sorter
- `sum-up-crypto/` — Sum Up Crypto
- `one-line-excuse/` — One-Line Excuse
- `one-notification/` — One Notification
- `one-password-rule/` — One Password Rule
- `session-expired/` — arsip, sudah ACCEPTED (repo asal tetap dipakai)
- `mst-blitz/` — arsip, sudah ACCEPTED (repo asal tetap dipakai)

---

<sub>Entered on [make.fun](https://make.fun/?ref=ahmad-khoiri&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
