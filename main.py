#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one short line a fridge sends its owner."""

import os
import sys

LINE = (
    "u up? you left me ajar 11 minutes, so I'm now "
    "air-conditioning the kitchen, the hallway, and your electric bill."
)
LIMIT = 160


def validate(text):
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1-{LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have stray whitespace")
    if not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("entry must be printable ASCII")
    text.encode("ascii")  # raises UnicodeEncodeError if non-ASCII


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="") as fh:
        fh.write(LINE)
    with open(path, "r", encoding="ascii", newline="") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back mismatch")
    validate(written)
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
