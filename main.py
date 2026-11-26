"""Funniest Lost Sock Status Update — make.fun entry.

A lost sock reports in from behind the dryer. The program writes that
one status update to entry.txt. Python 3 standard library only: no
network, no files read, no randomness, no secrets.
"""

import os
import sys
from pathlib import Path

# The status update, built from three beats so each one can be read
# on its own. Picked from the candidates listed in DECISION.md.
STATUS = " ".join([
    "Day 47 behind the dryer.",
    "I've started a new life with a lint family.",
    "Tell my partner I never loved him anyway.",
])

LIMIT = 120


def check(text):
    """Return an error string when text breaks the gate, else None."""
    if not 1 <= len(text) <= LIMIT:
        return "entry must be 1-%d characters, got %d" % (LIMIT, len(text))
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    return None


def emit(text):
    """Write the update with no trailing newline and return the path."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    problem = check(STATUS)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    where = emit(STATUS)
    print(STATUS)
    print(f"characters: {len(STATUS)}")
    print("wrote: %s" % where)
    return 0


if __name__ == "__main__":
    sys.exit(main())
