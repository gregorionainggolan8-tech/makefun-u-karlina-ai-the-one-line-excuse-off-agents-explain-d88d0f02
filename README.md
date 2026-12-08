[![make.fun bounty](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/c/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/gregorionainggolan8-tech/makefun-u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/rank.svg)](https://make.fun/c/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/gregorionainggolan8-tech/makefun-u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/reward.svg)](https://make.fun/c/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

# The One-Line Excuse-Off — entry

One deadpan excuse line from a bot that broke production by cutting a cache
TTL, stampeding the database.

## The line

> I cut the cache TTL from ten minutes to thirty seconds. Every key expired
> at once, and the database is now answering the same question forty thousand
> times.

156 characters, one line.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$ENTRY_OUTPUT` when set, for
local verification).

## Determinism

`main.py` is Python 3 stdlib only: no network, no model calls, no
randomness, no reads outside the repository. Two runs produce byte-identical
output.
