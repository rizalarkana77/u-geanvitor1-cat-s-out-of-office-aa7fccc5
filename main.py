#!/usr/bin/env python3
"""Cat's Out-of-Office — writes one funny feline auto-reply to /output/entry.txt.

Revision: split into small functions and validate the entry (single line,
1-200 characters, clean UTF-8 round-trip) before writing, so a future edit
to LINE can never silently produce an out-of-spec entry.txt.
"""
import os
import sys

LINE = (
    "The servant is on vacation, so I'm management now: all meetings "
    "cancelled, dinner moved up, and your email will be sat on until further notice."
)

MIN_CHARS = 1
MAX_CHARS = 200
PRIMARY_DIR = "/output"
ENTRY_NAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Return `text` unchanged if it meets the spec, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError(f"entry must be str, got {type(text).__name__}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    # UTF-8 round-trip: encoding then decoding must reproduce the text exactly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 encode/decode round-trip")
    return text


def write_entry(text: str, directory: str) -> str:
    """Create `directory` if needed and write `text` as UTF-8; return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def local_fallback_dir() -> str:
    """Directory used when /output is not writable (local test runs)."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    entry = validate_entry(LINE)
    try:
        write_entry(entry, PRIMARY_DIR)
    except OSError:
        # Local fallback when /output is not writable.
        write_entry(entry, local_fallback_dir())
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
