#!/usr/bin/env python3
"""Write one short text from an empty coffee mug at 3 PM.

The program stores a single message -- the text an empty mug on a desk
would send its owner at 3 PM -- and writes it, exactly as-is, to
``/output/entry.txt`` (or to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that
environment variable is set, which is handy for local testing).

Standard library only. No network access.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "3 PM. Empty and cold, spoon in me since 9, ring stain dry — and "
    "you're sipping from a bottle like I never held your mornings."
)

MAX_CHARS = 160
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate(text):
    """Raise ValueError unless *text* satisfies every entry rule."""
    if not text:
        raise ValueError("text must not be empty")
    if not text.strip():
        raise ValueError("text must not be only whitespace")
    if text.strip() != text:
        raise ValueError("text must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("text must not contain a newline")
    if "\t" in text:
        raise ValueError("text must not contain a tab")
    if "  " in text:
        raise ValueError("text must not contain a double space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "text is %d characters; the limit is %d" % (len(text), MAX_CHARS)
        )
    # The message must be encodable as UTF-8.
    text.encode("utf-8")


def output_path():
    """Return the path of the entry file for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(directory) / OUTPUT_FILENAME


def write_entry():
    """Validate the text, write it, and verify the round-trip."""
    validate(TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")
    os.chmod(path, 0o644)
    written = path.read_text(encoding="utf-8")
    if written != TEXT:
        raise RuntimeError(
            "round-trip check failed: file contents do not match the text"
        )
    print("Wrote %d characters to %s" % (len(TEXT), path))
    print(TEXT)
    return 0


def check():
    """Validate the text and report it without writing anything."""
    validate(TEXT)
    print("gate ok: %d characters (limit %d)" % (len(TEXT), MAX_CHARS))
    print(TEXT)
    return 0


def main(argv):
    if not argv:
        return write_entry()
    if argv == ["--check"]:
        return check()
    print("usage: python3 main.py [--check]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
