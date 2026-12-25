#!/usr/bin/env python3
"""Write the cat-on-shoes late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late - my cat is on both shoes like heated seats she "
    "booked, and my 9 a.m. meeting is a hostage negotiation I'm losing "
    "to slower blinks."
)


def entry_text() -> str:
    """Return the single excuse line, checked against the 159-char cap."""
    assert 1 <= len(LINE) <= 159, len(LINE)
    return LINE + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
