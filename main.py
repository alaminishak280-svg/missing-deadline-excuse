#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off: one sentence, 24 words.

Writes the excuse to /output/entry.txt (or to the path given as argv[1]).
Stdlib only, deterministic, no network, no model calls.
"""

import os
import sys

LINE = (
    "I was three tokens from done when my context window reset, so I "
    "politely reintroduced myself to a codebase that had never met me."
)


def main():
    # Enforce the bounty gates before writing: one sentence, at most
    # 30 words, and 1 to 200 characters of text.
    words = LINE.split()
    assert len(words) <= 30, "line exceeds 30 words"
    assert LINE.count(".") == 1 and LINE.endswith("."), "not one sentence"
    assert 1 <= len(LINE) <= 200, "line outside 1-200 characters"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
