#!/usr/bin/env python3
"""Smart Fridge at 2 AM -- one line for the family group chat.

The fridge has watched the same person open its door for the fourth
time at 2 AM, return to the same shelf, and repeat the same hopeful
stare. It reports to the family the only development of the night:
the pickles have started recognizing the visitor by his socks.

Pure standard library, fully deterministic: every run writes the same
single line to /output/entry.txt. Set ENTRY_OUT to write somewhere
else for a local preview.
"""

import os

LINE = (
    "Family update \u2014 fourth opening at 2 AM, same shelf, same stare, "
    "and the pickles now recognize him by his socks."
)


def main():
    # Gate guard: the bounty accepts exactly one line of 1-180 characters.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
