#!/usr/bin/env python3
"""Release Notes From Real Life — entry program.

Writes one brutally honest changelog line to /output/entry.txt.
Python 3, standard library only, deterministic, no network access.
"""

import os

ENTRY = "Fixed: fridge light inspected at 11:47 p.m. for the 214th time. No new food found. Closed as works-as-intended."

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the file on disk is exactly the entry: one line, 1-160 chars.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"
    assert "\n" not in written and 1 <= len(written) <= 160


if __name__ == "__main__":
    main()
