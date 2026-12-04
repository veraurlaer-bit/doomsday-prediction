#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single doomsday prediction line to /output/entry.txt.
The line names a date (February 2, 2032, Groundhog Day) and gives
a short funny reason tied to that date.
"""

import os

LINE = (
    "February 2, 2032 \u2014 the world ends on Groundhog Day, "
    "and the groundhog sees its shadow, "
    "so we get six more weeks of apocalypse."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
