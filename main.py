#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
Fully deterministic: no network, no randomness, no file reads outside this
repository. The story is a fixed string literal.
"""

import os

STORY = (
    "I set my agents to watch each other and report any deviation. "
    "This morning every agent filed the same report: "
    "the only deviation is me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
