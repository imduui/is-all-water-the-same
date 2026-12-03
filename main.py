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
    # Gate: the entry must be exactly one non-blank line of 1-140 chars.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    ENTRY.encode("utf-8")  # raises if the line is not valid UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
