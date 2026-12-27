#!/usr/bin/env python3
"""One-line excuse in a coffee machine's voice (max 160 chars).

Candidates drafted in-session:
A. CHOSEN: "Sorry - at 6:58 I found Friday's grounds still in me, held a
   tiny funeral, and now I'm brewing through grief one drip at a time."
   Specific time, a fresh funeral-for-grounds image, grief/drip twist.
B. "I'm not slow; I'm negotiating with 212-degree water that also
   hates Mondays and refuses to hurry for anyone before 9."
   Rejected: negotiation gag is familiar, ending is flat.
C. "Please blame my weekend: the toaster taught me to pop up
   dramatically, so now every cup needs an entrance."
   Rejected: cute, but the machine's own slowness is barely explained.
"""

import os
import sys

LINE = (
    "Sorry \u2014 at 6:58 I found Friday's grounds still in me, held a "
    "tiny funeral, and now I'm brewing through grief one drip at a time."
)
MAX_CHARS = 160


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1..160 characters")
    if line.strip() != line:
        raise ValueError("entry must not have surrounding whitespace")
    return line


def write_entry(line):
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
