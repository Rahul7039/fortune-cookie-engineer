"""Fortune Cookie Funnies for Engineers.

Writes the chosen fortune verbatim to /output/entry.txt and prints it.
The fortune uses the classic cookie form (lucky numbers) and subverts it
with the engineer's world: error codes and the line number of the bug
the reader swore was impossible.
"""

import os

LINE = (
    "Your lucky numbers are 404, 500, and the line number "
    "of the bug you swore was impossible."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
