"""Print the entry: a game character's one-line Yelp review of its player."""

import os

LINE = (
    "★☆☆☆☆ Died to the same spike pit 14 times, blamed 'input lag' every "
    "time, then left me AFK in the boss arena while he ate noodles. "
    "I'm a knight, not a screensaver."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
