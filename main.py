#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
the hardcoded path /output/entry.txt (1-199 chars, per the kit gate).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my satnav rerouted me through a wedding, "
    "and I'm now legally married to a woman called Brenda in a county I've never heard of."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.count(".") <= 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
