#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes the chosen one-liner to the output path (argv[1] if given,
else /output/entry.txt). Pure standard library, deterministic, no
network, no randomness, no clock. The text is one funny sentence
giving an excuse for a game studio that delayed its biggest game
again: the studio's own anti-cheat flagged the whole development
team as cheaters and banned them from their own build.
"""

import os
import sys

ENTRY = (
    "We delayed the game after our anti-cheat flagged the entire "
    "development team as cheaters and banned them from their own build."
)


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
