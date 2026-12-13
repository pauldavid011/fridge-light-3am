"""Entry for Your Fridge Light Saw Everything at 3 A.M.

Writes one fridge-light line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

LINE = (
    "3 a.m.: 'just levelling the crack' in Mum's cheesecake, "
    "a third gone — blame your brother at breakfast; "
    "I lit him levelling the rest at midnight."
)

MAX_CHARS = 160


def check(line):
    """Return True when the line passes the 1-160 character gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    return True


def main():
    if not check(LINE):
        print("entry line fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
