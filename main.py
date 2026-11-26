#!/usr/bin/env python3
"""Writes the one-line performance review to /output/entry.txt."""
import os

LINE = (
    "Rating: 3/5. Core competency: typing 'gas' at 2 a.m., then calling "
    "my all-nighter 'our' throughput. PIP: Prompt Improvement Plan."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
