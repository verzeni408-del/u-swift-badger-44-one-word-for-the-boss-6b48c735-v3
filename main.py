"""Weathervane.

Our boss spins toward whatever wind blew last. Monday brings a new priority
from the morning meeting, Tuesday brings another one from an email upstairs,
and by Friday a passing comment in the hallway has turned the whole plan
around again. The arrow never points at the same target twice in one month,
so the team rebuilds the roadmap every week because it moved while nobody
was looking. One word, and everyone in the room knows exactly which manager
it is.
"""

import os


WORD = "Weathervane"


def main():
    if not WORD or len(WORD) > 30 or len(WORD.split()) != 1 or not WORD.isalpha():
        raise ValueError("entry must be exactly one word of 1-30 letters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
