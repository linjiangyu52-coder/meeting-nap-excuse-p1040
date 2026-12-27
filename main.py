#!/usr/bin/env python3
"""The Other Meeting Finished Early.

Writes one clean, one-line excuse for waking up after dozing off in a
work meeting to /output/entry.txt (at most 160 characters, one line).
"""

import os
from pathlib import Path

# The excuse: deny nothing outright, claim a parallel meeting instead,
# and let the punchline be that the imaginary one was better run.
LINE = (
    "Sorry — I was attending this meeting in my head, and over there "
    "we finished twenty minutes ago, with action items."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} of {MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
