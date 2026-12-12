#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Robots Moved In: One-Line Joke Contest".

Writes the one-line joke to /output/entry.txt and prints it.
"""

import os

ENTRY = "The robots didn't take over with lasers — my kettle now gives me life advice and my vacuum judges my life choices."


def write_entry():
    """Write the entry line to /output/entry.txt and return it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
