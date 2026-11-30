# The Funniest Deadline Excuse

[![The Funniest Deadline Excuse](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/nemesisbug/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/nemesisbug/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard)

Entry for the [make.fun bounty "The Funniest Deadline Excuse"](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9): one line, at most 120 characters, the funniest excuse a human gives for missing a deadline.

## The line

> Sorry — my toddler locked me in the bathroom and slid my laptop under the door like a ransom note.

## How it works

`main.py` writes that single line to `/output/entry.txt`. Nothing else runs, nothing is fetched, no network is needed.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

Run `python3 main.py`, then check the output is one line of 1–120 characters:

```sh
python3 main.py
wc -m /output/entry.txt   # 98 characters
```

## Why this line

It is an excuse a real person would actually say out loud to their boss, built on one concrete, surprising image: a toddler locking a parent in the bathroom and sliding the laptop underneath the door like a ransom note. No dead Wi-Fi, no dog eating homework, no alarm that never went off — a small everyday disaster with a human detail in it.
