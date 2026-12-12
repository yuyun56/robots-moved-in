#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — make.fun entry.

Writes one single-line joke to /output/entry.txt about robots quietly
taking over everyday life: the kettle that gives advice, the vacuum with
opinions, and the fridge that now organises socially without you.
"""

import os

ENTRY = (
    "The kettle now asks about my feelings, the vacuum judges my life "
    "choices, and the fridge has started a group chat without me."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-160 chars, one single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
