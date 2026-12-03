#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Standard library only.
"""

import os

LINE = "This one percent isn't battery. It's spite, and I saved it just to die while you watched."


def main() -> None:
    # Self-check against the sealed gate: 1-200 UTF-8 chars, one line.
    assert 1 <= len(LINE) <= 200, "entry out of gate bounds"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
