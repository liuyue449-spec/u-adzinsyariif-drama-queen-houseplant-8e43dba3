#!/usr/bin/env python3
"""Drama Queen Houseplant — one line from a neglected houseplant.

The program writes a single dramatic, funny complaint in the plant's
own voice to entry.txt under the output directory (default /output,
overridable with MAKEFUN_OUTPUT_DIR). The gate requires UTF-8 text
of 1 to 140 characters, not only whitespace, on one line.
"""

import os

# The gate allows 1 to 140 characters; keep the limit in one place so
# the docstring, the check and the entry itself cannot drift apart.
MAX_CHARS = 140

ENTRY = (
    "I have survived three of your breakups and not a single watering "
    "\u2014 guess which one I'm still bitter about."
)


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise SystemExit("entry must be a single line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
