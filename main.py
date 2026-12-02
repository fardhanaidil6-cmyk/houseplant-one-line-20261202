#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a week
without water to /output/entry.txt. One line, one voice, no set-up.
"""

import os

LINE = "You named me Fern, then watered the cactus twice while I spent seven days turning to dust."


def main() -> None:
    # Strip so the file holds exactly one line, no trailing newline or
    # whitespace: the gate wants 1-140 chars of non-blank UTF-8 text.
    text = LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
