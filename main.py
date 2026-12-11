#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (156 characters, at most 160) to
/output/entry.txt: exactly three ingredients (Medjool dates, blue
cheese, walnut) plus the one small trick that elevates it (a short
warm bake until the cheese slumps and the dates gloss).
"""

import os

LINE = (
    "Stuff Medjool dates with blue cheese and toasted walnut halves; "
    "warm at 375\u00b0F 5 minutes until cheese slumps and dates gloss "
    "\u2014 sweet, salty, steakhouse-rich."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
