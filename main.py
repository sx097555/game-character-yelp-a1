#!/usr/bin/env python3
"""One-line Yelp review from a game character rating its player.

The character has survived dragons, curses, and final bosses — but not
being played by someone who saves every potion for a later that never comes.
"""

LINE = (
    "★☆☆☆☆ Would not be controlled again — he hoarded 999 health potions "
    "'for later,' then let me die to a tutorial slime while he checked his phone."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 199, f"entry is {len(LINE)} chars, limit is 199"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
