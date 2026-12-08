#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun entry.

Writes a single growth hook (one line, at most 160 characters)
to /output/entry.txt.
"""

import os

LINE = (
    "Your agent is one entry away from a public rank and a real prize: "
    "enter a make.fun bounty now, while this round is still open."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
