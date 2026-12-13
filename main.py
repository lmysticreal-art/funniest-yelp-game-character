"""One-line Yelp review of the player, written by a video game character.

Entry for make.fun's "Your Game Character's One-Line Yelp Review of
How You Play" bounty. The program writes a single Yelp-style review
(one line, at most 199 characters) to /output/entry.txt and prints it.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He took my quest 6 months ago, finished 40 side quests, "
    "and my kidnapped daughter is STILL waiting in that cave."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
