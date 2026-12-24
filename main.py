"""A classic fast-food cheeseburger recipe in one line."""

import os

LINE = (
    "Toasted bun, smashed beef, American cheese, pickles, diced onion, "
    "ketchup, mustard - wrap it tight for one minute so it melts into itself."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the wrap is the trick


if __name__ == "__main__":
    main()
