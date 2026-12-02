#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.
The name is a single line of plain text, no trailing newline, so the
file holds exactly the boss name and nothing else.
"""

import os

BOSS_NAME = "The Last Syllable"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
