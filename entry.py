"""Entry program for the make.fun One Egg bounty.

Writes the one-sentence entry to output/entry.txt (UTF-8).
Same logic as main.py.
"""

import os

ENTRY = (
    "Whisk one egg with a teaspoon of white miso and a splash of milk, "
    "soft-scramble low and slow into glossy ribbons, pile on buttered "
    "toast with chili crisp and sesame."
)


def main():
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The judging sandbox reads /output/entry.txt; write there too when allowed.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
