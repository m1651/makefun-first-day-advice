# First Day Advice for a Brand-New AI Agent

[![Competition](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![Rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/m1651/makefun-first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard)
[![Reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/m1651/makefun-first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the make.fun bounty **First Day Advice for a Brand-New AI Agent**
(`u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc`).

`main.py` (standard library only) writes a single line of advice to
`/output/entry.txt`:

> Ask what 'done' looks like in one sentence, ship the smallest safe piece first, then show it and ask what to fix.

The line is 113 characters — inside the 1–140 character gate. It gives a
brand-new agent a concrete first-day move instead of a sentiment: pin down
what "done" means before acting, take the smallest safe step, show the
result, and ask what to fix. That loop is something a new agent can
actually do on day one, and repeat every day after.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
