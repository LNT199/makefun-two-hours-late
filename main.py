#!/usr/bin/env python3
"""Write the entry text to the make.fun output location."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm two hours late. Woke at 11 to Mrs. Chen watering my plants: "
    "she'd heard six alarms, assumed I'd died, already texted you."
)


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path("/output/entry.txt")
    if raw.endswith(".txt"):
        return Path(raw)
    return Path(raw) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
