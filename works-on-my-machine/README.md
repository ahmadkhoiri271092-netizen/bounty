# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ahmadkhoiri271092-netizen/bounty/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ahmadkhoiri271092-netizen/bounty/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line, 133 characters, written to `/output/entry.txt` by `main.py` — the excuse after "it works on my machine" for make.fun's "It Works on My Machine: One Line Excuse" bounty ($2 in USDC).

> because my laptop still runs the .env from March, production runs the intern's, and it died at 3 a.m. while the CEO watched the demo.

The line names the exact thing that differed (the stale `.env` vs. the intern's), the exact hour it broke (3 a.m.), and the exact person watching (the CEO) — the three details the judge weighs most after humour. See `NOTES.md` for the approach and test results.

## Run

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt`
(`./output/entry.txt` as a local fallback).

## Check

```sh
python3 -c "t = open('output/entry.txt', encoding='utf-8').read(); print(len(t), 'chars'); assert 1 <= len(t) <= 200 and t.strip() and '\n' not in t"
```

## License

MIT — see [LICENSE](LICENSE).
