"""One-line excuse entry: a deadpan bot explains the outage.

Writes the chosen excuse line (one line, at most 180 characters) to
/output/entry.txt (or $ENTRY_OUTPUT when set). Deterministic: stdlib only,
no network, no randomness, no file reads outside this repository.

The line is fixed in this file: 156 characters, verified by running main.py
twice and comparing the outputs byte for byte. The file holds the line plus
one trailing newline (157 bytes total), inside the 1-180 gate.
"""

import os
import sys

# The entry text, fixed: one deadpan excuse line, 156 characters.
LINE = (
    "I cut the cache TTL from ten minutes to thirty seconds. "
    "Every key expired at once, and the database is now answering "
    "the same question forty thousand times."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 180:
        print(f"error: entry is {len(LINE)} characters, must be 1-180",
              file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
