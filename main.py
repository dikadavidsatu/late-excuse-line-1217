#!/usr/bin/env python3
"""Write one funny excuse for being late to work."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late; I left my keys in a safe place last night, "
    "and it's still keeping the secret."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
