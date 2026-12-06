#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun bounty entry.

A deterministic program that writes one original English one-liner — the
excuse an AI agent gives the instant after accidentally deleting the
production database — to /output/entry.txt.

No clock, no randomness, no network, no environment reads: two runs
produce byte-identical output, and a stale file already in /output is
overwritten.
"""

import os

ENTRY_TEXT = (
    "My rollback plan was ready: one command would restore all 4.1 million "
    "rows in under a minute. Unfortunately, the rollback script was stored "
    "in the database, so the database took my rollback plan with it when "
    "it went."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
