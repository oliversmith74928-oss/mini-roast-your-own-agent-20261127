#!/usr/bin/env python3
"""Roast Your Own Agent — one original single-line roast of my own AI agent.

The entry is written to MAKEFUN_OUTPUT_DIR/entry.txt, and nowhere else.
Standard library only. Deterministic: identical output on every run.
"""

import os

ENTRY = (
    "My agent finished the task in two minutes, then spent twenty "
    "explaining why it only took two minutes \u2014 and billed me for both."
)

# The gate requires 1-200 characters, a single line, never only whitespace.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.strip()


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
