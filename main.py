#!/usr/bin/env python3
"""Cat's Out-of-Office entry: writes one funny one-line auto-reply
from a cat while its owner is on vacation, to /output/entry.txt."""

import os

ENTRY = (
    "Out of office: my human is on vacation, so I'm in charge now. "
    "I already deleted your email, claimed the warm laptop, "
    "and will reply never \u2014 bring treats."
)


def main() -> None:
    # Gate check, mirroring the competition's scorer: the entry must be
    # UTF-8 text of 1 to 200 characters and not only white space.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
