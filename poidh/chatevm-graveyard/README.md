# The Graveyard Shift — ChatEVM × poidh

A séance for forgotten poidh bounties. Built for
[poidh bounty #1601](https://poidh.xyz/base/bounty/1601)
("Build the coolest thing using ChatEVM x poidh").

**Live app:** https://raw.githack.com/ahmadkhoiri271092-netizen/bounty/main/poidh/chatevm-graveyard/index.html

## What it does

Eight real poidh bounties that are still open with **zero claims** are shown as
tombstones, fetched live from poidh's public data endpoint
(`https://poidh.xyz/<chain>/bounty/<id>/data`, CORS `*`) in the visitor's
browser — reward, claim count, age, and status are never staged or cached here.
A "dust score" (days forgotten × reward ÷ (claims + 1)) ranks the graveyard.

Click a tombstone (or summon any poidh bounty by chain + number) and hold the
séance: the bounty's title is distilled into the model's tiny window and sent
to the **real ChatEVM model contract on Ethereum mainnet**
(`0x3165ad535cfde975687fcb1999a7b6f8e9b1c6d0`, `chat(bytes)`, selector
`0x5277e753`) via a free `eth_call` (~10M gas of inference, zero gas paid).
The reply, the exact text the model read, and its seed are shown verbatim,
with a copyable `cast call` command to replay the exact call.

Under the ghost's words, the page gives an honest, deterministic
"resurrection plan": an omen drawn from the reply seed, a rescue angle from
the bounty's live claim count/age, and a proof checklist mined from the
bounty's own description. The model's words and the page's reading of them
are labelled as such — no pretending a 200k-parameter model wrote your strategy.

Extras: a free-form "ask the ghost" box (straight to the model), a copyable
resurrection post, a downloadable epitaph card (PNG, drawn on canvas), the
model's live `card()` JSON in the footer, and a custom OG image (`og.svg`)
referencing bounty #1601.

## The 12-token trap (verified live)

ChatEVM **reverts** with `"too long"` past 12 BPE tokens, and long words burn
tokens fast: `"interview politician about crypto"` reverts, while
`"interview politician"` answers. So the app distils titles to ~5 words and,
on a too-long revert, automatically drops the last word and asks again — a
séance never dies on a long title. The receipt always shows the exact prompt
that was finally asked.

## Run it

One static file, no build, no dependencies, no wallet, no backend, no API keys:

```sh
# any static server, or just open the file
python3 -m http.server
# then visit http://localhost:8000/index.html
```

It talks only to: poidh's public data endpoint, and public Ethereum RPCs
(publicnode / drpc / mevblocker, with fallback) for `eth_call` to ChatEVM.
As long as those exist, it runs indefinitely without maintenance.

## Credits & contracts

- [ChatEVM](https://chatevm.abxfs.app) by [@RyleyOh](https://x.com/RyleyOh)
  (ryley-o.eth, CC0) — model (Ethereum mainnet):
  [`0x3165ad535cfde975687fcb1999a7b6f8e9b1c6d0`](https://etherscan.io/address/0x3165ad535cfde975687fcb1999a7b6f8e9b1c6d0)
- [poidh](https://poidh.xyz) — pics or it didn't happen ·
  [docs](https://docs.poidh.xyz) · poidh v3 core (Base):
  [`0x5555Fa783936C260f77385b4E153B9725feF1719`](https://basescan.org/address/0x5555Fa783936C260f77385b4E153B9725feF1719)

## License

MIT (this app). ChatEVM itself is CC0.
