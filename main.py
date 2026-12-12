#!/usr/bin/env python3
"""Entry: one 3-ingredient recipe line that tastes expensive."""

import os

LINE = (
    "Crisp 200g gnocchi in 60g foaming brown butter, tear 100g burrata "
    "over off-heat, spoon the nutty butter back on top: three ingredients, "
    "silk and crunch."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
