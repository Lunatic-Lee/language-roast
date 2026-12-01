#!/usr/bin/env python3
"""One-Line Language Roast - make.fun entry.

Writes the one-line roast to /output/entry.txt (UTF-8).

The roast: JavaScript — the only language where [] + [] is '',
[] + {} is '[object Object]', and everyone pretends this is fine.
"""

import sys
from pathlib import Path

ENTRY = (
    "JavaScript: the only language where [] + [] is '', [] + {} is "
    "'[object Object]', and everyone pretends this is fine."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate_entry(text):
    """Competition gate: the entry must be 1-160 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 chars, got %d" % len(text))
    # A language roast quotes the absurd coercion, then the denial.
    if "[] + []" not in text:
        raise ValueError("roast must quote the first coercion")
    if "[object Object]" not in text:
        raise ValueError("roast must quote the second coercion")
    if "pretends this is fine" not in text:
        raise ValueError("roast must end with everyone pretending")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
