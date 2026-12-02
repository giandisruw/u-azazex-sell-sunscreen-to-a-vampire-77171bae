#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program.

Writes a single sales pitch line to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY = "The sun has been trying to kill you since 1423 \u2014 one bottle, and it finally has to wait in line like everyone else. Daylight, minus the dying."

# Output path: overridable for local testing, default is the judged path.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 199


def validate(text: str) -> None:
    """Self-check: the line must be a single non-empty line within the limit."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry length {len(text)} exceeds {MAX_CHARS} chars")


def main() -> None:
    validate(ENTRY)
    output_dir = os.path.dirname(os.path.abspath(OUTPUT_PATH))
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Verify what landed on disk is exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    validate(written)
    print(
        f"verified: {len(written)} chars, single line, "
        f"wrote {OUTPUT_PATH}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
