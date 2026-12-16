"""Snooze excuse entry.

The joke is a tiny act of defiance that immediately collapses:
the narrator claims not to obey bedding, then obeys it anyway.
Keeping the line in first person makes it sound like a real
half-asleep excuse rather than a slogan, and the nine-minute
detail ties it directly to the snooze button.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# One line only, comfortably inside the 120-character gate.
ENTRY = (
    "My pillow whispered, 'Nine more minutes, coward,' and I don't "
    "take orders from bedding—except this once."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Validate the line against the gate, then write it out."""
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-120")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return ENTRY


if __name__ == "__main__":
    write_entry()
