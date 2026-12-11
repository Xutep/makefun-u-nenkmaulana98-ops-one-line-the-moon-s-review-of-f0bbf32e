#!/usr/bin/env python3
"""Write one line, the Moon's review of Earth, to /output/entry.txt.

Deterministic and stdlib-only: the line is one fixed string, written exactly
as-is. No randomness, no network, no clock, no input read.

The line (133 characters, under the 140 limit): the Moon counts four
billion years of pulling Earth's tides, notes the lights blinking on, and
ends on the sting -- now Earth stares back through telescopes as if the
Moon started it. Revised in a continuation session to sharpen the ending:
direct address ("you") and a quotable last clause replace the flatter
"a species staring back" of the first draft.
"""

import os

LINE = (
    "I pulled your tides for four billion years and watched your lights "
    "blink on; now you stare back through telescopes like I started it."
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
