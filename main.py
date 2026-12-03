#!/usr/bin/env python3
"""Name the Final Boss: write one original final boss name to entry.txt."""

import os
from pathlib import Path

ENTRY = "Malghorath the Unmade"
assert 1 <= len(ENTRY) <= 60 and len(ENTRY.split()) <= 3, "entry must fit the gate: 1-60 chars, 1-3 words"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (Path(__file__).resolve().parent / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
