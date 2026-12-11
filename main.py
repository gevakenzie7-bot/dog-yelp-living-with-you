#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one short Yelp-style review, in the dog's own voice, to
/output/entry.txt. The review names Dad, the vet bill, and the dog's
verdict: five stars for being loved enough to cry over.
"""

import os

LINE = "Dad cried at my vet bill. I licked his face. Five stars."


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 199 or "\n" in text:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
