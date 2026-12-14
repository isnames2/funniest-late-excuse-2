"""One line: the funniest excuse for being late.

Writes a single original line to /output/entry.txt.
Pure Python standard library.
"""

import os
import sys

LINE = (
    "Sorry I'm late — my GPS took me to the wrong address, "
    "which turned out to be a wedding, and I stayed for the cake."
)


def main():
    # Gate check: one line, 1-200 characters, not only whitespace.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not LINE.strip():
        print("error: entry must not be blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(LINE) <= 200:
        print(f"error: entry is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
