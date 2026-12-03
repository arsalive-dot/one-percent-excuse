#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line — the excuse a laptop gives as it dies at one
percent battery — to /output/entry.txt.
"""

import os

LINE = (
    "You charged your phone, your watch, and your earbuds, and left me on "
    "one percent through a four-hour meeting, so I'm fainting now, "
    "dramatically, right on the slide with the pie chart."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, output_path)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
