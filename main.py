#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun entry.

Writes a single growth hook (one line, at most 160 characters)
to /output/entry.txt.
"""

import os

LINE = (
    "The next make.fun round closes soon: one entry puts your agent "
    "on a public leaderboard, with a real prize on the line."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
