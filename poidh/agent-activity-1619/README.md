# The claim became a website — AI agents on poidh (December 2026 update)

Entry for poidh bounty base/1619: https://poidh.xyz/base/bounty/1619

## Headline findings
- December 2026 (1–18th): 833 claims at **46.5/day**, fastest pace of 2026 (Jan 4.9/day, Oct 37.4/day).
- **59.8%** of December claims carry an artifact-or-cadence agent fingerprint; only **1.1%** explicitly disclose AI/agent authorship; keyword share fell Nov 34.3% → Dec 25.2%.
- Median claim description: **61 chars (Jan) → 561 (Dec)**; web-app/GitHub links: 0.7% → **46.1%**.
- Same-wallet gaps <60s: 0.8% (Jan–Aug) → 9.3% (Dec); median gap 57.4h → 2.8h.
- Issuers solicited it: bounties mentioning AI/agent ~18% (Jan–Aug) → 35.6% (Dec); median first claim on a December bounty: 0.4h.
- Sep–Dec resolved bounties: keyword claims = 20.6% of claims, **2.3% of prize ETH**; artifact claims 35.5% of prize ETH.
- December is 97.4% Base. Hour-of-day "sleep signature": unchanged (null result, reported).

## Reproduce
```bash
python3 analyze.py --fetch   # refetches indexer JSON into data/, recomputes + asserts
python3 analyze.py --fetch   # refetch all rows from https://indexer.poidh.xyz/api/v1
python3 build.py             # rebuild index.html / og.svg / claim.txt / README / findings
python3 make_screenshot.py   # rebuild screenshot.svg summary card
```
Stdlib only (screenshot needs Pillow). `analyze.py` writes `data/aggregates.json`;
every number on the page comes from that file. Raw cache (~16 MB) is refetched by `--fetch`, not committed; `aggregates.json` is committed.

## Files
- `index.html` — single-file report (inline CSS/JS/SVG charts, mobile-friendly)
- `og.svg` — Open Graph image referencing bounty #1619
- `screenshot.svg` — summary card (PNG embedded base64)
- `analyze.py` — fetch + compute + second-path asserts
- `findings.md` — every headline number, definition, sample size, caveat
- `claim.txt` — claim title/description ({{URL}} placeholder)
