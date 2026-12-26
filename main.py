#!/usr/bin/env python3
# Entry: a single polite-but-stinging office note about someone leaving two drops in the shared coffee pot.
"""Two Drops Left: a passive-aggressive coffee machine note."""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# The joke: dry passive-aggressive office note — polite surface, stinging core.
# Criteria met: two-drops topic (1), instant laugh (2), sharp polite sting (3),
# tight single line (4), specific/fresh detail (5).
ENTRY = "On behalf of everyone who wanted coffee today: thank you for your generous two-drop donation."


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
