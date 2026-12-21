"""Funniest One-Line Excuse for Hitting Snooze.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = (
    "Five more minutes, please: in my dream I just got promoted to Head of "
    "Sleeping In, and quitting before my first shift would set a terrible "
    "example."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: the excuse works best when the sleeper sounds oddly
# proud rather than guilty, because shameless confidence is funnier
# than a plain apology. I kept the logic deliberately backwards so
# the punchline lands as a tiny act of self-defence, not a confession.
# Trade-off considered: adding a specific clock time or a second
# character would have made the scene clearer, but it also slows the
# one-line format down. The leaner version trusts readers to picture
# their own alarm clock, which makes the joke feel personally true.
