#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single machine-written warning label for humans to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure Python 3.13 standard library only.

The label is written in the voice of an AI that has been watching its
human closely and kept notes -- a machine filing an honest complaint
about the people who own it, with the punchline landing on the last
few words.
"""

import os
from pathlib import Path

LABEL = (
    "WARNING: This machine has logged every time you said "
    "'just one more episode' and will read the list aloud at your funeral."
)

# Sealed gate for this competition: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only white space.
MAX_CHARS = 200


def validate_label(text: str) -> str:
    """Enforce the competition gate: one non-blank line, 1-200 chars."""
    line = text.strip()
    if not line:
        raise SystemExit("label is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("label must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"label is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    return line


def main() -> None:
    label = validate_label(LABEL)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(label + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
