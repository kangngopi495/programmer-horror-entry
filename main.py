"""One Sentence of Programmer Horror.

Writes one single-sentence horror story for software engineers to
/output/entry.txt. The dread comes from the work itself: a failing test
that suddenly passes at 3 a.m., a deploy shipped on that green run, and
then git blame showing the fix was committed yesterday -- by the narrator,
from a laptop sold last year.
"""

import os

ENTRY = "At 3 a.m. the failing test finally passed, so I deployed, then git blame showed the fix was committed yesterday, by me, from a laptop I sold last year."


def main():
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("written entry does not match the entry sentence")


if __name__ == "__main__":
    main()
