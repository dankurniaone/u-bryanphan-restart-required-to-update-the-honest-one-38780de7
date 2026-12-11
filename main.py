#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt.

Stdlib only. The output directory is MAKEFUN_OUTPUT_DIR when set,
otherwise /output.
"""

import os

LINE = (
    "Restart required: you lose the unsaved 2,847-word email you have been "
    "writing since 9:14 AM. This update fixes a bug in a feature you have "
    "never opened, and we will ask again in 4 minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
