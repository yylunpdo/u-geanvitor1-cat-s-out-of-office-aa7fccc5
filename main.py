#!/usr/bin/env python3
"""Cat's Out-of-Office -- make.fun program/v1 entry.

Writes one short funny line: the out-of-office email auto-reply a
cat sets up while its owner is away on vacation, to
/output/entry.txt. Pure Python standard library; no dependencies,
no network.
"""

import os

ENTRY = (
    "Auto-reply from the cat: my human's on vacation, so I'm in "
    "charge \u2014 meetings cancelled, the dog is fired, and urgent "
    "emails will be answered at 3 a.m. from the top of the fridge."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # The auto-reply must keep its cat logic intact: the vacation,
    # the coup, the fired dog, and the 3 a.m. fridge reply.
    for required in ("Auto-reply from the cat", "vacation", "dog is fired",
                     "3 a.m.", "top of the fridge"):
        if required not in text:
            raise ValueError(f"entry is missing required detail: {required}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
