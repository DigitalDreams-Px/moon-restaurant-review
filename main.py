#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
author had just eaten there, to /output/entry.txt.

The review must be one sentence of 1 to 240 characters.
"""

import os

REVIEW = (
    "The dining room is a grey dust bowl, the cheese course is "
    "\u2014 technically \u2014 the floor, and the bill \u2014 three days' "
    "travel for a starter that tastes of campfire ash \u2014 is a "
    "bargain for the Earth view and no other diner in 384,400 kilometres."
)
# The single comic turn is the cheese course being the floor itself:
# one fresh idea, carried through the bill and the verdict, rather
# than a pile of space puns. The critic's verdict ("a bargain") lands
# at the end, after the complaint (dust, ash) and the room's one
# redeeming feature (the Earth view, total solitude).


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, f"review is {len(text)} chars, must be 1-240"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
