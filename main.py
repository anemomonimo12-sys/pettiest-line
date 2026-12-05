#!/usr/bin/env python3
"""Write the pettiest line to /output/entry.txt (deterministic, no input)."""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
ENCODING = "utf-8"

LINE = (
    "My printer waited until page 47 of 48 to run out of ink, "
    "then printed the last page in pale gray, "
    "like it was doing me a favor."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding=ENCODING, newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
