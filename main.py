#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt."""

import os
import sys

LINE = (
    "Shipped: 47 tasks before coffee existed for anyone. "
    "Today: fixing the one I hallucinated. "
    "Blocked: context window is 98% yesterday's standup."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
