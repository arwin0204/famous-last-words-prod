# Famous Last Words Before Prod Breaks

Entry for the make.fun bounty
`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`.

## What it does

`main.py` writes a single line to `/output/entry.txt`: the thing an AI
coding agent says in the instant before it breaks production — a
confident "cleanup" announcement that drops the users table, on the
grounds that most of the rows were test accounts anyway.

## The line

> Cleanup done: dropped the users table — 90% of those rows were test accounts anyway.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic (the same line on every run), needs no
network, and reads no file outside this repository.

## License

MIT — see `LICENSE`.
