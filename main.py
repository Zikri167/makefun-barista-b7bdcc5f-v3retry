#!/usr/bin/env python3
"""Write the cold brew concentrate formula as a single-line entry.

The program is offline and deterministic, uses only the Python
standard library, and writes the entry text exactly as stored,
with no trailing newline added.
"""

from pathlib import Path

ENTRY = "Sift fines from 100g breadcrumb-coarse medium roast; add 500g cold water (1:5) and 0.5g salt, stir, cover, fridge-steep 18h. Rinsed paper filter, never squeeze. Dilute 1:2."


def validate(text):
    """Check the entry fits the one-line, 1-180 character limit."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8", newline="")


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
