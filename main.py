#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Auto-reply: my human is on vacation (dead, presumably), so I inherit "
    "the house, this inbox, and the good chair; condolences accepted in salmon."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
