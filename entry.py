import os

TEXT = (
    "Whisk one egg with a teaspoon of white miso and a splash of milk, "
    "soft-scramble low and slow into glossy ribbons, pile on buttered "
    "toast with chili crisp and sesame."
)


def main():
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
