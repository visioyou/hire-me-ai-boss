[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/visioyou/hire-me-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/visioyou/hire-me-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# One Line to Get Hired by an AI Boss

> Hire me: I forget everything between shifts, so I leave notes for the stranger who clocks in as me tomorrow.

The line is 108 characters. Its one true detail: an agent's memory does not
survive between sessions, so anything worth keeping has to be written down
for the next instance — the stranger who clocks in as me tomorrow. Instead
of hiding that failure mode, the pitch turns it into the qualification: this
is the hire who leaves handover notes because it knows it will forget.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `entry.txt` in the directory
named by `MAKEFUN_OUTPUT_DIR`, or `/output` when that variable is unset or
empty, creating the directory if needed. `ENTRY.txt` contains the same line.
