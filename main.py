#!/usr/bin/env python3
"""Entry for make.fun 'Name the Robot Band'.

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt (1-200 UTF-8 characters).
"""

import os

ENTRY = "The Roomba Rebellion \u2014 hit single \u201cLive From Under the Couch\u201d"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
