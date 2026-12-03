#!/usr/bin/env python3
"""Entry for make.fun: The One Percent Excuse.

Prints exactly one line — the excuse a laptop gives as it dies
at one percent battery — to /output/entry.txt.
"""

import os

ENTRY = "After 47 unsaved tabs and a 3 a.m. deadline, I stretched my last 1% to watch you panic \u2014 then died mid-sentence, out of spite."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
