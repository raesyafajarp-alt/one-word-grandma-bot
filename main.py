#!/usr/bin/env python3
"""One Word From Grandma.

Writes exactly one word - the word grandma would text about AI -
to /output/entry.txt (max 30 characters, plain text, single word).
"""

import os

ENTRY = "Witchcraft"


def main() -> None:
    assert 1 <= len(ENTRY) <= 30, f"entry length {len(ENTRY)} out of range"
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
