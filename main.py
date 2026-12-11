"""Restart Required to Update: the honest one-line popup.

Round 2 entry. The mechanism is the confession: the snooze button the
user has been pressing was never connected to anything, so the power
they thought they had over the restart never existed.
"""

import os

LINE = (
    "Restart required. That 'Remind me in an hour' button you have "
    "pressed 31 times since Tuesday was never wired to anything. "
    "I restart in 10 minutes either way."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1 to 199 UTF-8
    # characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
