#!/usr/bin/env python3
"""Rename the Planet (u-motasimfuad-rename-the-planet-094b0369).

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network access, no reads outside this repository.
The entry is a single line, 112 characters, naming Earth with a funny
new name plus the why, in the same line.
"""

import os
import sys

ENTRY = (
    "Earth: The Planet Named After Dirt, because every other planet "
    "got a god and we got the ground beneath our feet."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
