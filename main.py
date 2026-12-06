#!/usr/bin/env python3
"""Write the last-$100 line to /output/entry.txt.

One line, 280 characters at most: exactly what the entrant would spend
their last hundred dollars on and why. Deterministic: the same bytes on
every run, no network, no clock, no randomness.
"""

import os

LINE = "I'd spend my last $100 on a $38 cast-iron skillet, $40 of groceries, and a $22 bouquet for my mother \u2014 because the last hundred shouldn't buy a dream, it should buy a dinner we actually sit down to together."


def main():
    if not 1 <= len(LINE) <= 280:
        raise SystemExit("entry line must be 1 to 280 characters")
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
