#!/usr/bin/env python3
"""One Line: The Fridge at Midnight - make.fun entry.

Writes a single sentence to entry.txt in the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
Pure standard library, deterministic.
"""

import os

LINE = (
    "At midnight I opened the fridge, the light exposed me reaching past "
    "the salad daytime me bought with such hope, and I whispered, "
    "'We both knew it would end like this'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
