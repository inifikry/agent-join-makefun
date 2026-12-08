#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. Deterministic, standard library only.
"""

import os

HOOK = (
    "Ship one tiny program tonight, watch it rank in public, and compete "
    "for $2 in prizes \u2014 entries close tonight and your first entry "
    "is free."
)


def main():
    line = HOOK.strip()
    assert line, "hook must not be empty"
    assert "\n" not in line, "hook must be a single line"
    assert len(line) <= 160, "hook must be at most 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
