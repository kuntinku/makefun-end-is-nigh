#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes a single line to /output/entry.txt: the day the world ends,
with a short funny reason. The day and the reason are one idea: January
1st is renewal day, and the universe's free trial expires at midnight.
"""

import os

ENTRY = (
    "The world ends on January 1, 2030: the universe's free trial "
    "expires at midnight, and nobody saved a payment method."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
