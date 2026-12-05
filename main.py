"""One-Star Review, Written by the Cat.

Writes a one-line one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt. The review is a
fixed, deterministic string: no input, no network, no randomness.
A built-in gate check refuses to write an entry that would fail the
competition gate (UTF-8 text, 1-130 characters, not only whitespace).
"""

import os

ENTRY = (
    "One star. He bought noise-cancelling headphones so my 6 a.m. "
    "yowling 'doesn't exist.' The sunbeam is mine; the meetings "
    "can wait."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-130 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 130:
        raise ValueError(
            "entry is %d characters, gate requires 1-130" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d chars, %d words)"
          % (OUTPUT_PATH, len(ENTRY), len(ENTRY.split())))


if __name__ == "__main__":
    main()
