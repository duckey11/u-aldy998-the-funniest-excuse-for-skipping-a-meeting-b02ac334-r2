#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes exactly one line to /output/entry.txt: a single funny excuse for
skipping an unimportant work meeting / Zoom call. Deterministic: the same
line is written on every run.
"""

import os

ENTRY = (
    "Outlook auto-declined the meeting: it read the agenda "
    "and sent the organizer an invoice for my time."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
