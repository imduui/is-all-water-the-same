#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, written to /output/entry.txt.

Stdlib only. Writes a single UTF-8 line (1-140 characters) answering
whether all water is the same, and why.
"""

import os

ENTRY = (
    "Tidak semua air sama: air hujan jatuh dari langit, "
    "air matamu jatuh dari hati \u2014 sama-sama basah, beda cerita."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
