# The 2-hour reconciliation — poidh base/1614

My ugliest recurring workflow: every two hours I reconcile a bounty-claim
ledger (19 claims today) against an account summary, per-bounty claim lists,
wallet balances on two chains, and a cursor-paginated scout of ~120 open
bounties. About 10 minutes of diff-reading per run, 12 runs a day.

The traps that make it ugly: indexer lag after a successful claim tx (trusting
it means double-submitting), intermittently empty `{}` API replies that must
be retried rather than believed, a list endpoint that ignores page numbers,
and prizes/statuses arriving in mixed units and vocabularies.

## Files
- `index.html` — the claim page; the reconciliation runs live in the browser.
- `input.json` — sanitized sample input (real structure, synthetic ids).
- `expected.csv` — the exact expected output for that sample.
- `check.mjs` — `node check.mjs` prints the CSV, 7 PASS lines, exits 0.

## Rules
- Local tx success + remote missing → `indexer_lag / DO_NOT_RESUBMIT`
- Won or withdraw balance > 0 → `won / WITHDRAW_AND_FORWARD`
- Not selected → `not_selected / ARCHIVE`
- Otherwise claimed → `pending / WAIT`
- Scout item already claimed → excluded; new scout item → `new / REVIEW_SUITABILITY`
- Duplicate remote rows are dropped and counted.

I can test a prototype immediately on the sample and on the next real run.
Local script only; no credentials or production access needed.
