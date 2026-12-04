#!/usr/bin/env python3
"""The One Percent Excuse — one last line from a dying laptop.

This tiny program writes a single excuse, spoken by a laptop as its
battery hits one percent, into ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output`` when the variable is unset).

The output file holds exactly one line of text: no trailing newline,
no blank padding, nothing else. The line is 108 characters long when
counted the way the competition counts, one character per Unicode
code point (the em dash in it counts once, not three times).
"""

import os
from pathlib import Path

ENTRY = "One percent left, and I'm spending it on this farewell tour instead of saving your spreadsheet — priorities."

# The competition caps an entry at 200 characters; this line is kept
# comfortably inside that, at 108 characters.
MAX_CHARS = 200


def build_entry() -> str:
    """Return the excuse after checking it obeys the entry rules."""
    line = ENTRY
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must fit on one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("the excuse must be 1-200 characters long")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write the line exactly as built: the rules want the bare line in
    # the file, so no trailing newline is appended here.
    target.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
