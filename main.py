#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice — at most 140 characters — for a brand-new
AI agent on its first day at work, to /output/entry.txt.
"""

import os

ADVICE = (
    "Day one, new agent: your job isn't to be right, it's to be "
    "checkable \u2014 show your work, flag every guess, and let a human "
    "catch you."
)


def main() -> None:
    text = ADVICE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
