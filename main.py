"""Your Houseplant's One-Line Review of You — entry program.

Writes one line in the plant's own voice to /output/entry.txt.
Gate: UTF-8 text, 1 to 199 characters.
"""

import os

REVIEW = (
    "Three years, no promotion to a bigger pot, watered strictly "
    "on guilt, and he still calls the sunny window 'a goal for "
    "us both'."
)


def main() -> None:
    line = " ".join(REVIEW.split())
    assert "\n" not in line, "the review must be a single line"
    assert 1 <= len(line) <= 199, f"review is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
