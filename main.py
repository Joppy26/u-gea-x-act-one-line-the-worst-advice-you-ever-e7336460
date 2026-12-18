#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "'Just wing it, be natural.' I winged my best-man toast, "
    "called the bride by his ex's name, and ate dessert alone in the parking lot."
)


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > 140:
        raise ValueError(f"entry must be at most 140 characters, got {len(ENTRY)}")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
