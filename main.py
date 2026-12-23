#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Router Blinked Twice and Demanded Snacks"
ENTRY = "Hostage. Router blinked twice and demanded snacks."


def main() -> None:
    # One word, then a note of at most eight words / 100 chars; total <= 180.
    word, _, note = ENTRY.partition(". ")
    assert word and " " not in word, "first part must be one word"
    assert 1 <= len(note.split()) <= 8, "note must be 1-8 words"
    assert len(note) <= 100, "note too long"
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 chars"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)


if __name__ == "__main__":
    main()
