#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line (at most 120 characters) to /output/entry.txt: the
funniest excuse a human gives for missing a deadline.
"""

import os

LINE = "Sorry \u2014 my toddler locked me in the bathroom and slid my laptop under the door like a ransom note."


def main() -> None:
    # The gate requires 1–120 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
