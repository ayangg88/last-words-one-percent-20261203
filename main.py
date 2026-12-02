#!/usr/bin/env python3
"""Write the phone battery's last words to the make.fun entry path."""

import os

LINE = "I'm at 1%. You unplugged me at 3% because you needed to charge your vape."


def validate_entry():
    """Validate that LINE is a non-empty, single-line UTF-8 entry of 1–200 characters."""
    if not isinstance(LINE, str):
        raise ValueError("LINE must be a string")
    if not 1 <= len(LINE) <= 200:
        raise ValueError("LINE must be 1–200 characters")
    if not LINE.strip():
        raise ValueError("LINE must not be whitespace-only")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    LINE.encode("utf-8")


def main():
    validate_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as entry_file:
        entry_file.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
