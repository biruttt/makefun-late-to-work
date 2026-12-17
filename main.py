#!/usr/bin/env python3
"""One-line excuse entry: writes the joke text to the output file."""

import os

# The entry text: a single line, kept exactly as written here.
ENTRY = (
    "Sorry I'm late \u2014 my alarm and I had a disagreement about "
    "what 'snooze' legally means, and it won on a technicality."
)


def output_path():
    """Resolve where the entry file should go."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def check_entry(text):
    """Sanity-check the line before writing it out."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must fit the 140 character gate"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main():
    text = check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
