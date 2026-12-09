#!/usr/bin/env python3
"""Write one funny one-liner about being lazy to /output/entry.txt."""

import os

LINE = (
    # Single line about laziness: the standing desk twist turns
    # a productivity purchase into a confession of doing nothing.
    "I bought a standing desk just to prove I can be lazy vertically too."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
