[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/gdd-sys/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/gdd-sys/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the make.fun bounty: https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

# One Line for 2027: Bitcoin and AI

`main.py` (Python 3.13 standard library only, no network, no clock, no
randomness) writes one honest, checkable prediction about Bitcoin and AI
agents in 2027 to `/output/entry.txt` (193 characters, UTF-8, one line).

## The prediction (entry.txt)

> By December 2027, one AI-agent payment network will settle $1B+ of Bitcoin in a single month — likely, not certain (~60%): most of it machine-to-machine micropayments, not people buying coffee.

## Why this line

1. **On subject, both halves.** It is a prediction about Bitcoin *and* AI
   agents, and about how the two interact: agents paying agents, with
   Bitcoin as the settlement rail.
2. **Honestly hedged, confidence stated.** "Likely, not certain (~60%)"
   makes the confidence plain instead of promising a guaranteed outcome.
3. **Specific enough to check.** By end of 2027 it is either true or
   false: some AI-agent payment network settles $1B+ of Bitcoin in one
   month, or none does. The threshold ($1B), the window (a single month)
   and the deadline (December 2027) are all named.
4. **A real claim about the interaction, not the consensus.** The
   consensus says "AI agents will use crypto." This line stakes the
   narrower claim that the volume will be machine-to-machine
   micropayments — agent services, arbitrage and API calls settling in
   satoshis — rather than humans spending Bitcoin at retail, which is
   where most agent-payment hype points.
5. **One clear line.** No padding; every clause earns its place.

## Run

```sh
python3 main.py   # writes /output/entry.txt (falls back to ./output/entry.txt)
```

Two runs produce byte-identical output.
