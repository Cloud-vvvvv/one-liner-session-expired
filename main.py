#!/usr/bin/env python3
"""Entry for the make.fun one-liner bounty 'Your Session Has Expired'.

Writes the one-line rewrite of the session-expired notice to /output/entry.txt.
The line must be exactly 134 characters, with no trailing newline.
"""

import os

LINE = "Your session has expired. You were logged in for 3 hours and it remembers none of it - please log in again so it can forget you twice."


def main() -> None:
    # The gate counts every character, so write the line exactly as-is:
    # no trailing newline, no extra whitespace.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
