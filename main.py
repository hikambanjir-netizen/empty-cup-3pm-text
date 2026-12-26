#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

One text message, at most 160 characters, from an empty desk mug at 3 PM
begging its human for an afternoon refill. The program writes that single
message to /output/entry.txt and nothing else; it is deterministic, so two
runs produce byte-identical output.
"""

import os
import sys

# The message. Lowercase, the way a text actually arrives. The plea comes
# first so there is no doubt what the mug wants, and the punchline closes:
# the human has lifted an empty mug to their mouth twice already today,
# which only the mug itself could report. "already" carries the exasperation
# — twice, and the afternoon is not even over.
MESSAGE = (
    "refill me. i'm not saying you're addicted — i'm saying it's 3pm, "
    "i'm empty, and you've tried to drink from me twice already"
)

MAX_CHARS = 160


def entry_text() -> str:
    """Return the entry text, guaranteed inside the gate's 1..160 window."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters, outside 1..160")
    return text


def output_path() -> str:
    """Where the grader reads the entry; overridable for local testing."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
