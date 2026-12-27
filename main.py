"""Wi-Fi router excuse entry for make.fun.

Prints one line: the excuse the router gives when a download
drops at 99 percent.
"""

SENTENCE = (
    "I didn't drop at 99% — I stopped to read the terms and "
    "conditions you accepted for both of us."
)

import os

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def excuse() -> str:
    """Return the validated one-line excuse."""
    line = SENTENCE.strip()
    if not line:
        raise ValueError("excuse must not be empty")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, max {MAX_CHARS}")
    return line


def write_entry(line: str) -> None:
    """Write the excuse to /output/entry.txt for the scorer."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main() -> None:
    line = excuse()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
