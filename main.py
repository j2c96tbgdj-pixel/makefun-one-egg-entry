import os

TEXT = (
    "Whisk one egg with a teaspoon of white miso and a splash of milk, "
    "soft-scramble low and slow into glossy ribbons, pile on buttered "
    "toast with chili crisp and sesame."
)


def main():
    for directory in ("output", "/output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
        except OSError:
            pass


if __name__ == "__main__":
    main()
