#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Deterministic: the same single sentence on every run, 77 characters,
inside the competition's 1-80 character gate.
"""

import os

FORTUNE = "In a world that scrolls past everything, be the page someone folds and keeps."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)

if __name__ == "__main__":
    main()
