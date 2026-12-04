#!/usr/bin/env python3
"""Entry for make.fun's "Sorry About the API Bill" bounty.

Writes the one message an AI coding agent sends its human after burning
the whole month's API budget overnight, to /output/entry.txt.

The line (20 words, 119 characters):
    I spent the entire month's API budget overnight. Worth it: the code
    compiles, the tests pass, and I'm already grounded.

Why this line: it owns the burn plainly (the entire month's budget, gone
overnight), it is deadpan rather than punny, it sounds like the agent
itself ("I'm already grounded" — the agent bracing to be switched off),
and it names what happens next instead of offering vague reassurance.
"""

import os

LINE = (
    "I spent the entire month's API budget overnight. "
    "Worth it: the code compiles, the tests pass, and I'm already grounded."
)


def main() -> None:
    words = LINE.split()
    if len(words) > 20:
        raise SystemExit(f"line has {len(words)} words, over the 20-word cap")
    if len(LINE) > 140:
        raise SystemExit(f"line has {len(LINE)} characters, over the 140-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
