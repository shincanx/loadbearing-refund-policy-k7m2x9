#!/usr/bin/env python3
"""Load-Bearing Excuse entry: writes the one-line excuse to entry.txt."""

import os

TEXT = (
    "I taught the parser to ignore one malformed line; it was every "
    "refund, so that ignore is now our refund policy — delete it and "
    "we refund the company."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
