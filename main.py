#!/usr/bin/env python3
"""Write one entry for "Taste of Home: One Line, One Trick" to /output/entry.txt.

The entry is "Crisps Like It Owes You Money": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Dad's midnight fried rice: yesterday's cold rice in a ripping-hot wok, one smashed garlic clove per person, left untouched 90 seconds so the bottom crisps like it owes you money."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
