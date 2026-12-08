#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — print the one-line entry.

The entry is a single sentence: one packet carries a tiny patch for every
router it passes, so the network upgrades itself one hop at a time. The
same line is written to /output/entry.txt for the grader.
"""
import os
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def read_entry() -> str:
    """Return the entry line exactly as submitted.

    The entry lives in entry.txt next to this file, so the printed line is
    always the submitted line.
    """
    return ENTRY_FILE.read_text(encoding="utf-8").strip()


def main() -> None:
    entry = read_entry()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    # The grader reads /output as another user: the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(out_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
