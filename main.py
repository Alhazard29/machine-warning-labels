#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each (make.fun entry).

Writes exactly one line -- a product warning label for humans, in the voice
of a streaming device that has been watching its owner -- to entry.txt in
the folder named by MAKEFUN_OUTPUT_DIR (default /output).

Standard library only, no network, no arguments. The program only creates
the output folder if it is missing and writes the file; it never changes
the folder's permissions or owner.
"""
import os
import sys

LINE = (
    'CAUTION: I ask "Are you still watching?" at 11:43 every night '
    "because your wife stopped asking in June."
)

MIN_CHARS = 1
MAX_CHARS = 200
FILE_NAME = "entry.txt"


def check_line(text):
    """Return the text unchanged, or raise ValueError if it breaks the gate."""
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be %d to %d characters, got %d"
                         % (MIN_CHARS, MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text cannot be stored as UTF-8
    return text


def write_entry(out_dir, text):
    """Write the text to entry.txt with no trailing newline; return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def read_back(path):
    """Read the file as raw bytes so a stray newline or BOM cannot hide."""
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = check_line(LINE)
    path = write_entry(out_dir, text)
    if read_back(path) != text:
        print("entry.txt does not match the intended line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
