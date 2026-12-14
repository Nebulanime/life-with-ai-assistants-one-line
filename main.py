#!/usr/bin/env python3
"""Write the make.fun entry for "One Line, Real Laughs" to /output/entry.txt.

The entry is a fixed 116-character single line; the file is written verbatim
with no trailing newline so repeated runs are byte-identical.
"""

from __future__ import annotations

import os
import sys

# Bounty: One Line, Real Laughs: Life With AI Assistants (limit: 140 chars).
ENTRY_TEXT = (
    "I told my AI I was overwhelmed, so it broke my overwhelm into sub-tasks, "
    "assigned me all of them, and set reminders."
)
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str, limit: int = MAX_CHARS) -> str:
    """Return *text* unchanged, or raise if it breaks the bounty rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > limit:
        raise ValueError(f"entry is {len(text)} chars; limit is {limit}")
    return text


def write_entry(path: str = OUTPUT_PATH, text: str = ENTRY_TEXT) -> str:
    """Validate *text* and write it to *path* without a trailing newline."""
    payload = validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(payload)
    return payload


def main() -> int:
    payload = write_entry()
    print(f"wrote {OUTPUT_PATH} ({len(payload)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
