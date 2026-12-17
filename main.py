#!/usr/bin/env python3
"""Funniest Excuse for Being Late to Work - one-line entry for make.fun.

Writes the entry text exactly (one line, no trailing newline) to the
output location provided by the make.fun grader environment.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my alarm and I had a disagreement about what "
    "'snooze' legally means, and it won on a technicality."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_entry(text: str) -> str:
    """Sanity-check the line before writing it out."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must fit the character gate"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main() -> None:
    text = check_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
