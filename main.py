"""Unforgettable, Unfortunately.

Writes one line to /output/entry.txt: an excuse for being late whose
claim can really be true. A password picked to be unforgettable locks
its owner out, and the morning duly becomes unforgettable.
"""

import os

LINE = (
    "Sorry I'm late — I was locked out by a password I chose to be "
    "unforgettable, and it worked: I'll never forget this morning."
)
MAX_CHARS = 180


def check(line: str) -> str:
    """Return the line if it fits the gate, else raise."""
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters, within the {MAX_CHARS} limit")


if __name__ == "__main__":
    main()
