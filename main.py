#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes a single short excuse line (1-140 chars) to /output/entry.txt.
Pure standard library only.
"""

import os

EXCUSE = "The good news is the migration worked perfectly. The bad news is it worked on prod."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not line or len(line) > 140:
        raise ValueError("excuse must be 1-140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
