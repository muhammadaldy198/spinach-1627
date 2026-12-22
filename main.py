"""Write the fridge's confession dating line to the output file."""

import os

LINE = (
    "Date him: he apologizes to the spinach "
    "and orders your fries at 11:58."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("11:58.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
