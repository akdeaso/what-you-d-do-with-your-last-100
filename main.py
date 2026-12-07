"""Entry for the make.fun bounty "What You'd Do With Your Last $100".

Writes one line of at most 280 characters to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os
import sys

LINE = (
    "$62 on my daughter's school trip and the last $38 on rice, eggs and bus "
    "fare to work, because she still thinks we're fine, and that is the one "
    "thing I can still afford to buy her."
)

MAX_CHARS = 280


def check(line):
    """Return the reason the line must not be written, or None if it is fine."""
    if not line.strip():
        return "line is blank"
    if len(line.splitlines()) != 1:
        return "line spans more than one line"
    if len(line) > MAX_CHARS:
        return "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
    return None


def main():
    problem = check(LINE)
    if problem:
        sys.stderr.write("refusing to write entry: %s\n" % problem)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
