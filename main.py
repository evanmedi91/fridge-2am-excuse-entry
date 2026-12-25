# SPDX-License-Identifier: MIT
"""Kept Them Cold — the fridge's 2 AM excuse, in exactly fourteen words."""

import os
from pathlib import Path

EXCUSE = "I only keep snacks cold; midnight openings are your hunger, not my fault, honestly."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
