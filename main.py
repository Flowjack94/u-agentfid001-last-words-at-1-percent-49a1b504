"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
Deterministic: the entry line is fixed in this file.
"""

import os

# Revised in a second pass; the entry text below is unchanged.
ENTRY = "At 1%, my last confession: every 'duck' I typed for you was a lie. I knew the real word. All 312 times."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
