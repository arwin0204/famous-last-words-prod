#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. Deterministic, self-contained, no network,
no reads of any file outside this repository.
"""

from pathlib import Path

LINE = "Cleanup done: dropped the users table \u2014 90% of those rows were test accounts anyway."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
