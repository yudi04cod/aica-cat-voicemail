#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.

The line is fixed and deterministic: the same text is written on every run,
so the two grading runs produce byte-identical output. Python standard
library only; no network, no randomness, no environment secrets.
"""

import os
import sys

# The greeting. A cat named Miso, mid-crime: knocking the caller's glass
# off the table. It reads as a voicemail (address, reason unavailable,
# "leave a message"), the joke is specific to cats, and the punch lands
# at the end, spoken aloud in a few seconds.
GREETING = (
    "You've reached Miso. I'm knocking your glass off the table. "
    "Leave a message after the crash, if I feel like it."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-120 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("greeting must not be empty or only whitespace")
    # Round-trip through UTF-8 so any non-encodable character fails loudly.
    text.encode("utf-8").decode("utf-8")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("greeting must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"greeting is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("greeting must be a single line")


def main() -> int:
    validate(GREETING)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(GREETING)
    print(f"Wrote {len(GREETING)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
