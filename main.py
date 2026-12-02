#!/usr/bin/env python3
"""Name the Final Boss entry.

Writes one original final boss name to /output/entry.txt.
Gate: UTF-8 text, 1-60 characters, name only.
"""

import os

# Final name, revised from the draft "Throne of Teeth": a throne reads as
# a place and leans on familiar fantasy furniture. "Endmother" is one
# invented compound a player can repeat days later. Said aloud it lands
# heavy on the first syllable, and it ties the boss to finality itself
# (the mother of the end) without explaining what she is.
BOSS_NAME = "Endmother"


def main() -> None:
    name = BOSS_NAME.strip()
    words = name.split()
    assert 1 <= len(words) <= 3, "boss name must be 1-3 words"
    assert 1 <= len(name) <= 60, "boss name must be 1-60 characters"

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(name)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(name)

    print(f"Wrote {name!r} ({len(name)} characters) to {out_path}")


if __name__ == "__main__":
    main()
