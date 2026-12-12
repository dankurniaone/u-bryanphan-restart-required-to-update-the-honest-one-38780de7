#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Liner (round 3).

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = (
    "Restart required. Your 200-step undo history dies with me. "
    "The paste you regretted at step 3 becomes permanent at 14:05."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line outside the 1-199 char gate"
    assert "\n" not in LINE and "  " not in LINE, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
