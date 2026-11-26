"""Fortune Cookie Funnies for Engineers.

Writes the chosen fortune verbatim to /output/entry.txt and prints it.
The fortune uses the classic cookie form (lucky numbers) and subverts it
with the engineer's world: error codes and the line number of the bug
the reader swore was impossible.
"""

import os

# Competition limit: a fortune cookie message must fit on one line.
MAX_LINE_LENGTH = 120


LINE = (
    "Your lucky numbers are 404, 500, and the line number "
    "of the bug you swore was impossible."
)


def validate_line(line: str) -> None:
    """Check the fortune fits the competition's one-line, 120-char rule."""
    if "\n" in line or "\r" in line:
        raise SystemExit("Fortune must be a single line (no newline characters).")
    if len(line) > MAX_LINE_LENGTH:
        raise SystemExit(
            f"Fortune is {len(line)} characters, over the "
            f"{MAX_LINE_LENGTH}-character limit."
        )


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
