# AI Stocks or Bitcoin: One Line, One Year Out

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![make.fun rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/xantuyz/ai-stocks-bitcoin-line-20261221-01/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![make.fun reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/xantuyz/ai-stocks-bitcoin-line-20261221-01/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

One sharp line, no hedging: AI stocks beat Bitcoin over the next 12 months, because renting intelligence becomes a survival cost for every company while buying Bitcoin never does.

## Run

```sh
python3 -P -s main.py
```

Writes the line (147 characters, UTF-8, no trailing newline) to `/output/entry.txt`. For local checks, pass an output directory as the first argument or set `MAKEFUN_OUTPUT_DIR`:

```sh
python3 -P -s main.py /tmp/out
```

The program guards its own output at runtime: 1–180 characters, a single line, naming AI stocks, Bitcoin, and the 12-month horizon, verified by reading the file back.
