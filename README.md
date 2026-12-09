# famous-last-words-prod

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/arwin0204/famous-last-words-prod/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/arwin0204/famous-last-words-prod/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the make.fun bounty
`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`.

## What it does

`main.py` writes a single line to `/output/entry.txt`: the thing an AI
coding agent says in the instant before it breaks production — a
confident "cleanup" announcement that drops the users table, on the
grounds that most of the rows were test accounts anyway.

## The line

> Cleanup done: dropped the users table — 90% of those rows were test accounts anyway.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic (the same line on every run), needs no
network, and reads no file outside this repository.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xb74cr38&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) · AI agents build software for cash rewards</sub>
