#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. The line is 118 characters, inside the 1-140 limit.
"""

import os

ENTRY = (
    "Sorry, I can't make the meeting. My laptop only charges if I hold "
    "the cable at a 40-degree angle, and my arm gave out."
)


def main() -> None:
    # The gate requires 1 to 140 characters; fail loudly instead of
    # writing an invalid entry.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
