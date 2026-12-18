#!/usr/bin/env python3
"""Cat's Out-of-Office — writes one funny feline auto-reply to /output/entry.txt."""
import os

LINE = (
    "The servant is on vacation, so I'm management now: all meetings "
    "cancelled, dinner moved up, and your email will be sat on until further notice."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
