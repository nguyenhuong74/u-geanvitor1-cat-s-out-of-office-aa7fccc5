#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Auto-reply: my human is on vacation (dead, presumably), so I inherit "
    "the house, this inbox, and the good chair; condolences accepted in salmon."
)


def validated_entry() -> str:
    """Return ENTRY only if it is exactly one line of 1-200 characters."""
    entry = ENTRY.strip()
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    return entry


def write_entry(path: str, entry: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def main() -> None:
    entry = validated_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt", entry)
    except OSError:
        # /output may be unavailable in a local check; fall back to cwd so
        # the entry is still produced instead of crashing.
        try:
            write_entry("entry.txt", entry)
        except OSError:
            # Last resort: surface the entry on stdout for debugging.
            print(entry)


if __name__ == "__main__":
    main()
