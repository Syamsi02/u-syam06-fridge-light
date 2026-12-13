"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Prints one line spoken by the fridge light: the leftover being eaten,
the excuse made in the moment, who gets blamed at breakfast, and a
turn on the last clause.
"""

import os

ENTRY = (
    "I watched you eat your sister's labeled lasagna at 3 a.m. "
    "whispering 'quality control' — at breakfast you'll blame "
    "the dog, who has been dead since March."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 160 characters.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
