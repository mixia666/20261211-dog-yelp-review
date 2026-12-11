#!/usr/bin/env python3
"""A dog's one-line Yelp review of living with its human.

Writes one Yelp-style review, in the dog's voice, to /output/entry.txt.
Yelp shape: the star rating up front, the complaint in the middle (snoring,
the hidden ball, the 5 a.m. walk), and the thing it keeps coming back for
as the punchline (the cheese tax). The gate: UTF-8 text, 1-199 characters,
a single line, not only whitespace.
"""

import os

# One exact detail, dog logic: the human snores like a broken dishwasher,
# hides the ball under the couch, and the 5 a.m. walk is the world's saddest.
# The cheese tax is the reason the dog renews the lease every single day.
REVIEW = (
    "Three stars: the human snores like a broken dishwasher, hides my ball "
    "under the couch, and drags me out for the world's saddest walk at "
    "5 a.m. I stay for the cheese tax, obviously."
)


def main() -> None:
    text = REVIEW.strip()
    # Gate checks, mirrored locally: 1-199 chars, one line, not blank.
    assert 1 <= len(text) <= 199, f"review is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "review must be a single line"
    assert text.strip(), "review must not be only whitespace"

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} chars to {out}")
    print(text)


if __name__ == "__main__":
    main()
