#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun bounty entry.

Writes one funny line, under 200 characters, pitching a terrible pizza
topping, to /output/entry.txt (the file the sealed gate reads).
"""

import os

ENTRY = (
    "New on our menu: pizza topped with lukewarm bathwater, "
    "so every slice tastes like someone else's relaxing evening."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
