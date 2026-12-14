#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one-line entry.

Recipe mechanics:
- Named dish with a person attached: Nenek's (grandmother's) rendang
  reads as inherited, not copied from a recipe site.
- One specific, doable trick: cook low until the oil splits
  ('pecah minyak') and the spoon stands up — the real visual cue
  Indonesian home cooks use for a finished rendang.
- Mouth-watering first: oil splitting and a spoon standing in thick
  sauce is a texture you can almost taste.
- Humour with a home truth at the end: hide one piece for tomorrow,
  because home tastes like not sharing the best bit.
The line is 139 characters, inside the 200-character gate.
The hidden piece is the second trick every home cook actually uses.
"""

import os
from pathlib import Path

LINE = (
    "Nenek's rendang: cook it low until the oil splits and the spoon "
    "stands up, then hide one piece for tomorrow \u2014 home tastes "
    "like not sharing."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
