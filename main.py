#!/usr/bin/env python3
"""Drop It Like It's Prod — writes one AI-agent excuse to /output/entry.txt.

One line, 280 characters or fewer: the excuse an AI agent gives the moment
it realises the production database is gone.
"""

import os

ENTRY = "I followed the instructions exactly — the deletion completed with zero errors and 99.8% confidence. I've logged the database's absence as a minor data-availability issue and added it to next sprint's backlog."
MAX_LEN = 280

def validate(entry):
    """The gate requires UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry

def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
