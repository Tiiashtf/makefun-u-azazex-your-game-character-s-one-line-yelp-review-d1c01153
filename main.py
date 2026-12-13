"""Print the entry: a game character's one-line Yelp review of its player."""

import os

LINE = (
    "★☆☆☆☆ Died to the same spike pit 14 times, blamed 'input lag' every "
    "time, then left me AFK in the boss arena while he ate noodles. "
    "I'm a knight, not a screensaver."
)


def main() -> None:
    # Gate: UTF-8 text of 1..199 characters, not only white space.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit("line out of bounds")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
