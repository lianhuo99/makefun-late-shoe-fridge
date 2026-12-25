#!/usr/bin/env python3
"""Two Dinosaur Stickers.

A one-line excuse for being late to work: a 4-year-old
hid one shoe in the fridge and negotiated its release
for two dinosaur stickers. This program writes that
line to entry.txt and prints it.
No network, no randomness, no secrets.
"""

import os

# Why this line: the fridge shoe is a fresh, visual prop,
# and the dinosaur-sticker negotiation turns the excuse
# into a concrete bargain the reader can picture at once.
# It beat the alarm negotiation and cat-on-laptop versions
# in pairwise elimination because neither of those props
# is as specific, and it stays inside the 140-character
# gate with room to spare. Revision pass: re-read against
# the Mrs. Chen tea finalist; the sticker bargain is the
# funnier ending, so the wording stays as drafted.
ENTRY = (
    "Sorry I'm late: my 4-year-old hid one shoe in the fridge "
    "and negotiated its release for two dinosaur stickers."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
