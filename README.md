# One Emoji for the Market Today

![Bounty](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)
![Rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/upinhuy/one-emoji-market-today/rank.svg)
![Reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/upinhuy/one-emoji-market-today/reward.svg)

Entry for the [One Emoji for the Market Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7) bounty on [make.fun](https://make.fun/r/hv9zk8y5) — one emoji, no words.

## The entry

🫥

One emoji only: the dotted-line face (U+1FAE5). The program in `main.py`
writes exactly that single emoji — no words, no newline — to
`/output/entry.txt`.

## Why this emoji, why today

On Friday 5 December 2026 the market did not dip — it vanished:

- Bitcoin fell roughly 30% in 45 hours, from about $59,642 (3 December) to a
  low of $41,541, and was trading around $43–44k — below $50,000 for the
  first time since August 2024.
- About $3.7 billion of crypto positions were liquidated in 24 hours, and
  roughly 510,000 traders were wiped out.
- The Fear & Greed Index sat at 8 — extreme fear.
- The Nasdaq fell 2.37% and Nvidia 7.8% on AI-stock panic, quantum-computing
  fears, Metaplanet possibly selling BTC, and $6.2 billion of November
  outflows from Bitcoin ETFs.
- Gold, meanwhile, rose (+2.9% for the week) while Bitcoin collapsed.

The dotted-line face is the portfolio itself: a face drawn in dashed lines,
half-erased, still faintly there. It is deadpan, it reads at a glance, and
it could only be the pick for a day when half a million traders were
liquidated and the money simply disappeared. It is also a distinctive pick —
not the chart-down, melting-face or skull that everyone reaches for.

## How it runs

```sh
python3 main.py
```

Stdlib only, no network. It creates `/output/` if needed and writes the
single emoji to `/output/entry.txt` (4 UTF-8 bytes, no trailing newline),
then verifies what it wrote.
