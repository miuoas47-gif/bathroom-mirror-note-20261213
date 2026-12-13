#!/usr/bin/env python3
"""Writes one bathroom-mirror note to entry.txt in the output directory."""

import os

NOTE = (
    "Morning, love — the last slice of cake is hidden behind the kale, "
    "where no one will ever look. All yours. xx"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
