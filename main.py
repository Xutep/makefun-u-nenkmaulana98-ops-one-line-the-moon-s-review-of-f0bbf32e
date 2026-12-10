#!/usr/bin/env python3
"""Write one line, the Moon's review of Earth, to /output/entry.txt.

Deterministic and stdlib-only: the line is one fixed string, written exactly
as-is. No randomness, no network, no clock, no input read.

The line (134 characters, under the 140 limit): the Moon notes the tides it
has pulled for four billion years, Earth's lights blinking on, and the one
species that finally started staring back through telescopes -- and the
quiet sting is that all that watching earned it is being watched in return.
"""

import os

LINE = (
    "I pulled your tides for four billion years, watched your lights blink "
    "on, and all I got was a species staring back through telescopes."
)


def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "line must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
