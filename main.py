#!/usr/bin/env python3
"""One Line, One Laugh - u-deysumbrella-one-line-one-laugh-e0cdcda9.

Writes a single funny line (1-140 chars) to /output/entry.txt.
Deterministic: no randomness, no time, no I/O beyond the fixed line.
"""

import os
import sys

LINE = "My shadow quit yesterday \u2014 tired of following someone with no direction, it left me for a taller man with better lighting."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
