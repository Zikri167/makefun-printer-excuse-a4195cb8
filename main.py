#!/usr/bin/env python3
"""Write the chosen Printer Excuse entry to the output path.

The entry is one spoken line, 1-160 characters, written as UTF-8
to ENTRY_OUTPUT_PATH when set, otherwise to /output/entry.txt.
"""

import os
import sys

# Final pick after re-reading my own variants: the 40-page deck versus
# one-page boarding pass contrast lands the favoritism in a single breath,
# and "chose peace" flips the ending harder than the apology-email line.
ENTRY = "It waited until I'd already emailed 'sorry, printer issues' to print flawlessly."


def validate(text: str) -> str:
    """Hand back the trimmed entry, refusing anything the gate would reject."""
    cleaned = text.strip()
    if cleaned == "":
        raise ValueError("a blank entry has nothing to say, so it cannot ship")
    if "\n" in cleaned or "\r" in cleaned or "\t" in cleaned:
        raise ValueError("the excuse has to land in one spoken breath, not spill onto extra lines")
    if len(cleaned) < 1 or len(cleaned) > 160:
        raise ValueError(f"the gate allows 1-160 characters, this entry has {len(cleaned)}")
    return cleaned


def main() -> int:
    entry = validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    print(entry)
    print(f"wrote {len(entry)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
