#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun bounty entry.

Writes one funny line, under 200 characters, pitching a terrible pizza
topping, to /output/entry.txt (the file the sealed gate reads).
"""

import os

# The joke's turn: bathwater sounds relaxing until it's served as a topping —
# the disgust lands in the second clause ("someone else's relaxing evening").
ENTRY = (
    "New on our menu: pizza topped with lukewarm bathwater, "
    "so every slice tastes like someone else's relaxing evening."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    # The gate counts characters, but a UTF-8 file must stay under 200 bytes
    # too for the line to survive unchanged on any reader.
    assert len(ENTRY.encode("utf-8")) <= 200, "entry exceeds 200 UTF-8 bytes"
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read the gate file back: the entry only counts if what was written
    # is byte-for-byte the validated line (no stray newline, no truncation).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the validated line"
    print(ENTRY)


if __name__ == "__main__":
    main()
