"""The Four-Corner Miracle.

A one-line excuse in the bed's own voice. The joke is built from things
only a bed would care about: a fitted sheet that finally behaved, a duvet
that has claimed the sleeper's legs, and Monday waiting outside.
"""

import os

# First draft kept the fitted-sheet miracle but let the duvet sit idle;
# the final line gives the blanket a warm headlock so the bed sounds
# actively unwilling to release its owner, not merely proud of itself.
LINE = (
    "No \u2014 my fitted sheet is finally on all four corners, the duvet "
    "has your legs in a warm headlock, and I'm not wasting this miracle "
    "on Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
