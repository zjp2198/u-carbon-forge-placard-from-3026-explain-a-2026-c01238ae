#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card — a single sentence — to /output/entry.txt.
"""

ENTRY = (
    "Smoke detector, 2026: a ceiling disc that slept for years and woke only "
    "at 3 in the morning to chirp for a new battery, a sound every household "
    "recognised and no household could locate."
)

# The gate requires 1-280 characters of UTF-8 text; refuse to write an
# entry that would fail it rather than emit a broken placard.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
