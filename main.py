#!/usr/bin/env python3
"""Smart fridge group-chat message entry.

The fridge, having witnessed a fourth 2 AM door opening, reports the
timestamps to the family group chat like a witness presenting receipts.
"""

import os

ENTRY = (
    "Receipts: 2:03, 2:09, 2:16, 2:24 \u2014 four visits, zero bites, "
    "one man still negotiating with the leftover lasagna like it owes him money."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
