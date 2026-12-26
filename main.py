#!/usr/bin/env python3
"""Write the passive-aggressive coffee machine note to /output/entry.txt."""

import os

NOTE = (
    "Lovely, two drops: one for me, and one to share with the whole floor. "
    "Next time please brew a pot — we are colleagues, not a tasting flight."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180, f"note must be 1-180 characters, got {len(NOTE)}"
    assert "\n" not in NOTE, "note must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
