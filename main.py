#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — make.fun entry.

Writes a single emoji for the dream vacation to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-8 characters, not whitespace-only.
"""
import os
import sys

EMOJI = "\U0001f30c"  # milky way


def main() -> int:
    if "\n" in EMOJI or "\r" in EMOJI:
        print("entry must be a single emoji on one line", file=sys.stderr)
        return 1
    text = EMOJI.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 8:
        print(f"entry is {len(text)} characters, over the 8 limit", file=sys.stderr)
        return 1
    if len(text) != 1:
        print("entry must be exactly one emoji", file=sys.stderr)
        return 1
    import unicodedata

    if unicodedata.category(text) not in ("So", "Sk"):
        print("entry must be a single emoji symbol", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
