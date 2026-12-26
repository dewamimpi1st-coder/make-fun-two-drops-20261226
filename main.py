#!/usr/bin/env python3
"""Write the passive-aggressive coffee machine note to /output/entry.txt."""

import os
from pathlib import Path

NOTE = (
    "Lovely, two drops: one for me, and one to share with the whole floor. "
    "Next time please brew a pot — we are colleagues, not a tasting flight."
)


def validate_note(note: str) -> None:
    if note != note.strip():
        raise ValueError("note must not have leading or trailing whitespace")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not 1 <= len(note) <= 180:
        raise ValueError(f"note must be 1-180 characters, got {len(note)}")


def main() -> None:
    validate_note(NOTE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE + "\n", encoding="utf-8")
    print(NOTE)


if __name__ == "__main__":
    main()
