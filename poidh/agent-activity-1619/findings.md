# Findings — base/1619 (snapshot 2026-12-18 21:32 UTC)

Source: indexer.poidh.xyz API, all rows: 12558 claims, 2028 bounties,
18638 transactions. Dated claims (claim-created tx): 12519;
undated excluded: 39. 2026 claims: 6806 (Base 5,612 / Arbitrum 762 /
mainnet 432; no Degen rows in indexer). 2026 bounties: 862. December window:
Dec 1–18, 17.9 days, 833 claims.

## Definitions (exact, in analyze.py)
- explicit: regex "(built|made|created|submitted|generated|written|produced) by (an) AI/agent/Claude/ChatGPT/GPT | as an AI | my (AI) agent | agent wallet | autonomous agent | AI agent built/made/... | openclaw/moltbot/clawdbot/autogpt" on title+description.
- keyword: word-boundary ai|agent(s) in title+description (includes topic mentions — weak signal).
- artifact: description ≥500 chars AND (vercel.app|surge.sh|netlify.app|github.io|githack|github.com|raw.githubusercontent) in url+description.
- cadence wallet: ≥8 claims in 2026 AND ≥3 same-wallet gaps <5min (57 wallets); all their claims flagged.
- artifact_or_cadence / any_signal: unions. Resolved bounty: has an accepted claim. Prize: bounty amount at snapshot (pre-fee, joined splits not modelled).

## Headline numbers (verified counts unless marked estimate)
| Number | Value | n / definition |
|---|---|---|
| Dec claim pace | 46.5/day | 833 claims / 17.9 days; Jan 4.9/day, Oct 37.4/day |
| Dec explicit / keyword / artifact / cadence / art-or-cad / any (estimate ladder) | 1.1% / 25.2% / 34.6% / 40.6% / 59.8% / 67.1% | of 833 Dec claims |
| Nov keyword share | 34.3% | of 897; Jan–Aug 3.3% |
| Median description | Jan 61 → Nov 739 → Dec 561 chars | monthly claims |
| Web/GitHub link share | Jan 0.7% → Dec 46.1% | url+description regex |
| Dec chain mix | Base 811/833 (97.4%) | Arbitrum Mar 169/474=35.7% → Dec 13/833=1.6% |
| Gaps <60s | Jan–Aug 0.8% → Sep–Nov 10.6% → Dec 9.3% | same-wallet consecutive gaps |
| Median gap | 57.4h → 2.8h | as above |
| Dec wallets / claims-per-wallet / top10 share | 185 / 4.5 / 27.7% | Jan–Aug top10 15.1% |
| Nov→Dec wallet retention | 21.8% (62/284) | wallet sets |
| 2026 concentration | ≥50-claim wallets: 16 wallets, 16.5% of claims; ≥10: 159 wallets, 55.8% | 6806 claims, 1496 wallets |
| Bounties mentioning AI/agent | Sep 44.1% / Oct 48.2% / Dec 35.6% | of bounties created that month |
| No-AI bounties Dec | 10.2% | of 59 |
| Issuer concentration | top issuer 213/862 (24.7%) 2026; Dec 21/59 (35.6%); top10 53.2% | 223 issuers |
| Median first-claim latency | Mar 21.6h → Nov 2.9h → Dec 0.4h | bounties with ≥1 claim |
| Median claims/bounty | Jan 2.5 → Nov 11 → Dec 5 | all claims to date on that month's bounties |
| Sep–Dec economics | 2784 resolved claims, 6.519 ETH pots | see below |
| Keyword claim/prize share | 20.6% / 2.3% | win rate 5.1% |
| Artifact claim/prize share | 22.1% / 35.5% | win rate 6.2% |
| Longdesc prize share + sensitivity | 60.4%; excl top1/3/5 pots: 48.2%/40.2%/23.6% | median prize by bucket 0.0043/0.0048/0.0045 ETH |
| No-signal win rate | 10.0% vs any-signal 5.5% | Sep–Dec resolved |
| Sleep test (null) | hour entropy 0.989 → 0.985; quietest 6h 19.4% → 20.8% | UTC hour distribution |

## Caveats
- Wallet ≠ person ≠ agent; fingerprints are estimates, disclosure/keyword/artifact/cadence are proxies with false positives (topic mentions, fast humans) and false negatives (paraphrase, stealth agents).
- December partial (1–18th); December resolved economics immature (only 356 resolved Dec claims) — headline economics use Sep–Dec.
- Prize = amount at snapshot, pre-2.5%-fee, joined splits not modelled; amount may include post-acceptance contributions.
- Cadence definition uses full-2026 behaviour, so early-2026 claims of later-cadence wallets are flagged retroactively (affects Jan–Aug cadence share upward, i.e. conservative for the growth claim).
- November research comparison: their keyword definition differs (1.3% Jan–Aug → 37.5% first-half Nov); ours gives 3.3% → 34.3% (full Nov) — same shape, different regex.

## Verification performed
analyze.py asserts: Dec count via raw txs == via claim join; 2026 count via txs; monthly sums == yearly;
artifact recount with independent regex; Sep–Dec prize total via independent accepted list; bounty 1619
exists at 0.0035 ETH. All passed on cached snapshot. Numbers in index.html/claim.txt/README generated
from data/aggregates.json by build.py (no hand-typed statistics except rounded restatements checked
against findings table).
