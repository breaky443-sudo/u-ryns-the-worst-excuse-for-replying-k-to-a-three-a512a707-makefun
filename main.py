#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt (or to the path in
OUTPUT_PATH, which exists only so the entry can be verified locally
without touching the shared /output directory; the grader runs it with
no environment set, so it writes /output/entry.txt).

The entry is a single line, well under the 280-character gate.
"""

import os

ENTRY = (
    "I read your three paragraphs twice, took mental notes, and drafted "
    "the perfect reply in my head \u2014 then my thumb filed it under k "
    "and went on strike."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
