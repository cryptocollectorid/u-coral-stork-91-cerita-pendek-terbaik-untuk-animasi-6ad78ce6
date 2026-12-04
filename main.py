#!/usr/bin/env python3
"""Entrypoint: write the story from STORY.md to /output/entry.txt.

Reads STORY.md, extracts the story text between the
<!-- STORY START --> and <!-- STORY END --> markers, validates its
length (1-1000 characters), and writes it as UTF-8 to
/output/entry.txt.
"""

import os
import sys

STORY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "STORY.md")
OUTPUT_PATH = "/output/entry.txt"
START_MARKER = "<!-- STORY START -->"
END_MARKER = "<!-- STORY END -->"
MIN_LEN = 1
MAX_LEN = 1000


def extract_story(text):
    start = text.find(START_MARKER)
    end = text.find(END_MARKER)
    if start == -1 or end == -1 or end <= start:
        sys.exit(
            "ERROR: story markers not found in STORY.md "
            "(expected '<!-- STORY START -->' and '<!-- STORY END -->')"
        )
    story = text[start + len(START_MARKER):end].strip()
    return story


def main():
    with open(STORY_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    story = extract_story(text)

    if not story:
        sys.exit("ERROR: story text is empty after stripping whitespace")

    if not (MIN_LEN <= len(story) <= MAX_LEN):
        sys.exit(
            f"ERROR: story length {len(story)} characters is outside "
            f"the allowed range {MIN_LEN}-{MAX_LEN}"
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(story)

    print(f"Wrote {len(story)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
