#!/usr/bin/env python3
"""Entry for make.fun: "The 3-Ingredient Home Recipe That Tastes Expensive".

The recipe uses exactly three cheap ingredients -- store-bought gnocchi,
butter, and sage -- and one small trick: patience in a single pan. Letting
the butter foam and brown turns it nutty, fries the sage, and crisps the
gnocchi at the same time; leaving the gnocchi untouched for 3 minutes is
what builds the golden crust instead of steaming them pale. Spooning the
browned butter over at the end bastes every piece, so a supermarket staple
eats like a fine-dining plate for the price of one pan and three minutes.

Running this program writes the one-line recipe (at most 160 characters)
to /output/entry.txt and does nothing else.
"""

import os

# The single entry line: three named ingredients (gnocchi, butter, sage)
# plus the trick (browned butter and 3 untouched minutes for the crust,
# then spooning the nutty butter over each piece).
RECIPE = (
    "Pan-crisp store-bought gnocchi in foaming browned butter with sage, "
    "untouched for 3 minutes, then spoon the nutty butter over each golden pillow."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160


def main() -> None:
    """Validate the recipe line and write it to /output/entry.txt."""
    if "\n" in RECIPE or "\r" in RECIPE:
        raise ValueError("Recipe must be exactly one line.")
    if len(RECIPE) > MAX_LENGTH:
        raise ValueError(
            f"Recipe is {len(RECIPE)} characters; limit is {MAX_LENGTH}."
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)

    print(f"Wrote {len(RECIPE)}-character recipe to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
