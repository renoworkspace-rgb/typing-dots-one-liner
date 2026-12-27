#!/usr/bin/env python3
"""Write the one-line entry for the Typing Dots make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "I watched the typing dots so long I reheated my tea twice; "
    "when they vanished, even my kettle looked embarrassed for me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
