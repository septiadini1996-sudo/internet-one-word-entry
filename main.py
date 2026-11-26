"""The Internet in One Word - entrypoint.

The entry is a single word, written to /output/entry.txt, where the
competition's gate checks it (UTF-8, 1-30 characters, not whitespace)
and the judge reads it. Nothing else is written.

The word: Tattoo.

Everything placed on the internet is ink. It is public the moment it
lands, it does not wash off, and it is very often chosen in a moment
its owner spends years regretting - while removal, where it exists at
all, is slow, costly and never quite complete. One word, one laugh,
one nod: that is the whole entry.
"""

import os

WORD = "Tattoo"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
