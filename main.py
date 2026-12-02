#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program.

Writes a single sales pitch line to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = "The sun has been trying to kill you since 1423 \u2014 one bottle, and it finally has to wait in line like everyone else. Daylight, minus the dying."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Verify what landed on disk is exactly the entry, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert written.count("\n") == 0, "entry must be a single line"


if __name__ == "__main__":
    main()
